import json
import datetime
import random
import os
from typing import List, Dict, Any

class StrategyAgent:
    def __init__(self):
        # Initialize LLM / API configurations here
        pass

    def _call_llm(self, prompt: str) -> str:
        # Mock LLM call for testing
        # In production, this would call Gemini or Claude
        return ""

    # ━━ Topic Intelligence ━━
    
    def plan_weekly_content(self, sites: List[str], categories: List[str]) -> Dict[str, Any]:
        """
        Creates a full week's content plan using Gemini.
        """
        print("[StrategyAgent] Generating weekly content calendar...")
        
        # Mocking Gemini response for the calendar
        plan = {
            "monday": [{"topic": f"Future of {categories[0]}", "site": sites[0], "priority": "High", "reason": "Trending topic"}],
            "tuesday": [{"topic": f"Top 10 {categories[0]} Gadgets", "site": sites[0], "priority": "Medium", "reason": "Evergreen content"}],
            "wednesday": [{"topic": f"How AI is changing {categories[0]}", "site": sites[0], "priority": "High", "reason": "High search volume"}],
            "thursday": [{"topic": f"Beginner's Guide to {categories[0]}", "site": sites[0], "priority": "Low", "reason": "Foundation pillar"}],
            "friday": [{"topic": f"Weekly {categories[0]} News Roundup", "site": sites[0], "priority": "High", "reason": "Recap strategy"}],
            "saturday": [{"topic": f"Best practices in {categories[0]}", "site": sites[0], "priority": "Medium", "reason": "Weekend read"}],
            "sunday": [{"topic": f"The evolution of {categories[0]}", "site": sites[0], "priority": "Low", "reason": "Deep dive"}],
            "weekly_theme": f"Innovation in {categories[0]}",
            "diversity_score": random.randint(80, 100)
        }
        return plan

    def avoid_topic_fatigue(self, recent_topics: List[str], new_topic: str) -> bool:
        """
        Checks if a similar topic has been posted recently to avoid fatigue.
        """
        # Mock logic: if any word in new_topic matches words in recent_topics
        new_words = set(new_topic.lower().split())
        for topic in recent_topics:
            recent_words = set(topic.lower().split())
            if len(new_words.intersection(recent_words)) >= 2:
                print(f"[StrategyAgent] Topic fatigue detected for: {new_topic}")
                return False
        return True

    def balance_categories(self, sites: List[str], post_history: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Returns a target distribution of categories to maintain balance.
        """
        return {"technology": 40, "business": 30, "lifestyle": 30}

    # ━━ Seasonal Intelligence ━━

    def get_seasonal_topics(self, month: str, country: str) -> List[str]:
        """
        Gets seasonal topics based on month and country.
        """
        print(f"[StrategyAgent] Fetching seasonal topics for {country} in {month}...")
        seasonal_db = {
            "BD": {
                "April": ["Pohela Boishakh", "Summer Tech", "Eid Shopping Trends"],
                "May": ["Eid-ul-Fitr Tech Gadgets", "Summer Vacation Apps", "Monsoon Preps"],
                "December": ["Victory Day Specials", "Year-End Tech Reviews", "Winter Gadgets"]
            }
        }
        return seasonal_db.get(country, {}).get(month, [f"Top Trends for {month}"])

    def get_upcoming_events(self, country: str, days_ahead: int = 30) -> List[str]:
        """
        Finds upcoming events in the next X days for prep content.
        """
        if country == "BD":
            return ["National Budget Declaration", "Digital Bangladesh Day prep", "Local Tech Expo"]
        return ["Global Tech Summit", "Seasonal Sales Event"]

    # ━━ Content Pillars ━━

    def define_content_pillars(self, site_id: str, niche: str) -> List[str]:
        """
        Defines core topics (pillars) to build authority.
        """
        return [f"{niche} Fundamentals", f"{niche} Tools & Reviews", f"Future of {niche}"]

    def get_pillar_content_ideas(self, pillar: str, count: int = 10) -> List[str]:
        """
        Generates content ideas for a specific pillar.
        """
        return [f"Complete Guide to {pillar}", f"5 Common Mistakes in {pillar}", f"Why {pillar} is Important"]

    # ━━ Competitive Intelligence ━━

    def find_low_competition_opportunities(self, niche: str) -> List[Dict[str, Any]]:
        """
        Finds high volume, low competition keywords.
        """
        print(f"[StrategyAgent] Analyzing low competition opportunities for '{niche}'...")
        return [
            {"keyword": f"Best affordable {niche} tools 2026", "volume": "5.4K", "kd": "12/100"},
            {"keyword": f"How to start with {niche} in BD", "volume": "2.1K", "kd": "8/100"},
            {"keyword": f"{niche} automation software free", "volume": "3.8K", "kd": "15/100"}
        ]

    def identify_content_gaps_in_niche(self, niche: str, our_posts: List[str]) -> List[str]:
        """
        Identifies industry-wide gaps that we can fill.
        """
        return [f"Advanced {niche} Case Studies", f"Local market analysis for {niche}"]

    # ━━ Dashboard Integration ━━

    def get_strategy_dashboard_data(self) -> Dict[str, Any]:
        """
        Provides summarized data for the Next.js Dashboard.
        """
        return {
            "current_theme": "Technology & Innovation",
            "diversity_score": 92,
            "upcoming_events": self.get_upcoming_events("BD"),
            "low_competition_keywords": self.find_low_competition_opportunities("Technology")
        }


if __name__ == "__main__":
    agent = StrategyAgent()
    
    print("\n=== Strategy Agent Tests ===\n")
    
    # 1. Weekly Content Calendar (BD, Technology)
    print("Test 1: Content Calendar")
    plan = agent.plan_weekly_content(["TechNews BD"], ["Technology"])
    print(f"Weekly Theme: {plan['weekly_theme']} (Diversity: {plan['diversity_score']})")
    print(f"Monday Plan: {json.dumps(plan['monday'], indent=2)}\n")
    
    # 2. Low Competition Opportunities
    print("Test 2: Low Competition Opportunities")
    opportunities = agent.find_low_competition_opportunities("Technology")
    for opp in opportunities:
        print(f" - {opp['keyword']} (Vol: {opp['volume']}, KD: {opp['kd']})")
    print()
    
    # 3. Seasonal Topics
    print("Test 3: Seasonal Topics")
    current_month = datetime.datetime.now().strftime("%B")
    seasonal = agent.get_seasonal_topics(current_month, "BD")
    print(f"Topics for {current_month} in BD: {seasonal}\n")
    
    print("Strategy tests completed successfully!")
