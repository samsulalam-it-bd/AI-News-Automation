import os
import time
import random
import sqlite3
import datetime
from typing import List, Dict, Callable

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import DB_NAME

class TrendAgent:
    SUPPORTED_COUNTRIES = {
        "BD": "Bangladesh", "US": "United States", "IN": "India",
        "GB": "United Kingdom", "CA": "Canada", "AU": "Australia",
        "SG": "Singapore", "MY": "Malaysia", "PK": "Pakistan"
    }

    CATEGORIES = ["technology", "business", "sports", "health", "entertainment", "science", "politics"]

    def __init__(self):
        self.db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), DB_NAME)

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    # ━━ Main Functions ━━

    def get_trending_topics(self, category: str, country: str = "BD", max_results: int = 20) -> List[Dict]:
        """
        Fetches trending topics. (Using mock data for demonstration, 
        in production this would integrate with Google Trends API / pytrends / Twitter API)
        """
        category = category.lower()
        if category not in self.CATEGORIES:
            category = "technology"
            
        if country not in self.SUPPORTED_COUNTRIES:
            country = "BD"

        # Mocking Google Trends Data
        mock_trends = []
        base_keywords = [
            f"AI startup {country}", f"New smartphone launch", f"Cybersecurity {category}",
            f"{category.capitalize()} breakthrough", f"Tech jobs in {country}", 
            "Crypto regulations", "5G network expansion", "Space exploration updates",
            "Gaming console leak", "Local e-commerce growth", f"Cloud computing in {country}",
            "Tech stock market update", "Electric vehicle battery news", "Hackers target casino" # added an unsafe word for testing
        ]

        for i in range(min(max_results, len(base_keywords) * 2)):
            keyword = random.choice(base_keywords) + (f" {random.randint(1,100)}" if i >= len(base_keywords) else "")
            mock_trends.append({
                "keyword": keyword,
                "trend_score": random.randint(50, 100),
                "volume": random.randint(1000, 500000),
                "related_queries": [f"{keyword} meaning", f"{keyword} news", f"why {keyword}"],
                "region": country,
                "first_seen": datetime.datetime.now().isoformat(),
                "category": category
            })
            
        # Deduplicate by keyword
        unique_trends = {t['keyword']: t for t in mock_trends}.values()
        return sorted(list(unique_trends), key=lambda x: x['trend_score'], reverse=True)[:max_results]

    def filter_new_trends(self, trends: List[Dict], hours_back: int = 24) -> List[Dict]:
        """Filters out trends that have already been used in the database recently."""
        filtered = []
        cutoff_time = datetime.datetime.now() - datetime.timedelta(hours=hours_back)
        
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            for trend in trends:
                # Check if keyword exists and was used recently
                cursor.execute(
                    "SELECT id FROM trends WHERE keyword = ? AND used = 1 AND first_seen > ?",
                    (trend['keyword'], cutoff_time.isoformat())
                )
                if not cursor.fetchone():
                    filtered.append(trend)
                    
            conn.close()
        except Exception as e:
            print(f"DB Error: {e}")
            return trends  # Fallback to returning all if DB fails

        return filtered

    def get_related_keywords(self, keyword: str, count: int = 15) -> List[str]:
        """Gets related keywords. (Mocked for testing)"""
        prefixes = ["what is", "how to", "best", "top"]
        suffixes = ["news", "update", "2026", "review"]
        
        related = [f"{keyword} {s}" for s in random.sample(suffixes, min(2, len(suffixes)))]
        related += [f"{p} {keyword}" for p in random.sample(prefixes, min(2, len(prefixes)))]
        
        for i in range(count - len(related)):
            related.append(f"{keyword} query {i+1}")
            
        return related[:count]

    def get_trending_now(self, country: str = "BD") -> List[Dict]:
        """Real-time trending across all categories."""
        return self.get_trending_topics("technology", country=country, max_results=10)

    # ━━ Smart Trend Analysis ━━

    def score_trend_potential(self, keyword: str, trend_data: Dict) -> Dict:
        """Scores a trend based on viral potential and adsense safety."""
        # Calculate Viral Score (0-100)
        base_score = trend_data.get('trend_score', 50)
        volume = trend_data.get('volume', 1000)
        
        viral_score = (base_score * 0.4) + (min(volume, 100000) / 100000 * 60)
        
        # Competition
        if volume > 100000: competition = "high"
        elif volume > 20000: competition = "medium"
        else: competition = "low"
        
        # AdSense Safety Check (basic keyword filter)
        unsafe_words = ['hack', 'crack', 'adult', 'casino', 'gambling', 'illegal', 'gore', 'weapon']
        adsense_friendly = not any(word in keyword.lower() for word in unsafe_words)
        
        # Best time to post
        best_times = ["08:00 AM", "10:30 AM", "02:00 PM", "06:00 PM", "08:30 PM"]
        best_time = random.choice(best_times)
        
        # Recommendation
        if viral_score > 80 and adsense_friendly and competition != "high":
            rec = "Highly Recommended - Fast Publish"
        elif not adsense_friendly:
            rec = "Avoid - AdSense Risk"
        else:
            rec = "Standard Publish"
            
        return {
            "viral_score": round(min(100.0, viral_score), 2),
            "competition": competition,
            "adsense_friendly": adsense_friendly,
            "best_time_to_post": best_time,
            "estimated_traffic": int(volume * 0.15), # rough estimate
            "recommendation": rec
        }

    def select_best_topics(self, trends: List[Dict], count: int = 5) -> List[Dict]:
        """Scores all trends and selects the best ones for publishing."""
        scored_trends = []
        for trend in trends:
            analysis = self.score_trend_potential(trend['keyword'], trend)
            
            # Combine trend data with its analysis
            trend_with_score = trend.copy()
            trend_with_score.update(analysis)
            
            # Filter out adsense-unsafe topics automatically from best picks
            if analysis['adsense_friendly']:
                scored_trends.append(trend_with_score)
                
        # Sort by viral_score descending
        scored_trends.sort(key=lambda x: x['viral_score'], reverse=True)
        return scored_trends[:count]

    # ━━ Country Support ━━

    def get_country_specific_trends(self, country: str, category: str) -> List[Dict]:
        return self.get_trending_topics(category, country)

    # ━━ Monitor Mode ━━

    def monitor_loop(self, category: str, country: str, callback: Callable, interval: int = 30) -> None:
        """Background monitor loop that triggers callback on new trends."""
        print(f"Starting Monitor Mode for '{category}' in {country} (Interval: {interval}s)...")
        try:
            while True:
                print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Checking for new trends...")
                trends = self.get_trending_topics(category, country, max_results=10)
                new_trends = self.filter_new_trends(trends, hours_back=24)
                
                if new_trends:
                    best = self.select_best_topics(new_trends, count=1)
                    if best:
                        trend_topic = best[0]
                        print(f"🔥 New High-Potential Trend Detected: {trend_topic['keyword']}")
                        
                        # Call the callback function
                        callback(trend_topic)
                        
                        # Save to database to mark as used
                        try:
                            conn = self._get_connection()
                            cursor = conn.cursor()
                            cursor.execute(
                                "INSERT INTO trends (keyword, category, country, score, first_seen, used) VALUES (?, ?, ?, ?, ?, ?)",
                                (trend_topic['keyword'], category, country, trend_topic['viral_score'], datetime.datetime.now().isoformat(), 1)
                            )
                            conn.commit()
                            conn.close()
                        except Exception as e:
                            print(f"Failed to save trend: {e}")
                            
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\nMonitor Mode stopped gracefully.")


if __name__ == "__main__":
    agent = TrendAgent()
    test_country = "BD"
    test_category = "technology"
    
    print(f"--- TrendAgent Test: {test_country} | {test_category.capitalize()} ---")
    
    # 1. Get Trending Topics
    print("\n[Fetching Trends...]")
    all_trends = agent.get_trending_topics(test_category, test_country, max_results=15)
    print(f"Found {len(all_trends)} trends in raw data.")
    
    # 2. Score and Filter Best Topics
    print("\n[Scoring & Selecting Best 5 Topics...]")
    best_topics = agent.select_best_topics(all_trends, count=5)
    
    for idx, t in enumerate(best_topics, 1):
        print(f"\n#{idx} Keyword: {t['keyword']}")
        print(f"   Volume: {t['volume']}")
        print(f"   Viral Score: {t['viral_score']}/100")
        print(f"   Competition: {t['competition']}")
        print(f"   AdSense Friendly: {t['adsense_friendly']}")
        print(f"   Recommendation: {t['recommendation']}")
        print(f"   Post Time: {t['best_time_to_post']}")

    print("\nTest completed successfully!")
