import os
import json
import uuid
import random
import datetime
from typing import Dict, List, Any

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False


class MultiSiteAgent:
    def __init__(self):
        self.db_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
        os.makedirs(self.db_dir, exist_ok=True)
        self.sites_file = os.path.join(self.db_dir, "multisites.json")
        self._ensure_db()
        # Runtime rate-limit tracker: { site_id: posts_published_today }
        self._daily_counts: Dict[str, int] = {}

    def _ensure_db(self):
        if not os.path.exists(self.sites_file):
            with open(self.sites_file, "w") as f:
                json.dump([], f)

    def _load_sites(self) -> List[dict]:
        with open(self.sites_file, "r") as f:
            return json.load(f)
            
    def _save_sites(self, sites: List[dict]) -> None:
        with open(self.sites_file, "w") as f:
            json.dump(sites, f, indent=2)

    # ━━ Site Registration ━━

    def add_wordpress_site(self, config: dict) -> str:
        site_id = f"wp_{uuid.uuid4().hex[:8]}"
        site = {
            "id": site_id,
            "type": "wordpress",
            "name": config.get("name", "Unknown WP Site"),
            "url": config.get("url", ""),
            "username": config.get("username", ""),
            "app_password": config.get("app_password", ""),
            "language": config.get("language", "en"),
            "category_focus": config.get("category_focus", "general"),
            "daily_post_limit": config.get("daily_post_limit", 5),
            "adsense_status": config.get("adsense_status", "pending"),
            "adsense_publisher_id": config.get("adsense_publisher_id", None),
            "active": config.get("active", True),
            "created_at": datetime.datetime.now().isoformat()
        }
        sites = self._load_sites()
        sites.append(site)
        self._save_sites(sites)
        return site_id

    def add_custom_site(self, config: dict) -> str:
        site_id = f"custom_{uuid.uuid4().hex[:8]}"
        site = {
            "id": site_id,
            "type": "custom",
            "name": config.get("name", "Unknown Custom Site"),
            "api_endpoint": config.get("api_endpoint", ""),
            "api_key": config.get("api_key", ""),
            "field_mapping": config.get("field_mapping", {}),
            "active": config.get("active", True),
            "created_at": datetime.datetime.now().isoformat()
        }
        sites = self._load_sites()
        sites.append(site)
        self._save_sites(sites)
        return site_id

    # ━━ Site Management ━━

    def get_all_sites(self) -> List[dict]:
        return self._load_sites()

    def get_active_sites(self) -> List[dict]:
        return [s for s in self._load_sites() if s.get("active")]

    def update_site(self, site_id: str, updates: dict) -> bool:
        sites = self._load_sites()
        for site in sites:
            if site["id"] == site_id:
                site.update(updates)
                self._save_sites(sites)
                return True
        return False

    def deactivate_site(self, site_id: str) -> bool:
        return self.update_site(site_id, {"active": False})
        
    def delete_site(self, site_id: str) -> bool:
        sites = self._load_sites()
        new_sites = [s for s in sites if s["id"] != site_id]
        if len(new_sites) < len(sites):
            self._save_sites(new_sites)
            return True
        return False

    def test_connection(self, site_id: str) -> dict:
        sites = self._load_sites()
        site = next((s for s in sites if s["id"] == site_id), None)
        
        if not site:
            return {"connected": False, "error_msg": "Site not found"}
            
        # Mocks connection test
        success = random.choice([True, True, True, False])
        if site["type"] == "wordpress":
            return {
                "connected": success,
                "platform": "WordPress",
                "version": "6.4.2" if success else "Unknown",
                "error_msg": None if success else "Invalid credentials or REST API disabled"
            }
        else:
            return {
                "connected": success,
                "platform": "Custom CMS",
                "version": "1.0",
                "error_msg": None if success else "Endpoint timeout"
            }

    # ━━ Rate-Limit Failover & Smart Distribution ━━

    def _increment_count(self, site_id: str):
        """Increment daily post count for a site"""
        self._daily_counts[site_id] = self._daily_counts.get(site_id, 0) + 1

    def _is_rate_limited(self, site: dict) -> bool:
        """Returns True if site has hit its daily_post_limit"""
        limit = site.get("daily_post_limit", 5)
        used = self._daily_counts.get(site["id"], 0)
        return used >= limit

    def rate_limit_safe_pick(self, sites: List[dict]) -> dict | None:
        """
        Picks the best available site that has NOT hit its daily post limit.
        Falls back through sites in order of least-loaded first.
        Returns None if ALL sites are rate-limited.
        """
        active = [s for s in sites if s.get("active", True)]
        available = [s for s in active if not self._is_rate_limited(s)]
        if not available:
            return None  # All sites exhausted today
        # Return least-loaded site
        return min(available, key=lambda s: self._daily_counts.get(s["id"], 0))


    def distribute_topics(self, topics: list, sites: list) -> dict:
        """Intelligently distributes topics among sites, respecting rate limits."""
        distribution = {site["id"]: [] for site in sites}
        
        for topic in topics:
            topic_cat = topic.get("category", "general").lower()
            topic_lang = topic.get("language", "en").lower()
            is_risky = topic.get("is_risky", False)
            
            best_site = None
            for site in sites:
                # Skip rate-limited sites
                if self._is_rate_limited(site):
                    continue
                # Skip risky topics for pending AdSense sites
                if is_risky and site.get("adsense_status") == "pending":
                    continue
                # Match language first, then category
                if site.get("language", "en").lower() == topic_lang:
                    if site.get("category_focus", "general").lower() in [topic_cat, "general"]:
                        best_site = site
                        break

            # Language/category miss → failover to least-loaded available site
            if not best_site:
                best_site = self.rate_limit_safe_pick(sites)

            if best_site:
                distribution[best_site["id"]].append(topic)
                self._increment_count(best_site["id"])
            else:
                print(f"[MultiSiteAgent] WARNING: All sites rate-limited. Skipping topic: {topic.get('title','?')}")

        return distribution

    def get_site_stats(self, site_id: str) -> dict:
        # Mock site statistics
        return {
            "total_posts": random.randint(50, 500),
            "today_posts": random.randint(0, 10),
            "avg_seo_score": round(random.uniform(75, 98), 1),
            "avg_adsense_score": round(random.uniform(80, 100), 1),
            "adsense_status": random.choice(["approved", "pending"]),
            "revenue_estimate": round(random.uniform(5.0, 50.0), 2)
        }

    # ━━ Site Health Monitor ━━

    def check_all_sites_health(self) -> dict:
        sites = self.get_active_sites()
        health = {}
        for site in sites:
            is_healthy = random.choice([True, True, True, False])
            health[site["id"]] = {
                "name": site["name"],
                "status": "Healthy" if is_healthy else "Issues Detected",
                "last_post": (datetime.datetime.now() - datetime.timedelta(hours=random.randint(1, 48))).isoformat(),
                "post_count": random.randint(100, 1000),
                "issues": [] if is_healthy else ["Slow API response", "SSL certificate expiring soon"]
            }
        return health

    def send_health_report_telegram(self) -> None:
        health_data = self.check_all_sites_health()
        print("\n[Telegram Mock] Sending Health Report...")
        for site_id, data in health_data.items():
            icon = "✅" if data["status"] == "Healthy" else "⚠️"
            print(f"{icon} {data['name']}: {data['status']} ({len(data['issues'])} issues)")

    # ━━ Per-Site Settings ━━

    def set_site_content_style(self, site_id: str, style: dict) -> None:
        self.update_site(site_id, {"content_style": style})

    def set_site_schedule(self, site_id: str, times: list) -> None:
        self.update_site(site_id, {"schedule_times": times})

    def set_site_keywords_focus(self, site_id: str, keywords: list) -> None:
        self.update_site(site_id, {"focus_keywords": keywords})


