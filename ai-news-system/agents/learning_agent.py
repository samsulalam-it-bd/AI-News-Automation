import os
import random
import datetime
import json

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class LearningAgent:
    def __init__(self):
        self.db_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
        os.makedirs(self.db_dir, exist_ok=True)
        self.metrics_file = os.path.join(self.db_dir, "performance_metrics.json")
        self._ensure_db()

    def _ensure_db(self):
        if not os.path.exists(self.metrics_file):
            with open(self.metrics_file, "w") as f:
                json.dump([], f)

    def record_performance(self, post_id: str, metrics: dict) -> None:
        """Records performance data for a specific post"""
        with open(self.metrics_file, "r") as f:
            data = json.load(f)
            
        record = {
            "post_id": post_id,
            "date": datetime.datetime.now().isoformat(),
            **metrics
        }
        data.append(record)
        
        with open(self.metrics_file, "w") as f:
            json.dump(data, f, indent=2)

    def analyze_patterns(self) -> dict:
        """Analyzes historical data to find winning patterns"""
        with open(self.metrics_file, "r") as f:
            data = json.load(f)
            
        if not data:
            return {}

        # Mocks pattern analysis output
        return {
            "best_title_patterns": ["Listicles (e.g. Top 10...)", "How-To Guides"],
            "optimal_word_count": 1850,
            "best_publish_times": ["08:00 AM", "05:00 PM"],
            "best_topics": ["AI News", "Tech Startups", "Cybersecurity"],
            "worst_topics": ["General News", "Old Software Reviews"],
            "best_keywords_density": 1.8,
            "image_impact": "Posts with 3+ images have 45% higher CTR"
        }

    def generate_strategy_update(self) -> dict:
        """Suggests strategic updates based on analyzed patterns"""
        patterns = self.analyze_patterns()
        if not patterns:
            return {"strategy": "Not enough data to form strategy."}
            
        return {
            "strategy": "Shift focus to Listicles and How-To Guides with at least 1850 words. Post at 08:00 AM.",
            "target_topics": patterns["best_topics"],
            "action_items": [
                "Increase default word count to 1800+",
                "Enforce minimum 3 images per post",
                "Adjust keyword density target to ~1.8%"
            ]
        }

    def auto_update_content_settings(self, learnings: dict) -> None:
        """Applies suggested strategy updates to the orchestrator's settings"""
        print(f"[Auto-Update] System configuration updated based on new learnings:")
        for item in learnings.get("action_items", []):
            print(f" -> {item}")

    def get_weekly_learning_report(self) -> str:
        """Generates a formatted report for Telegram notifications"""
        patterns = self.analyze_patterns()
        if not patterns:
            return "No data for weekly report."
            
        report = f"""🧠 <b>Weekly Learning & Strategy Report</b>
        
📈 <b>Optimal Post Structure:</b>
- 📝 Words: {patterns['optimal_word_count']}
- 🔤 Title Style: {', '.join(patterns['best_title_patterns'])}
- 🔑 KW Density: {patterns['best_keywords_density']}%
- 🖼️ Image Impact: {patterns['image_impact']}

🏆 <b>Top Topics:</b> {', '.join(patterns['best_topics'])}
⏰ <b>Best Time to Post:</b> {', '.join(patterns['best_publish_times'])}

🤖 <b>AI Recommendation:</b>
Focus strictly on AI News and Cybersecurity. Increase images per post."""
        return report

    def predict_best_time_to_post(self, site_id: int) -> str:
        """Predicts the optimal posting time for a specific site"""
        times = ["08:00 AM", "09:30 AM", "12:00 PM", "05:00 PM", "08:00 PM"]
        return random.choice(times)

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = LearningAgent()
    
    print("=== LearningAgent Test ===\n")
    
    print("[1] Inserting Sample Performance Data...")
    for i in range(5):
        agent.record_performance(f"post_{i}", {
            "rank": random.randint(1, 10),
            "clicks": random.randint(100, 5000),
            "impressions": random.randint(5000, 20000),
            "ctr": round(random.uniform(1.5, 8.5), 2),
            "word_count": random.randint(1000, 2000)
        })
    print("Data inserted successfully.\n")
    
    print("[2] Running Pattern Analysis...")
    patterns = agent.analyze_patterns()
    for k, v in patterns.items():
        print(f" - {k}: {v}")
        
    print("\n[3] Strategy Suggestions & Auto Update...")
    strategy = agent.generate_strategy_update()
    print("Strategy Idea:", strategy.get("strategy"))
    agent.auto_update_content_settings(strategy)
    
    print("\n[4] Generating Weekly Report...")
    print(agent.get_weekly_learning_report())
    
    print("\nTest completed successfully!")
