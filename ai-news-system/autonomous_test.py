import os
import sys
import json
import sqlite3
import datetime
from typing import Dict, List

# Add root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("="*60)
print("   AUTONOMOUS SYSTEM TEST & CONNECTIVITY CHECK")
print("="*60)

def check_db_schema():
    print("\n[Audit] Checking Database Schema...")
    conn = sqlite3.connect("ai_news.db")
    cursor = conn.cursor()
    
    # Check posts table columns
    cursor.execute("PRAGMA table_info(posts)")
    columns = [col[1] for col in cursor.fetchall()]
    required = ['content', 'adsense_score']
    for req in required:
        if req not in columns:
            print(f"   - [ERROR] Missing column '{req}' in 'posts' table.")
        else:
            print(f"   - [OK] Column '{req}' found.")
    
    # Check social_shares table
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='social_shares'")
    if not cursor.fetchone():
        print("   - [ERROR] Table 'social_shares' missing.")
    else:
        print("   - [OK] Table 'social_shares' exists.")
    
    conn.close()

def check_agent_connectivity():
    print("\n[Audit] Testing Agent Data Flow...")
    try:
        from agents.crawler_agent import CrawlerAgent
        from agents.content_agent import ContentAgent
        
        crawler = CrawlerAgent()
        content_agent = ContentAgent()
        
        print("-> Step 1: Crawler.get_news_package('AI')")
        pkg = crawler.get_news_package("AI News")
        
        print("-> Step 2: ContentAgent.generate_article(pkg)")
        # Simulate site_config
        site_config = {"language": "en", "tone": "news"}
        article = content_agent.generate_article(pkg['keyword'], pkg, site_config)
        
        print(f"   - [OK] Article generated: {article['title']} ({article['word_count']} words)")
        return True
    except Exception as e:
        print(f"   - [FAIL] Connectivity error: {e}")
        import traceback
        traceback.print_exc()
        return False

def check_api_mapping():
    print("\n[Audit] Validating Frontend-Backend API Mapping...")
    from api.main import app
    # Mocking FastAPI routes check
    routes = [route.path for route in app.routes]
    required_routes = ['/status', '/posts', '/sites', '/analytics', '/adsense', '/trigger', '/pause', '/resume', '/audit']
    
    for route in required_routes:
        if route in routes:
            print(f"   - [OK] Backend endpoint '{route}' found.")
        else:
            print(f"   - [ERROR] Missing endpoint '{route}'.")

if __name__ == "__main__":
    check_db_schema()
    check_agent_connectivity()
    check_api_mapping()
    print("\n" + "="*60)
    print("   AUTONOMOUS AUDIT COMPLETED")
    print("="*60)
