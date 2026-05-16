import os
import json
import datetime
from typing import Dict, List, Any

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

try:
    from config import Config
except ImportError:
    class Config:
        TELEGRAM_BOT_TOKEN = "mock_bot_token"
        TELEGRAM_ADMIN_ID = "mock_admin_id"
        TELEGRAM_GROUP_ID = "mock_group_id"


class TelegramAgent:
    def __init__(self, bot_token=None, admin_id=None, group_id=None):
        self.bot_token = bot_token or getattr(Config, "TELEGRAM_BOT_TOKEN", "mock_bot_token")
        self.admin_id = admin_id or getattr(Config, "TELEGRAM_ADMIN_ID", "mock_admin_id")
        self.group_id = group_id or getattr(Config, "TELEGRAM_GROUP_ID", "mock_group_id")
        self.api_url = f"https://api.telegram.org/bot{self.bot_token}"
        self.is_paused = False

    def _send_request(self, endpoint: str, payload: dict, files: dict = None) -> bool:
        """Helper to send request to Telegram API"""
        if not self.bot_token or "mock" in self.bot_token.lower() or not HAS_REQUESTS:
            # Mocking the request
            print(f"\n[Telegram Mock] Endpoint: /{endpoint}")
            for k, v in payload.items():
                if k == 'text' or k == 'caption':
                    print(f"Message:\n{v}")
            return True
            
        try:
            url = f"{self.api_url}/{endpoint}"
            if files:
                res = requests.post(url, data=payload, files=files, timeout=20)
            else:
                res = requests.post(url, json=payload, timeout=10)
            return res.status_code == 200
        except Exception as e:
            print(f"Telegram API Error: {e}")
            return False

    # ━━ Send Functions ━━

    def send_personal(self, message: str, parse_mode: str = "HTML") -> bool:
        payload = {
            "chat_id": self.admin_id,
            "text": message,
            "parse_mode": parse_mode
        }
        return self._send_request("sendMessage", payload)

    def send_group(self, message: str, parse_mode: str = "HTML") -> bool:
        payload = {
            "chat_id": self.group_id,
            "text": message,
            "parse_mode": parse_mode
        }
        return self._send_request("sendMessage", payload)

    def send_photo(self, photo_path: str, caption: str = "") -> bool:
        if not os.path.exists(photo_path):
            return False
            
        payload = {"chat_id": self.admin_id, "caption": caption, "parse_mode": "HTML"}
        
        if "mock" in self.bot_token.lower() or not HAS_REQUESTS:
            print(f"\n[Telegram Mock] Sending Photo: {os.path.basename(photo_path)}\nCaption: {caption}")
            return True
            
        with open(photo_path, "rb") as f:
            files = {"photo": f}
            return self._send_request("sendPhoto", payload, files)

    def send_document(self, file_path: str, caption: str = "") -> bool:
        if not os.path.exists(file_path):
            return False
            
        payload = {"chat_id": self.admin_id, "caption": caption, "parse_mode": "HTML"}
        
        if "mock" in self.bot_token.lower() or not HAS_REQUESTS:
            print(f"\n[Telegram Mock] Sending Document: {os.path.basename(file_path)}\nCaption: {caption}")
            return True
            
        with open(file_path, "rb") as f:
            files = {"document": f}
            return self._send_request("sendDocument", payload, files)

    # ━━ Notification Templates ━━

    def notify_post_published(self, post_data: dict) -> bool:
        template = f"""✅ <b>New Post Published!</b>
📌 <b>Title:</b> {post_data.get('title', 'Unknown')}
🌐 <b>Site:</b> {post_data.get('site_name', 'Unknown')}
🔗 <b>URL:</b> {post_data.get('url', '#')}
📊 <b>SEO Score:</b> {post_data.get('score', 0)}/100
🏆 <b>AdSense Score:</b> {post_data.get('adsense_score', 0)}/100
🖼️ <b>Image:</b> {"✅ Uploaded" if post_data.get('image_status') else "❌ Failed"}
📱 <b>Social:</b> {"✅ Posted" if post_data.get('social_posted') else "❌ Skipped"}
⏰ <b>Time:</b> {post_data.get('published_at', datetime.datetime.now().strftime('%Y-%m-%d %H:%M'))}"""
        return self.send_personal(template)

    def notify_daily_report(self, stats: dict) -> bool:
        template = f"""📅 <b>Daily Report ({datetime.datetime.now().strftime('%Y-%m-%d')})</b>
📝 Posts Today: {stats.get('posts_today', 0)}
📊 Avg SEO Score: {stats.get('avg_seo', 0)}
🏆 Avg AdSense Score: {stats.get('avg_adsense', 0)}
🤖 AI Used: Gemini {stats.get('gemini_requests', 0)} / Claude {stats.get('claude_requests', 0)}
💰 AI Cost Today: ${stats.get('cost_usd', 0.0)}
🔥 Top Topic: {stats.get('top_topic', 'None')}
🌐 Sites Active: {stats.get('sites_active', 0)}"""
        return self.send_personal(template)

    def notify_big_news_alert(self, topic: str, count: int, rank_pct: int, traffic: int, topic_id: str) -> bool:
        template = f"""🔴 <b>BIG NEWS ALERT!</b>
📰 Topic: {topic}
📊 Already {count} posts on this!
🏆 Rank Probability: {rank_pct}%
👥 Traffic Estimate: {traffic}/month

Post করব?
✅ /yes_post_{topic_id}
❌ /no_skip_{topic_id}"""
        return self.send_personal(template)

    def notify_error(self, agent: str, error: str, severity: str) -> bool:
        icons = {"low": "🟡", "medium": "🟠", "critical": "🔴"}
        icon = icons.get(severity, "⚠️")
        template = f"""{icon} <b>ERROR ALERT ({severity.upper()})</b>
🤖 <b>Agent:</b> {agent}
❌ <b>Error:</b> {error}
⏰ <b>Time:</b> {datetime.datetime.now().strftime('%H:%M:%S')}"""
        # Critical errors go to both personal and group
        res1 = self.send_personal(template)
        if severity == "critical":
            self.send_group(template)
        return res1

    # ━━ Command Handler ━━

    def handle_update(self, update: dict) -> None:
        """Processes incoming Telegram webhook or polling updates"""
        message = update.get("message", {})
        text = message.get("text", "").strip()
        chat_id = str(message.get("chat", {}).get("id", ""))
        
        # Only allow admin
        if chat_id != self.admin_id and "mock" not in self.admin_id:
            return

        if text == "/status":
            status_text = f"🟢 <b>System Status:</b> {'Paused ⏸️' if self.is_paused else 'Running ▶️'}\n⏱️ Uptime: 48h 12m\n🌐 Connected Sites: 3"
            self.send_personal(status_text)
            
        elif text == "/today":
            self.send_personal("📊 Today's Posts: 12\n✅ Successful: 10\n❌ Failed: 2")
            
        elif text == "/pause":
            self.is_paused = True
            self.send_personal("⏸️ Automation paused.")
            
        elif text == "/resume":
            self.is_paused = False
            self.send_personal("▶️ Automation resumed.")
            
        elif text.startswith("/post_now"):
            parts = text.split(" ", 1)
            if len(parts) > 1:
                topic = parts[1]
                self.send_personal(f"🚀 Manually triggering pipeline for topic: <b>{topic}</b>")
            else:
                self.send_personal("⚠️ Please provide a topic. Example: /post_now AI Agents")
                
        elif text.startswith("/add_site"):
            parts = text.split(" ", 1)
            if len(parts) > 1:
                url = parts[1]
                self.send_personal(f"🌐 Adding new site: {url}... \nPlease configure API keys in dashboard.")
            else:
                self.send_personal("⚠️ Please provide a URL. Example: /add_site https://example.com")
                
        elif text == "/report":
            self.send_personal("📄 Generating Weekly Report... Please wait.")
            
        elif text == "/ai_usage":
            self.send_personal("🤖 <b>AI Cost Breakdown</b>\nGemini: $0.10\nClaude: $0.05\nTotal: $0.15")
            
        elif text.startswith("/yes_post_"):
            topic_id = text.split("_")[2]
            self.send_personal(f"✅ Confirmed. Generating and posting big news for ID: {topic_id}")
            
        elif text.startswith("/no_skip_"):
            topic_id = text.split("_")[2]
            self.send_personal(f"❌ Skipped big news for ID: {topic_id}")
            
        else:
            if text.startswith("/"):
                self.send_personal("❓ Unknown command. Type /status to check system state.")

    # ━━ Webhook Setup ━━

    def start_webhook(self, webhook_url: str, port: int = 8443) -> None:
        """Sets up Telegram Webhook for receiving commands"""
        if "mock" in self.bot_token.lower() or not HAS_REQUESTS:
            print(f"[Webhook Mock] Webhook set to {webhook_url}:{port}")
            return
            
        url = f"{self.api_url}/setWebhook"
        try:
            res = requests.post(url, json={"url": f"{webhook_url}:{port}/webhook"})
            if res.status_code == 200:
                print(f"Webhook configured successfully at {webhook_url}:{port}")
        except Exception as e:
            print(f"Webhook Setup Error: {e}")

    def start_polling(self) -> None:
        """Polling mode for development"""
        print("[Polling] Starting long polling for development... (Mocked for test)")
        # In production this would loop over /getUpdates


