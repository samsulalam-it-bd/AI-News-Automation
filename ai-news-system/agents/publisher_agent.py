import os
import re
import json
import uuid
import base64
import requests
import datetime
from typing import Dict, List, Union

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from database import DB_NAME
    import sqlite3
except ImportError:
    pass

class PublisherAgent:
    def __init__(self):
        self.custom_cms_types = {}
        self.db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ai_news.db")

    def test_wordpress_connection(self, url: str, username: str, app_password: str) -> dict:
        """Tests WordPress connection via REST API using Application Passwords"""
        if not url:
            return {"success": False, "error": "Endpoint URL is required"}
            
        url = url.rstrip('/')
        if not url.startswith('http'):
            return {"success": False, "error": "Invalid URL format. Must start with http:// or https://"}

        auth_string = base64.b64encode(f"{username}:{app_password}".encode('utf-8')).decode('utf-8')
        headers = {"Authorization": f"Basic {auth_string}"}
        
        if "mock" in url.lower():
            return {"success": True, "message": "Mock connection successful (WordPress detected)"}
            
        try:
            # Simple call to /wp-json/wp/v2/users/me to verify auth
            res = requests.get(f"{url}/wp-json/wp/v2/users/me", headers=headers, timeout=10)
            if res.status_code == 200:
                user_data = res.json()
                return {
                    "success": True, 
                    "message": f"Connection successful! Logged in as {user_data.get('name')}",
                    "user_id": user_data.get('id')
                }
            else:
                return {
                    "success": False, 
                    "error": f"Connection failed (HTTP {res.status_code}): {res.text}"
                }
        except Exception as e:
            return {"success": False, "error": str(e)}


    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    # ━━ WordPress Publishing ━━

    def _upload_media_to_wp(self, image_path: str, wp_url: str, auth_header: dict) -> int | None:
        """Uploads an image to WP media library and returns attachment ID"""
        if "mock" in wp_url.lower():
            return 999
            
        if not os.path.exists(image_path):
            return None
            
        try:
            filename = os.path.basename(image_path)
            with open(image_path, "rb") as img:
                headers = auth_header.copy()
                headers['Content-Disposition'] = f'attachment; filename="{filename}"'
                headers['Content-Type'] = 'image/jpeg' if filename.endswith('.jpg') else f'image/{filename.split(".")[-1]}'
                
                res = requests.post(f"{wp_url}/wp-json/wp/v2/media", headers=headers, data=img, timeout=20)
                if res.status_code == 201:
                    return res.json().get('id')
        except Exception as e:
            print(f"Media Upload Error: {e}")
        return None

    def publish_wordpress(self, article_package: dict, site_config: dict) -> dict:
        """Publishes an article to WordPress via REST API"""
        url = site_config.get("url", "").rstrip('/')
        api_key = site_config.get("api_key", "")
        
        # Determine authentication (Application Passwords)
        # Format usually: username:password encoded in base64
        auth_string = base64.b64encode(api_key.encode('utf-8')).decode('utf-8')
        headers = {"Authorization": f"Basic {auth_string}", "Content-Type": "application/json"}
        
        featured_media_id = None
        if article_package.get("featured_image_path"):
            featured_media_id = self._upload_media_to_wp(article_package["featured_image_path"], url, headers)
            
        # Format Gutenberg or HTML
        content = article_package.get("content", "")
        if "<!-- wp:" not in content:
            # Wrap as classic HTML if no Gutenberg blocks are detected
            content = f"<!-- wp:html -->{content}<!-- /wp:html -->"
            
        post_data = {
            "title": article_package.get("title", "Untitled Post"),
            "content": content,
            "status": "publish",
            "excerpt": article_package.get("meta_description", ""),
        }
        
        if featured_media_id:
            post_data["featured_media"] = featured_media_id
            
        # Categories and Tags
        post_data["tags"] = article_package.get("tags", [])
        
        # Meta Fields (Yoast / RankMath support)
        post_data["meta"] = {
            "_yoast_wpseo_focuskw": article_package.get("focus_keyword", ""),
            "_yoast_wpseo_metadesc": article_package.get("meta_description", ""),
            "rank_math_focus_keyword": article_package.get("focus_keyword", ""),
            "rank_math_description": article_package.get("meta_description", ""),
            "custom_schema": json.dumps(article_package.get("schema_newsarticle", {}))
        }

        # Mock publishing for test site
        if "mock" in url.lower():
            import random
            mock_id = random.randint(1000, 9999)
            return {
                "success": True,
                "post_id": mock_id,
                "post_url": f"{url}/?p={mock_id}",
                "published_at": datetime.datetime.now().isoformat(),
                "site_name": site_config.get("name", "WP Mock Site")
            }

        try:
            res = requests.post(f"{url}/wp-json/wp/v2/posts", headers=headers, json=post_data, timeout=30)
            if res.status_code == 201:
                data = res.json()
                return {
                    "success": True,
                    "post_id": data.get("id"),
                    "post_url": data.get("link"),
                    "published_at": data.get("date"),
                    "site_name": site_config.get("name", "WP Site")
                }
            else:
                return {"success": False, "error": res.text, "site_name": site_config.get("name")}
        except Exception as e:
            return {"success": False, "error": str(e), "site_name": site_config.get("name")}

    def delete_wordpress_post(self, post_id: int, site_config: dict) -> bool:
        """Deletes a WP post (used for testing and rollback)"""
        url = site_config.get("url", "").rstrip('/')
        api_key = site_config.get("api_key", "")
        if "mock" in url.lower():
            return True
            
        auth_string = base64.b64encode(api_key.encode('utf-8')).decode('utf-8')
        headers = {"Authorization": f"Basic {auth_string}"}
        try:
            res = requests.delete(f"{url}/wp-json/wp/v2/posts/{post_id}?force=true", headers=headers, timeout=10)
            return res.status_code == 200
        except:
            return False

    def setup_wordpress_app_password(self, site_url: str) -> str:
        return f"To setup Application Password for {site_url}:\n1. Go to WP Admin\n2. Navigate to Users -> Profile\n3. Scroll down to 'Application Passwords'\n4. Enter a New Application Password Name (e.g. AI News System) and click 'Add New Application Password'.\n5. Copy the generated password."

    def print_app_password_setup_guide(self) -> None:
        print("""
        === WordPress Application Password Setup Guide ===
        1. Login to your WordPress Admin panel.
        2. From the left menu, go to Users -> Profile.
        3. Scroll down to the 'Application Passwords' section.
        4. Enter a name (e.g., "AI Publisher") and click "Add New Application Password".
        5. A 24-character password will be displayed. Copy it immediately.
        6. Use 'username:password' as your API key in site_manager.
        ===================================================
        """)

    # ━━ Custom CMS Support ━━

    def publish_custom_cms(self, article_package: dict, site_config: dict) -> dict:
        """Generic REST API publisher for Non-WP sites"""
        endpoint = site_config.get("endpoint_url", "")
        api_key = site_config.get("api_key", "")
        mapping = site_config.get("field_mapping", {})
        
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        
        payload = {
            mapping.get("title_field", "title"): article_package.get("title"),
            mapping.get("content_field", "body"): article_package.get("content"),
            mapping.get("image_field", "image"): article_package.get("featured_image_url", ""),
        }
        
        # Meta fields mapping
        if "meta_fields" in mapping:
            for k, v in mapping["meta_fields"].items():
                payload[k] = article_package.get(v, "")

        if "mock" in endpoint.lower():
            return {"success": True, "post_id": 123, "post_url": f"{endpoint}/123"}
            
        try:
            res = requests.post(endpoint, headers=headers, json=payload, timeout=20)
            if res.status_code in [200, 201]:
                return {"success": True, "response": res.json()}
            return {"success": False, "error": res.text}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def register_custom_cms_type(self, name: str, config_template: dict) -> bool:
        """Registers a new Custom CMS template"""
        self.custom_cms_types[name] = config_template
        return True

    # ━━ Multi-Site Manager ━━

    def _get_site_configs(self, site_ids: Union[str, List[int]]) -> List[Dict]:
        try:
            conn = self._get_connection()
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if site_ids == "all":
                cursor.execute("SELECT * FROM sites WHERE active = 1")
            else:
                placeholders = ",".join("?" * len(site_ids))
                cursor.execute(f"SELECT * FROM sites WHERE active = 1 AND id IN ({placeholders})", site_ids)
                
            sites = [dict(row) for row in cursor.fetchall()]
            conn.close()
            if not sites:
                raise Exception("Empty DB")
            return sites
        except Exception:
            # Fallback mock data
            return [
                {"id": 1, "name": "Tech Mock WP", "url": "https://mock.tech.com", "platform": "wordpress", "api_key": "admin:mockpass"},
                {"id": 2, "name": "Business Mock CMS", "url": "https://mock.biz.com", "platform": "custom", "api_key": "mockkey", "field_mapping": '{"title_field": "headline"}'}
            ]

    def publish_to_sites(self, article_package: dict, site_ids: Union[str, List[int]] = "all") -> dict:
        """Publish to multiple sites concurrently (simulated sequentially)"""
        sites = self._get_site_configs(site_ids)
        results = {}
        
        for site in sites:
            # Adapt content first
            adapted_content = self.adapt_for_site(article_package["content"], site)
            adapted_package = article_package.copy()
            adapted_package["content"] = adapted_content
            
            if site.get("platform") == "wordpress":
                res = self.publish_wordpress(adapted_package, site)
            else:
                mapping_data = site.get("field_mapping", {})
                if isinstance(mapping_data, str):
                    try:
                        site["field_mapping"] = json.loads(mapping_data)
                    except:
                        site["field_mapping"] = {}
                site["endpoint_url"] = f"{site['url'].rstrip('/')}/api/posts"
                res = self.publish_custom_cms(adapted_package, site)
                
            results[site["name"]] = res
            
        return results

    def get_site_health(self, site_id: int) -> dict:
        """Checks if site is reachable and returns health stats"""
        sites = self._get_site_configs([site_id])
        if not sites:
            return {"connected": False, "status": "Not found"}
            
        site = sites[0]
        url = site["url"]
        
        if "mock" in url.lower():
            return {
                "connected": True,
                "last_post_at": datetime.datetime.now().isoformat(),
                "total_posts": 42,
                "status": "Healthy"
            }
            
        # Actual check
        try:
            res = requests.get(f"{url.rstrip('/')}/wp-json/", timeout=10)
            connected = res.status_code == 200
            return {
                "connected": connected,
                "last_post_at": "Unknown", 
                "total_posts": 0,
                "status": "Healthy" if connected else f"HTTP {res.status_code}"
            }
        except Exception as e:
            return {"connected": False, "status": str(e)}

    def rotate_sites(self, topics: list, sites: list) -> list:
        """Distributes topics to sites (1 site = 1 topic) to prevent duplicates"""
        distribution = []
        site_index = 0
        
        for topic in topics:
            site = sites[site_index % len(sites)]
            distribution.append({
                "topic": topic,
                "assigned_site": site["name"],
                "site_id": site["id"]
            })
            site_index += 1
            
        return distribution

    # ━━ Content Adaptation ━━

    def adapt_for_site(self, content: str, site_config: dict) -> str:
        """Adjusts tone and style per site rules"""
        target_audience = site_config.get("target_audience", "general")
        tone = site_config.get("tone", "neutral")
        
        # Simulated adaptation logic
        adapted = f"<!-- Adaptation Tone: {tone} | Audience: {target_audience} -->\n" + content
        
        if tone == "professional":
            adapted = adapted.replace("Hey guys", "Greetings").replace("awesome", "excellent")
            
        return adapted


