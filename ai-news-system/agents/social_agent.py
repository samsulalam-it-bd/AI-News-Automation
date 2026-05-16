import os
import re
import random
import uuid
import datetime
from typing import Dict, List, Union

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False


class SocialMediaAgent:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        
    # ━━ Content Generation ━━

    def extract_hashtags(self, topic: str, platform: str, count: int = 3) -> List[str]:
        """Generates trending + niche hashtags mix"""
        base_words = re.sub(r'[^a-zA-Z0-9\s]', '', topic).split()
        base_words = [w.capitalize() for w in base_words if len(w) > 2]
        
        hashtags = [f"#{''.join(base_words)}", "#AI", "#TechNews", "#Innovation", "#Startups", "#FutureTech", "#Growth"]
        random.shuffle(hashtags)
        return list(set(hashtags))[:count]

    def generate_social_content(self, article: dict, platform: str) -> str:
        """Mocks Gemini generating platform-specific content"""
        title = article.get("title", "Untitled")
        excerpt = article.get("meta_description", "Check out this amazing article.")
        url = article.get("url", "https://example.com")
        topic = article.get("topic", "Technology")
        
        platform = platform.lower()
        
        if platform == "facebook":
            # 200 words, engaging, 3-5 hashtags
            hashtags = " ".join(self.extract_hashtags(topic, platform, 4))
            content = f"📣 Big news for {topic} enthusiasts! \n\n{title} is making waves. {excerpt} We dive deep into what this means for the industry moving forward.\n\nDon't miss out on this comprehensive analysis. Read the full story here: {url}\n\nWhat are your thoughts on this? Let us know in the comments below! 👇\n\n{hashtags}"
            
        elif platform == "twitter":
            # 270 chars max, punchy, 2-3 hashtags
            hashtags = " ".join(self.extract_hashtags(topic, platform, 2))
            content = f"🚨 {title}\n\n{excerpt[:60]}... \n\nRead more: {url}\n\n{hashtags}"
            if len(content) > 280:
                content = content[:277] + "..."
                
        elif platform == "linkedin":
            # Professional, 300-500 words, insights
            hashtags = " ".join(self.extract_hashtags(topic, platform, 5))
            content = f"📈 Professional Insight: {title}\n\nAs the landscape of {topic} continues to evolve rapidly, professionals must stay ahead of the curve. {excerpt}\n\nIn our latest publication, we explore the strategic implications and potential growth opportunities this brings to the market. Key takeaways include:\n- Operational efficiency improvements\n- New market entries\n- Technological integration strategies\n\nI highly recommend reviewing the full breakdown here: {url}\n\nHow do you see this impacting our sector over the next 5 years? Join the discussion.\n\n{hashtags}"
            
        elif platform == "instagram":
            # Visual description + caption + 10-15 hashtags
            hashtags = " ".join(self.extract_hashtags(topic, platform, 12))
            content = f"✨ {title} ✨\n\n{excerpt}\n\nSwipe to see the full breakdown! 👉\n\nLink in bio for the complete story! 🔗\n.\n.\n.\n{hashtags}"
            
        else:
            content = f"{title}\n{url}"
            
        return content

    # ━━ Posting ━━

    def _mock_post(self, platform: str) -> dict:
        if self.dry_run:
            return {"success": True, "id": f"mock_dryrun_{platform}_{uuid.uuid4().hex[:6]}", "status": "Dry Run - Not Posted"}
        return {"success": True, "id": f"{platform}_{uuid.uuid4().hex[:8]}", "url": f"https://{platform}.com/post/mock"}

    def post_facebook(self, article: dict, page_config: dict) -> dict:
        """Meta Graph API — Page post"""
        # Production: requests.post(f"https://graph.facebook.com/v16.0/{page_id}/feed", data={"message": content, "link": url, "access_token": token})
        res = self._mock_post("facebook")
        if res.get("success"):
            return {"success": True, "post_id": res["id"], "post_url": res.get("url", res.get("status"))}
        return {"success": False, "error": "Graph API Error"}

    def post_twitter(self, article: dict, account_config: dict) -> dict:
        """Twitter API v2"""
        # Production: requests.post("https://api.twitter.com/2/tweets", json={"text": content}) via OAuth 1.0a or OAuth 2.0
        res = self._mock_post("twitter")
        if res.get("success"):
            return {"success": True, "tweet_id": res["id"], "tweet_url": res.get("url", res.get("status"))}
        return {"success": False}

    def post_linkedin(self, article: dict, page_config: dict) -> dict:
        """LinkedIn Organization post"""
        res = self._mock_post("linkedin")
        if res.get("success"):
            return {"success": True, "post_id": res["id"], "post_url": res.get("url", res.get("status"))}
        return {"success": False}

    def post_instagram(self, article: dict, account_config: dict) -> dict:
        """Instagram Graph API"""
        res = self._mock_post("instagram")
        if res.get("success"):
            return {"success": True, "media_id": res["id"], "post_url": res.get("url", res.get("status"))}
        return {"success": False}

    # ━━ Multi-Account Support ━━

    def generate_all_platforms(self, article: dict) -> dict:
        """Generates content for all platforms without posting"""
        return {
            "facebook": self.generate_social_content(article, "facebook"),
            "twitter": self.generate_social_content(article, "twitter"),
            "linkedin": self.generate_social_content(article, "linkedin"),
            "instagram": self.generate_social_content(article, "instagram")
        }

    def post_to_all(self, article: dict, accounts_config: Union[str, dict] = "all") -> dict:
        results = {
            "facebook": self.post_facebook(article, {}),
            "twitter": self.post_twitter(article, {}),
            "linkedin": self.post_linkedin(article, {}),
            "instagram": self.post_instagram(article, {})
        }
        return results

    def schedule_posts(self, article: dict, schedule_times: dict) -> list:
        """Different time zones-এ schedule"""
        schedules = []
        for platform, time_str in schedule_times.items():
            schedules.append({
                "platform": platform,
                "scheduled_time": time_str,
                "status": "scheduled",
                "task_id": f"task_{uuid.uuid4().hex[:6]}"
            })
        return schedules

    # ━━ API Setup Guides ━━

    def get_facebook_setup_guide(self) -> str:
        return (
            "=== Facebook / Instagram Graph API Setup ===\n"
            "1. Go to developers.facebook.com and create an App (Business Type).\n"
            "2. Add the 'Facebook Login for Business' product.\n"
            "3. Go to Tools -> Graph API Explorer.\n"
            "4. Select your App, request 'pages_manage_posts' and 'pages_read_engagement' permissions.\n"
            "5. Generate a Page Access Token.\n"
            "6. Use the Access Token Debugger to extend it to a Never-Expiring token."
        )

    def get_twitter_setup_guide(self) -> str:
        return (
            "=== Twitter (X) API Setup ===\n"
            "1. Go to developer.twitter.com and apply for a Developer Account (Free/Basic).\n"
            "2. Create a Project and an App.\n"
            "3. Under User Authentication Settings, enable OAuth 1.0a and/or OAuth 2.0 with 'Read and Write' permissions.\n"
            "4. Navigate to 'Keys and Tokens' tab.\n"
            "5. Generate API Key, API Key Secret, Access Token, and Access Token Secret."
        )

    def get_linkedin_setup_guide(self) -> str:
        return (
            "=== LinkedIn API Setup ===\n"
            "1. Go to linkedin.com/developers and create an App.\n"
            "2. Link your company page to the App.\n"
            "3. Under 'Products', request access to 'Share on LinkedIn' and 'Sign In with LinkedIn'.\n"
            "4. Under 'Auth', note your Client ID and Client Secret.\n"
            "5. Use OAuth 2.0 to generate an Access Token with 'w_member_social' or 'w_organization_social' scopes."
        )

    # ━━ Analytics ━━

    def get_post_performance(self, platform: str, post_id: str) -> dict:
        """Mocks fetching post analytics"""
        return {
            "platform": platform,
            "post_id": post_id,
            "likes": random.randint(10, 500),
            "shares": random.randint(2, 50),
            "comments": random.randint(0, 30),
            "reach": random.randint(1000, 5000),
            "impressions": random.randint(1200, 6000)
        }

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    # Initialize in Dry Run Mode for testing
    agent = SocialMediaAgent(dry_run=True)
    
    test_article = {
        "title": "The Rise of AI Startups in Bangladesh: A 2026 Perspective",
        "meta_description": "Discover how local AI startups in Bangladesh are revolutionizing the tech landscape with innovative solutions.",
        "url": "https://bdtech.news/ai-startups-bangladesh",
        "topic": "AI Startup Bangladesh"
    }
    
    print("=== SocialMediaAgent Dry Run Test ===\n")
    print(f"Topic: {test_article['topic']}")
    print("-" * 50)
    
    platforms = ["facebook", "twitter", "linkedin", "instagram"]
    
    for platform in platforms:
        content = agent.generate_social_content(test_article, platform)
        char_count = len(content)
        hashtags = [w for w in content.split() if w.startswith('#')]
        
        print(f"\n[{platform.upper()}]")
        print(f"Character Count: {char_count}")
        print(f"Hashtags Used: {len(hashtags)} {hashtags}")
        print(f"--- Content Preview ---\n{content}\n" + "-"*30)
        
    print("\n[Mocking Schedule]")
    schedules = agent.schedule_posts(test_article, {
        "facebook": "2026-05-17T09:00:00Z",
        "twitter": "2026-05-17T12:00:00Z",
        "linkedin": "2026-05-17T10:00:00Z"
    })
    for s in schedules:
        print(f"Scheduled {s['platform']} for {s['scheduled_time']} (ID: {s['task_id']})")
        
    print("\n[Mocking Post to All]")
    res = agent.post_to_all(test_article)
    for p, result in res.items():
        print(f"{p}: Success = {result['success']}")
        
    print("\nTest completed successfully!")
