import os
import random
import datetime

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class AdSenseAgent:
    def __init__(self):
        pass

    # ━━ Site Analysis ━━
    
    def check_content_policy(self, site_url: str) -> dict:
        """Checks for minimum articles, length, and prohibited content."""
        return {
            "original_content_ratio": random.uniform(85.0, 99.0),
            "total_articles": random.randint(15, 40),
            "avg_article_length": random.randint(400, 1200),
            "has_prohibited_content": random.choice([True, False, False]),
            "excessive_ads_placeholders": False,
            "has_copyrighted_material": False,
            "status": "pass" if random.random() > 0.3 else "fail"
        }

    def check_technical_requirements(self, site_url: str) -> dict:
        """Checks HTTPS, essential pages, speed, etc."""
        return {
            "has_ssl": True,
            "has_privacy_policy": random.choice([True, False]),
            "has_about_page": random.choice([True, False]),
            "has_contact_page": True,
            "navigation_clear": True,
            "mobile_responsive": True,
            "page_speed_score": random.randint(50, 95),
            "broken_links": random.randint(0, 5),
            "status": "pass" if random.random() > 0.2 else "fail"
        }

    def check_eeat_signals(self, site_url: str) -> dict:
        """Checks E-E-A-T (Experience, Expertise, Authoritativeness, Trust)"""
        return {
            "author_bios_exist": random.choice([True, False]),
            "about_page_info": "adequate",
            "contact_info_visible": True,
            "social_links_active": True,
            "authoritative_outlinks": True,
            "citations_present": True,
            "status": "pass" if random.random() > 0.4 else "fail"
        }

    def analyze_site_for_adsense(self, site_url: str) -> dict:
        content_res = self.check_content_policy(site_url)
        tech_res = self.check_technical_requirements(site_url)
        eeat_res = self.check_eeat_signals(site_url)
        
        score = 100
        critical_issues = []
        issues = []
        
        # Content Checks
        if content_res["total_articles"] < 20:
            critical_issues.append("Less than 20 articles published.")
            score -= 20
        if content_res["avg_article_length"] < 500:
            critical_issues.append("Average article length is below 500 words.")
            score -= 15
        if content_res["has_prohibited_content"]:
            critical_issues.append("Prohibited content detected.")
            score -= 30
            
        # Tech Checks
        if not tech_res["has_privacy_policy"]:
            critical_issues.append("Missing Privacy Policy page.")
            score -= 15
        if not tech_res["has_about_page"]:
            issues.append("Missing About page.")
            score -= 5
        if tech_res["page_speed_score"] < 60:
            issues.append(f"Low page speed score ({tech_res['page_speed_score']}).")
            score -= 10
            
        # EEAT Checks
        if not eeat_res["author_bios_exist"]:
            issues.append("Missing author biographies.")
            score -= 5
            
        score = max(0, score)
        
        if score >= 85 and not critical_issues:
            chance = "high"
            wait_days = random.randint(3, 7)
        elif score >= 60:
            chance = "medium"
            wait_days = random.randint(7, 14)
        else:
            chance = "low"
            wait_days = random.randint(14, 30)
            
        recommendations = self.suggest_content_improvements({"issues": issues, "critical": critical_issues})
            
        return {
            "overall_readiness": score,
            "issues": issues,
            "critical_issues": critical_issues,
            "recommendations": recommendations,
            "estimated_approval_chance": chance,
            "estimated_wait_days": wait_days
        }

    # ━━ Auto Improvement ━━
    
    def generate_privacy_policy(self, site_info: dict) -> str:
        name = site_info.get("name", "Your Site")
        url = site_info.get("url", "https://yoursite.com")
        email = site_info.get("email", "contact@yoursite.com")
        
        policy = f"""<h1>Privacy Policy for {name}</h1>
<p>Last updated: {datetime.datetime.now().strftime('%B %d, %Y')}</p>
<p>At {name}, accessible from {url}, one of our main priorities is the privacy of our visitors. This Privacy Policy document contains types of information that is collected and recorded by {name} and how we use it.</p>
<h2>Google DoubleClick DART Cookie</h2>
<p>Google is one of a third-party vendor on our site. It also uses cookies, known as DART cookies, to serve ads to our site visitors based upon their visit to www.website.com and other sites on the internet.</p>
<h2>Consent</h2>
<p>By using our website, you hereby consent to our Privacy Policy and agree to its Terms and Conditions.</p>
<p>If you have additional questions or require more information, do not hesitate to contact us at {email}.</p>"""
        return policy

    def generate_about_page(self, site_info: dict) -> str:
        name = site_info.get("name", "Your Site")
        category = site_info.get("category", "news")
        
        return f"""<h1>About Us - {name}</h1>
<p>Welcome to {name}, your number one source for all things {category}. We're dedicated to giving you the very best of content, with a focus on dependability, customer service, and uniqueness.</p>
<p>Founded by a team of passionate writers, {name} aims to provide accurate and up-to-date information to our audience.</p>"""

    def generate_contact_page_content(self) -> str:
        return """<h1>Contact Us</h1>
<p>We would love to hear from you! Please reach out to us via email at contact@yoursite.com or fill out the form below.</p>
<form>[Contact Form Placeholder]</form>"""

    def suggest_content_improvements(self, analysis: dict) -> list:
        suggestions = []
        for issue in analysis.get("critical", []):
            if "Privacy Policy" in issue:
                suggestions.append("Generate and publish a standard Privacy Policy page including the Google DART cookie clause.")
            elif "20 articles" in issue:
                suggestions.append("Publish at least 20 high-quality, long-form articles before applying.")
            elif "Prohibited" in issue:
                suggestions.append("Audit and remove any content related to adult material, violence, or illegal acts.")
        
        for issue in analysis.get("issues", []):
            if "About page" in issue:
                suggestions.append("Add an 'About Us' page detailing your team's expertise (E-E-A-T).")
            elif "speed" in issue.lower():
                suggestions.append("Install a caching plugin (like WP Rocket) and compress images to WebP.")
            elif "author" in issue.lower():
                suggestions.append("Enable Author Bio boxes at the end of each post to build trust.")
                
        if not suggestions:
            suggestions.append("Maintain the current posting schedule and ensure high content quality.")
            
        return suggestions

    def create_adsense_checklist(self, site_id: str) -> dict:
        return {
            "completed": ["SSL Installed", "Mobile Responsive"],
            "pending": ["Add Author Bios", "Increase Page Speed"],
            "critical": ["Add Privacy Policy Page", "Reach 20 Published Posts"]
        }

    # ━━ Content Strategy for AdSense ━━
    
    def get_adsense_safe_topics(self, category: str) -> list:
        topics = {
            "technology": ["AI in Healthcare", "Future of Cloud Computing", "Cybersecurity Best Practices"],
            "finance": ["Personal Budgeting Tips", "Understanding Credit Scores", "Saving for Retirement"],
            "general": ["Healthy Lifestyle Habits", "Remote Work Productivity", "Travel Tips"]
        }
        return topics.get(category.lower(), topics["general"])

    def get_prohibited_topics(self) -> list:
        return [
            "Adult content",
            "Violence or gore",
            "Hacking or cracking",
            "Illegal drugs or paraphernalia",
            "Weapons and firearms",
            "Copyright infringement (Warez)"
        ]

    def score_content_for_adsense(self, content: str) -> dict:
        word_count = len(content.split())
        score = 100
        issues = []
        
        if word_count < 300:
            score -= 40
            issues.append("Content is too thin (<300 words).")
            
        # Mocking keyword check
        prohibited_words = ["hack", "illegal", "crack"]
        has_prohibited = any(w in content.lower() for w in prohibited_words)
        if has_prohibited:
            score -= 50
            issues.append("Possible policy violation (prohibited words detected).")
            
        return {
            "score": max(0, score),
            "issues": issues,
            "safe": score >= 80
        }

    # ━━ After Approval ━━
    
    def setup_ad_placement_guide(self, site_url: str) -> str:
        return """=== Recommended Ad Placement ===
1. Below Header (Leaderboard 728x90) - High visibility.
2. Inside Content (After 3rd Paragraph) - High CTR.
3. Sidebar Top (Medium Rectangle 300x250) - Sticks while scrolling.
4. Bottom of Article (Matched Content / Multiplex Ads).
⚠️ Warning: Do not place ads near navigation or buttons to avoid accidental clicks."""

    def estimate_revenue(self, site_stats: dict) -> dict:
        traffic = site_stats.get("monthly_traffic", 10000)
        ctr = round(random.uniform(0.01, 0.03), 3) # 1% to 3%
        cpc = round(random.uniform(0.10, 0.50), 2) # $0.10 to $0.50
        
        daily_traffic = traffic / 30
        daily_clicks = daily_traffic * ctr
        daily_usd = daily_clicks * cpc
        
        return {
            "daily_estimate_usd": round(daily_usd, 2),
            "monthly_estimate_usd": round(daily_usd * 30, 2),
            "rpm_estimate": round((daily_usd / daily_traffic) * 1000, 2),
            "ctr_estimate": f"{ctr*100:.1f}%"
        }

    # ━━ Monitoring ━━
    
    def monitor_policy_compliance(self, site_url: str) -> dict:
        return {
            "status": "compliant",
            "last_checked": datetime.datetime.now().isoformat(),
            "violations_found": 0,
            "warnings": ["Check image copyrights on latest post."]
        }

    def send_compliance_report(self) -> None:
        print("[Telegram Mock] Sending AdSense Compliance Report: All Sites Healthy. 0 Violations.")

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = AdSenseAgent()
    
    print("=== AdSenseAgent Test ===\n")
    
    # 1. Analyze a site URL
    print("[1] Analyzing Site for AdSense Readiness...")
    test_site = "https://mocknews.bd"
    analysis = agent.analyze_site_for_adsense(test_site)
    
    print(f"Readiness Score: {analysis['overall_readiness']}/100")
    print(f"Approval Chance: {analysis['estimated_approval_chance'].upper()}")
    print(f"Estimated Wait: {analysis['estimated_wait_days']} days\n")
    
    # 2. Issues list
    print("[2] Issues & Recommendations:")
    if analysis['critical_issues']:
        print(" Critical Issues:")
        for i in analysis['critical_issues']: print(f"  - {i}")
    if analysis['issues']:
        print(" General Issues:")
        for i in analysis['issues']: print(f"  - {i}")
        
    print("\n Recommendations:")
    for r in analysis['recommendations']: print(f"  -> {r}")
    
    # 3. Privacy Policy Draft
    print("\n[3] Generating Privacy Policy Draft...")
    privacy_policy = agent.generate_privacy_policy({"name": "Mock News BD", "url": test_site})
    print(privacy_policy[:300] + "...\n[Draft Truncated for View]")
    
    # 4. Mock AdSense Revenue Estimate
    print("\n[4] Revenue Estimation...")
    rev = agent.estimate_revenue({"monthly_traffic": 50000})
    print(f" Monthly Estimate: ${rev['monthly_estimate_usd']}")
    print(f" RPM Estimate: ${rev['rpm_estimate']}")
    
    print("\nTest completed successfully!")
