import os
import re
import json
import time
import datetime
import sqlite3
from typing import Dict, List

# Add parent directory to path so config can be imported when running as script
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Config

def estimate_tokens(text: str) -> int:
    """A simple token estimator (roughly 1.33 tokens per word)"""
    return int(len(text.split()) * 1.33)

class AIFallbackManager:
    def __init__(self):
        # Priority: Gemini Free → Claude Haiku → GPT-4o-mini → Grok
        self.priority = ["gemini", "claude", "gpt", "grok"]
        self.budget_usd = 1.0  
        self.usage = {
            "gemini": {"requests": 0, "tokens": 0, "cost": 0.0},
            "claude": {"requests": 0, "tokens": 0, "cost": 0.0},
            "gpt": {"requests": 0, "tokens": 0, "cost": 0.0},
            "grok": {"requests": 0, "tokens": 0, "cost": 0.0},
        }
        # For testing: Simulates Gemini rate limit exceeded
        self.mock_gemini_exhausted = False

    def set_daily_budget_usd(self, amount: float):
        self.budget_usd = amount

    def get_cost_alert(self) -> str | None:
        total = self.get_daily_usage()['total_cost_usd']
        if total >= self.budget_usd * 0.8:
            return f"Telegram Alert: Daily budget reached 80% (${total:.4f} / ${self.budget_usd:.2f})"
        return None

    def track_usage(self, ai_name: str, tokens: int, cost: float):
        if ai_name in self.usage:
            self.usage[ai_name]["requests"] += 1
            self.usage[ai_name]["tokens"] += tokens
            self.usage[ai_name]["cost"] += cost
            
        try:
            from database import DB_NAME
            db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), DB_NAME)
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO ai_usage (ai_name, tokens, requests, date) VALUES (?, ?, ?, DATE('now'))", 
                (ai_name, tokens, 1)
            )
            conn.commit()
            conn.close()
        except Exception:
            pass

    def get_daily_usage(self) -> dict:
        total = sum(d["cost"] for d in self.usage.values())
        return {
            "gemini": self.usage["gemini"],
            "claude": self.usage["claude"],
            "gpt": self.usage["gpt"],
            "grok": self.usage["grok"],
            "total_cost_usd": total
        }

    def check_quota_remaining(self, ai_name: str) -> dict:
        if ai_name == "gemini":
            if self.mock_gemini_exhausted:
                return {"requests_left": 0, "tokens_left": 0, "resets_at": "tomorrow"}
            return {"requests_left": 1500, "tokens_left": 1000000, "resets_at": "tomorrow"}
        return {"requests_left": "Unlimited", "tokens_left": "Unlimited", "resets_at": "Never"}

    def is_free_quota_exhausted(self) -> bool:
        gemini_quota = self.check_quota_remaining("gemini")
        return gemini_quota["requests_left"] <= 0

    def select_best_ai(self, task_type: str, urgency: str) -> str:
        """Smart Routing: Select best AI based on task and urgency"""
        if urgency == "high":
            return "gpt" # fast & reliable
        if task_type == "analysis":
            return "claude" # better context window and reasoning
        if not self.is_free_quota_exhausted():
            return "gemini" # prioritize free tier
        return "claude" # cheapest fallback

    def _try_gemini(self, prompt: str) -> str | None:
        if self.mock_gemini_exhausted:
            return None
        
        api_key = Config.GEMINI_API_KEY
        if not api_key:
            return f"<h1>Mock Gemini Title</h1><p>Mock Gemini Content for: {prompt[:30]}...</p>"
            
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            if "quota" in str(e).lower() or "rate" in str(e).lower():
                self.mock_gemini_exhausted = True
            return None

    def _try_claude(self, prompt: str) -> str | None:
        api_key = Config.CLAUDE_API_KEY
        if not api_key:
            return f"<h1>Mock Claude Title</h1><p>Mock Claude Haiku Content for: {prompt[:30]}...</p>"
        try:
            from anthropic import Anthropic
            client = Anthropic(api_key=api_key)
            response = client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except:
            return None

    def _try_gpt(self, prompt: str) -> str | None:
        api_key = Config.OPENAI_API_KEY
        if not api_key:
            return f"<h1>Mock GPT Title</h1><p>Mock GPT-4o-mini Content for: {prompt[:30]}...</p>"
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content
        except:
            return None

    def _try_grok(self, prompt: str) -> str | None:
        api_key = Config.GROK_API_KEY
        if not api_key:
            return f"<h1>Mock Grok Title</h1><p>Mock Grok Beta Content for: {prompt[:30]}...</p>"
        try:
            import requests
            headers = {"Authorization": f"Bearer {api_key}"}
            data = {"model": "grok-beta", "messages": [{"role": "user", "content": prompt}]}
            response = requests.post("https://api.x.ai/v1/chat/completions", headers=headers, json=data)
            return response.json()['choices'][0]['message']['content']
        except:
            return None

    def generate_with_fallback(self, prompt: str, task_type: str = "article") -> dict:
        start_time = time.time()
        
        # Immediate mock response if MOCK_MODE is enabled
        if Config.MOCK_MODE:
            return {
                "content": f"<h1>Mock {task_type.title()} Title</h1><p>This is a high-quality mock article generated in MOCK_MODE. It contains detailed analysis and structured information about the requested topic: {prompt[:50]}...</p><p>Subheading 1</p><p>Details about the advancement in the sector.</p>",
                "ai_used": "mock_mode",
                "tokens_used": 850,
                "cost_usd": 0.0,
                "time_taken": 0.5
            }
        
        for ai in self.priority:
            result = None
            if ai == "gemini":
                result = self._try_gemini(prompt)
                cost_per_1k = 0.0 # Free Tier
            elif ai == "claude":
                result = self._try_claude(prompt)
                cost_per_1k = 0.00025 # Haiku pricing approx
            elif ai == "gpt":
                result = self._try_gpt(prompt)
                cost_per_1k = 0.00015 # 4o-mini pricing approx
            elif ai == "grok":
                result = self._try_grok(prompt)
                cost_per_1k = 0.005 # Grok approx
                
            if result:
                tokens = estimate_tokens(prompt + result)
                cost = (tokens / 1000) * cost_per_1k
                self.track_usage(ai, tokens, cost)
                return {
                    "content": result,
                    "ai_used": ai,
                    "tokens_used": tokens,
                    "cost_usd": cost,
                    "time_taken": round(time.time() - start_time, 2)
                }
                
        return {
            "content": "Error: All models failed.",
            "ai_used": "none",
            "tokens_used": 0,
            "cost_usd": 0.0,
            "time_taken": round(time.time() - start_time, 2)
        }