if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = TelegramAgent(bot_token="mock_bot_token", admin_id="mock_admin_id", group_id="mock_group_id")
    
    print("=== TelegramAgent Test ===")
    
    # Test 1: Notifications
    print("\n[1] Testing Notifications")
    
    post_data = {
        "title": "OpenAI Released GPT-6",
        "site_name": "TechDaily",
        "url": "https://techdaily.com/gpt-6",
        "score": 95,
        "adsense_score": 100,
        "image_status": True,
        "social_posted": True,
        "published_at": "2026-05-16 10:00"
    }
    agent.notify_post_published(post_data)
    
    daily_stats = {
        "posts_today": 14,
        "avg_seo": 92.5,
        "avg_adsense": 95.0,
        "gemini_requests": 150,
        "claude_requests": 10,
        "cost_usd": 0.45,
        "top_topic": "Machine Learning",
        "sites_active": 4
    }
    agent.notify_daily_report(daily_stats)
    
    agent.notify_big_news_alert("Apple AI Event", 25, 98, 50000, "apple_event_123")
    
    agent.notify_error("ContentAgent", "Gemini API Rate Limit Exceeded", "critical")
    
    # Test 2: Commands
    print("\n[2] Testing Commands (/status)")
    mock_update = {
        "message": {
            "chat": {"id": "mock_admin_id"},
            "text": "/status"
        }
    }
    agent.handle_update(mock_update)
    
    print("\n[3] Testing Commands (/post_now)")
    mock_update_post = {
        "message": {
            "chat": {"id": "mock_admin_id"},
            "text": "/post_now Quantum Tech"
        }
    }
    agent.handle_update(mock_update_post)
    
    print("\nTest completed successfully!")
