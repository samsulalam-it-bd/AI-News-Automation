import os
import sys
import uuid
import datetime
import threading
import time

from config import Config
from database import init_db

from agents.trend_predictor import TrendPredictor
from agents.crawler_agent import CrawlerAgent
from agents.content_agent import ContentAgent
from agents.seo_agent import SEOAgent
from agents.image_agent import ImageAgent
from agents.qa_agent import QAAgent
from agents.publisher_agent import PublisherAgent
from agents.telegram_agent import TelegramAgent
from agents.social_agent import SocialMediaAgent
from agents.indexer_agent import IndexerAgent
from agents.learning_agent import LearningAgent
class NewsOrchestrator:
    def __init__(self):
        init_db()
        self.config = Config()
        
        self.is_running = False
        self.is_paused = False
        self.queue = []
        self.daily_limits = {}
        self.start_time = None
        self.today_posts = 0
        self.last_error = "None"
        
        # Initialize Agents
        self.trend_predictor = TrendPredictor()
        self.crawler = CrawlerAgent()
        self.content_agent = ContentAgent()
        self.seo_agent = SEOAgent()
        self.image_agent = ImageAgent()
        self.qa_agent = QAAgent()
        self.publisher = PublisherAgent()
        self.social_agent = SocialMediaAgent()
        self.indexer = IndexerAgent()
        self.learning = LearningAgent()
        self.telegram = TelegramAgent()

    # ━━ Pipeline execution ━━
    
    def run_trend_detection_loop(self) -> None:
        """Runs every 30 minutes to find new trends"""
        print("[Orchestrator] Running trend detection...")
        # Simulated trend detection
        if not self.is_paused:
            self.add_to_queue("Latest Tech Updates", priority=1, site_ids="all")
            
    def process_queue(self) -> None:
        """Processes items in the queue sequentially"""
        if self.is_paused or not self.queue:
            return
            
        # Get highest priority item
        self.queue.sort(key=lambda x: x["priority"], reverse=True)
        item = self.queue.pop(0)
        
        print(f"[Orchestrator] Processing queue item: {item['topic']}")
        
        if self.check_big_news(item['topic']):
            self.request_big_news_confirmation(item['topic'])
            # Normally don't process until confirmed, but skipping for simulation
            return
            
        # Simulate processing time
        time.sleep(1)
        self.today_posts += 1
        print(f"[Orchestrator] Successfully processed: {item['topic']}")

    # ━━ Queue Management ━━
    
    def add_to_queue(self, topic: str, priority: int, site_ids: list | str) -> str:
        q_id = f"q_{uuid.uuid4().hex[:6]}"
        self.queue.append({
            "id": q_id,
            "topic": topic,
            "priority": priority,
            "site_ids": site_ids,
            "added_at": datetime.datetime.now().isoformat()
        })
        return q_id

    def get_queue(self) -> list:
        return self.queue

    def clear_queue(self) -> None:
        self.queue = []

    def set_daily_limit(self, site_id: int, count: int) -> None:
        self.daily_limits[site_id] = count

    # ━━ Big News Protocol ━━
    
    def check_big_news(self, topic: str) -> bool:
        """Checks if a topic is going viral (e.g., 5+ competing posts)"""
        # Mock logic
        return "big news" in topic.lower() or "alert" in topic.lower()

    def request_big_news_confirmation(self, topic: str) -> None:
        print(f"[Big News] Requesting confirmation for topic: {topic}")
        if self.telegram:
            self.telegram.notify_big_news_alert(topic, count=6, rank_pct=90, traffic=50000, topic_id=topic.replace(" ", "_"))
        else:
            print("[Telegram] Big News Alert sent.")

    # ━━ System Control ━━
    
    def start(self) -> None:
        self.is_running = True
        self.is_paused = False
        self.start_time = datetime.datetime.now()
        print("[System] Orchestrator started.")
        if self.telegram:
            self.telegram.send_personal("🚀 <b>System Started</b>\nAI News Automation is now running.")

    def pause(self) -> None:
        self.is_paused = True
        print("[System] Orchestrator paused.")

    def resume(self) -> None:
        self.is_paused = False
        print("[System] Orchestrator resumed.")

    def stop(self) -> None:
        self.is_running = False
        self.is_paused = False
        print("[System] Orchestrator stopped.")

    def get_status(self) -> dict:
        uptime = "0s"
        if self.start_time:
            delta = datetime.datetime.now() - self.start_time
            uptime = str(delta).split(".")[0]
            
        return {
            "running": self.is_running,
            "paused": self.is_paused,
            "queue_size": len(self.queue),
            "today_posts": self.today_posts,
            "active_sites": 3, # Mock
            "ai_quota_remaining": {"gemini": 1400, "claude": 950},
            "last_error": self.last_error,
            "uptime": uptime
        }

    # ━━ Dry Run Mode ━━
    
    def dry_run(self, topic: str) -> dict:
        """Simulates all steps using MOCK_MODE for a full pipeline proof-of-concept"""
        print(f"\n[DRY RUN] Started for Topic: '{topic}'")
        
        # 1. Crawler
        print("--> Agent 1: CrawlerAgent (Fetching News)")
        pkg = self.crawler.get_news_package(topic)
        
        # 2. Content
        print("--> Agent 2: ContentAgent (Writing Article)")
        article = self.content_agent.generate_article(topic, pkg, {"language": "en", "tone": "news"})
        
        # 3. SEO
        print("--> Agent 3: SEOAgent (Optimizing SEO)")
        seo_pkg = self.seo_agent.get_full_seo_package(article['content'], topic, {"site_name": "Mock News", "url": "https://mock.com"})
        
        # 4. Image
        print("--> Agent 4: ImageAgent (Sourcing Image)")
        img_pkg = self.image_agent.get_image_package(topic, seo_pkg['focus_keyword'])
        article['featured_image_path'] = img_pkg['featured_image']['local_path']
        
        # 5. QA
        print("--> Agent 5: QAAgent (Reviewing Quality)")
        qa_res = self.qa_agent.run_full_qa({**article, **seo_pkg})
        
        # 6. Publish
        print("--> Agent 6: PublisherAgent (Simulating Publish)")
        # Merge article and SEO for publisher
        final_pkg = {**article, **seo_pkg}
        pub_res = self.publisher.publish_wordpress(final_pkg, {"name": "Mock WP", "url": "https://mock.site", "api_key": "admin:mock"})
        
        # 7. Index
        print("--> Agent 7: IndexerAgent (Requesting Indexing)")
        idx_res = self.indexer.submit_indexnow(pub_res['post_url'], "mock_key", "mock.site")
        
        # 8. Social
        print("--> Agent 8: SocialAgent (Preparing Social Shares)")
        soc_res = self.social_agent.generate_all_platforms(final_pkg)
        
        print(f"\n[DRY RUN] Success! Post URL: {pub_res['post_url']}")
        
        return {
            "success": True,
            "post_id": pub_res['post_id'],
            "post_url": pub_res['post_url'],
            "qa_score": qa_res['seo_score'],
            "social_posts": len(soc_res)
        }

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    orchestrator = NewsOrchestrator()
    orchestrator.start()
    
    print("\n[1] Running Dry Run...")
    dry_run_res = orchestrator.dry_run("technology news")
    print(dry_run_res)
    
    print("\n[2] Checking System Status...")
    status = orchestrator.get_status()
    print(status)
    
    print("\n[3] Adding Topic to Queue...")
    q_id = orchestrator.add_to_queue("AI Trends 2026", priority=1, site_ids=["all"])
    print(f"Added ID: {q_id}")
    
    print("\n[4] Checking System Status Again...")
    status2 = orchestrator.get_status()
    print(f"Queue Size: {status2['queue_size']}")
    
    print("\n[5] Simulating Queue Processing...")
    orchestrator.process_queue()
    print(f"Queue Size After Process: {len(orchestrator.get_queue())}")
    
    orchestrator.stop()