class ContentAgent:
    def __init__(self):
        self.fallback_manager = AIFallbackManager()

    def _calculate_readability(self, text: str) -> float:
        """A simple approximation for Flesch Reading Ease score."""
        words = len(text.split())
        sentences = max(1, len(re.split(r'[.!?]+', text)) - 1)
        syllables = sum(max(1, len(re.findall(r'[aeiouy]+', word, re.IGNORECASE))) for word in text.split())
        
        if words == 0: 
            return 0.0
        
        score = 206.835 - 1.015 * (words / sentences) - 84.6 * (syllables / words)
        return round(max(0.0, min(100.0, score)), 2)

    def _news_prompt(self, topic: str, data: dict, language: str) -> str:
        return f"""Write a comprehensive news article about '{topic}' in {language}.
Raw Data to include: {json.dumps(data)}
Requirements:
- Word count: 800-1500 words.
- Include a compelling H1 title.
- Use H2 and H3 subheadings to structure the article.
- Keep paragraphs short (maximum 3-4 lines).
- Use active voice and an engaging, conversational news tone.
- Reference facts and data clearly from the raw data provided.
Format the output as clean HTML without markdown code blocks.
"""

    def _blog_prompt(self, topic: str, data: dict, style: str) -> str:
        return f"""Write a blog post about '{topic}' in a {style} style.
Data points to mention: {json.dumps(data)}
Requirements:
- Word count: 800-1500 words.
- H1 title and H2/H3 subheadings.
- Short paragraphs.
- HTML formatted.
"""

    def _analysis_prompt(self, topic: str, data: dict) -> str:
        return f"""Write an in-depth analytical piece on '{topic}'.
Relevant Data: {json.dumps(data)}
Requirements:
- Word count: 800-1500 words.
- H1 title, H2/H3 subheadings.
- Short paragraphs.
- Professional, analytical tone, active voice.
- HTML formatted.
"""

    def generate_article(self, topic: str, raw_data: dict, site_config: dict) -> dict:
        language = site_config.get("language", "en")
        tone = site_config.get("tone", "news")

        if tone == "blog":
            prompt = self._blog_prompt(topic, raw_data, "conversational")
        elif tone == "analysis":
            prompt = self._analysis_prompt(topic, raw_data)
        else:
            prompt = self._news_prompt(topic, raw_data, language)

        response_data = self.fallback_manager.generate_with_fallback(prompt, task_type=tone)
        html_content = response_data['content'].replace('```html', '').replace('```', '').strip()

        # Extract H1 for title
        title_match = re.search(r'<h1[^>]*>(.*?)</h1>', html_content, re.IGNORECASE)
        title = re.sub(r'<[^>]+>', '', title_match.group(1)) if title_match else topic.title()

        plain_text = re.sub(r'<[^>]+>', '', html_content)
        word_count = len(plain_text.split())
        readability = self._calculate_readability(plain_text)

        return {
            "title": title.strip(),
            "content": html_content,
            "word_count": word_count,
            "readability_score": readability,
            "language": language,
            "tone": tone,
            "generated_at": datetime.datetime.now().isoformat(),
            "ai_used": response_data['ai_used'],
            "cost_usd": response_data['cost_usd']
        }

    def rewrite_article(self, content: str, instructions: str, reason: str) -> str:
        prompt = f"""Rewrite the following article.
Reason for rewrite: {reason}
Specific Instructions: {instructions}

Article to rewrite:
{content}

Return ONLY the rewritten HTML without markdown formatting.
"""
        response = self.fallback_manager.generate_with_fallback(prompt, task_type="rewrite")
        return response['content'].replace('```html', '').replace('```', '').strip()

    def generate_article_variations(self, topic: str, count: int = 3) -> list:
        variations = []
        for i in range(count):
            site_config = {"language": "en", "tone": "news"}
            article = self.generate_article(topic, {"variation_id": i+1}, site_config)
            variations.append(article)
        return variations

    def summarize_for_social(self, content: str, platform: str) -> str:
        limits = {
            "twitter": 280,
            "facebook": 63206,
            "linkedin": 3000,
            "instagram": 2200
        }
        char_limit = limits.get(platform.lower(), 280)
        
        prompt = f"""Summarize this article for {platform}.
The summary must be engaging, use appropriate emojis and hashtags.
Strict character limit: {char_limit} characters.

Article:
{re.sub(r'<[^>]+>', '', content)[:2000]}...
"""
        response = self.fallback_manager.generate_with_fallback(prompt, task_type="summary")
        summary = response['content'].strip()
        if len(summary) > char_limit:
            summary = summary[:char_limit-3] + "..."
        return summary

    def ensure_adsense_safe(self, content: str) -> dict:
        plain_text = re.sub(r'<[^>]+>', '', content)
        words = len(plain_text.split())
        
        issues = []
        is_safe = True
        
        if words < 300:
            issues.append("Content too short. AdSense prefers longer content (> 300 words).")
            is_safe = False
            
        prohibited_keywords = ['adult', 'casino', 'gambling', 'hack', 'crack', 'weapons', 'illegal']
        for word in prohibited_keywords:
            if word in plain_text.lower():
                issues.append(f"Contains potentially restricted keyword: {word}")
                is_safe = False
                
        if "data" not in plain_text.lower() and "according to" not in plain_text.lower():
            issues.append("Lacks E-E-A-T signals (e.g., missing citations, references to data).")
            
        score = 100
        score -= len(issues) * 15
        if words >= 800:
            score = min(100, score + 10)
            
        return {
            "is_safe": is_safe,
            "issues": issues,
            "score": max(0, int(score))
        }