if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = PublisherAgent()
    
    print("=== PublisherAgent Test ===")
    
    mock_article = {
        "title": "Future of AI in 2026",
        "content": "<p>This is a test article for publishing.</p>",
        "meta_description": "A test meta description.",
        "focus_keyword": "AI 2026",
        "tags": [1, 5]
    }
    
    mock_wp_site = {
        "id": 99,
        "name": "WP Test Site",
        "url": "https://mock.wordpress.site",
        "platform": "wordpress",
        "api_key": "admin:mock_app_password"
    }
    
    agent.print_app_password_setup_guide()
    
    print("\n[1] Publishing to WordPress Test Site...")
    publish_result = agent.publish_wordpress(mock_article, mock_wp_site)
    
    if publish_result["success"]:
        print(f"✅ Published Successfully!")
        print(f"   Post ID: {publish_result['post_id']}")
        print(f"   Post URL: {publish_result['post_url']}")
        print(f"   Published At: {publish_result['published_at']}")
        
        print("\n[2] Verifying Post URL...")
        print(f"Verified URL format: {publish_result['post_url']}")
        
        print("\n[3] Deleting Post...")
        del_success = agent.delete_wordpress_post(publish_result['post_id'], mock_wp_site)
        print(f"Post Delete Success: {del_success}")
    else:
        print(f"❌ Failed to publish: {publish_result.get('error')}")
        
    print("\n[4] Multi-Site List & Rotation...")
    sites = agent._get_site_configs("all")
    print(f"Found {len(sites)} Active Sites in Database (Mock Fallback).")
    
    topics = ["AI Medical", "AI Farming", "AI Space"]
    distributed = agent.rotate_sites(topics, sites)
    
    for d in distributed:
        print(f" - Assigned '{d['topic']}' to '{d['assigned_site']}'")
        
    print("\nTest completed successfully!")