if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = MultiSiteAgent()
    
    print("=== MultiSiteAgent Test ===")
    
    # 1. 2টি test site add করো
    print("\n[1] Adding 2 Test Sites...")
    site1_id = agent.add_wordpress_site({
        "name": "Tech News BD",
        "url": "https://technews.bd",
        "username": "admin",
        "app_password": "xxxx",
        "language": "bn",
        "category_focus": "technology",
        "adsense_status": "approved"
    })
    
    site2_id = agent.add_custom_site({
        "name": "Global Sports Hub",
        "api_endpoint": "https://sports.com/api",
        "api_key": "custom_key_123",
        "field_mapping": {"title": "heading", "content": "body"}
    })
    print(f"Added WP Site: {site1_id}")
    print(f"Added Custom Site: {site2_id}")
    
    # 2. Sites list দেখাও
    print("\n[2] All Active Sites:")
    sites = agent.get_active_sites()
    for s in sites:
        print(f" - {s['name']} ({s['type']}) -> Language: {s.get('language', 'en')}")
        
    # 3. Connection test করো
    print("\n[3] Testing Connection...")
    print(f"{site1_id}: {agent.test_connection(site1_id)}")
    
    # 4. Site stats দেখাও
    print("\n[4] Showing Site Stats...")
    stats = agent.get_site_stats(site1_id)
    for k, v in stats.items():
        print(f" {k}: {v}")
        
    print("\n[5] Testing Health Report...")
    agent.send_health_report_telegram()
    
    print(f"\n[6] Deleting site {site2_id}...")
    agent.delete_site(site2_id)
    print("Deleted.")
    
    print("\nTest completed successfully!")