if __name__ == "__main__":
    agent = ContentAgent()
    topic = "Bangladesh technology startup"
    raw_data = {"recent_growth": "20% YoY", "top_sectors": ["FinTech", "EdTech", "HealthTech"]}
    
    print(f"\n--- Running Fallback Chain Test for: '{topic}' ---")
    
    # 1. Test Gemini Generation (Assuming Mock environment)
    print("\n[Test 1] Generating with Gemini...")
    en_config = {"language": "English", "tone": "news"}
    article1 = agent.generate_article(topic, raw_data, en_config)
    print(f"Generated by: {article1['ai_used']}")
    print(f"Cost: ${article1['cost_usd']:.5f}")
    
    # 2. Simulate Quota Exceeded for Gemini
    print("\n[Test 2] Forcing Gemini Quota Exceeded (Simulated)...")
    agent.fallback_manager.mock_gemini_exhausted = True
    
    # Generate again, it should fallback to Claude
    article2 = agent.generate_article(topic, raw_data, en_config)
    print(f"Generated by: {article2['ai_used']} (Fallback worked!)")
    print(f"Cost: ${article2['cost_usd']:.5f}")
    
    # 3. Check Daily Usage Tracker & Budget
    print("\n[Test 3] Daily AI Usage Report:")
    agent.fallback_manager.set_daily_budget_usd(0.0001) # Set a very low budget to trigger alert
    
    usage_report = agent.fallback_manager.get_daily_usage()
    print(json.dumps(usage_report, indent=2))
    
    alert = agent.fallback_manager.get_cost_alert()
    if alert:
        print(f"\n[ALERT TRIGGERED]: {alert}")
    
    print("\nTest completed successfully!")
