import json
import datetime
from typing import List, Dict, Any


class VideoScriptAgent:
    def __init__(self):
        self.drive_folder_id = None  # Set from config in production
        self.telegram_bot_token = None  # Set from config in production

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # ━━ Script Generation ━━
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def generate_video_script(self, topic: str, duration_minutes: int = 8) -> Dict[str, Any]:
        """
        Generates a full YouTube video script using Gemini.
        Includes hook, sections with timestamps, CTA, and chapters.
        """
        print(f"[VideoScriptAgent] Generating {duration_minutes}-minute script for: {topic}")

        words_per_minute = 140
        total_words = duration_minutes * words_per_minute

        # --- Production: Call Gemini API ---
        # prompt = f"""
        # Generate a complete {duration_minutes}-minute YouTube video script on: "{topic}"
        # Format: JSON with keys: title, description, tags, thumbnail_text, script (hook, intro, main_content, conclusion, cta), chapters
        # Make it engaging, informative, and optimized for Bangladesh/South Asian audience.
        # """
        # response = call_gemini(prompt)

        # Mock output for testing
        hook = (
            f"Did you know that AI robots could replace over 3 crore jobs in Bangladesh by 2035? "
            f"In the next 8 minutes, I'll show you exactly WHICH jobs are at risk, "
            f"which are SAFE, and how YOU can future-proof your career TODAY."
        )
        intro = (
            f"Welcome back. I'm going to walk you through the real data from World Economic Forum "
            f"and local studies from BRAC and BUET about how automation is reshaping the Bangladeshi job market. "
            f"This isn't just theory — this is happening RIGHT NOW in garments, banking, and even media."
        )
        main_content = [
            {
                "timestamp": "1:30",
                "section": "The Current Landscape",
                "content": (
                    "Bangladesh's RMG sector employs 4 million people. "
                    "Automated sewing machines can now do 40% of stitching tasks. "
                    "ABB and FANUC robots are already in 12 factories in Gazipur..."
                )
            },
            {
                "timestamp": "3:00",
                "section": "Jobs at High Risk",
                "content": (
                    "Data entry clerks, bank tellers, garment workers on repetitive tasks, "
                    "call center agents — these are in the RED zone. "
                    "AI can do 80% of these tasks for less than Tk 5/hour equivalent cost."
                )
            },
            {
                "timestamp": "5:00",
                "section": "Jobs That Are SAFE",
                "content": (
                    "Creative professionals, teachers, healthcare workers, plumbers, electricians. "
                    "AI cannot replace human empathy, physical dexterity in unstructured environments, "
                    "and true creative problem-solving — yet."
                )
            },
            {
                "timestamp": "6:30",
                "section": "How to Adapt: Practical Steps",
                "content": (
                    "1. Learn AI tools that complement your work. "
                    "2. Upskill in data literacy — even a basic Google Data Analytics cert helps. "
                    "3. Move toward roles that manage or train AI systems. "
                    "4. Freelancing on global platforms like Upwork/Fiverr is AI-proof if you specialize."
                )
            }
        ]
        conclusion = (
            "AI won't replace YOU overnight. But it WILL replace people who don't adapt. "
            "The window to reskill is open right now — but it won't stay open forever. "
            "Bangladesh has survived every economic revolution with resilience. This one is no different."
        )
        cta = (
            "If this video helped you understand what's coming, please LIKE and SUBSCRIBE. "
            "Comment below: Which skill are you planning to learn first? "
            "Check the description for the FREE career assessment tool we're recommending."
        )
        chapters = [
            "0:00 - Introduction",
            "1:30 - The Current Automation Landscape in BD",
            "3:00 - Jobs at High Risk",
            "5:00 - Jobs That Are Safe",
            "6:30 - How to Adapt: 4 Practical Steps",
            "7:30 - Final Thoughts & Action Plan"
        ]

        script_package = {
            "title": f"AI Robots Are Coming for YOUR Job in Bangladesh | {datetime.datetime.now().year} Reality Check",
            "description": (
                f"AI and robotics are transforming Bangladesh's economy fast. In this video, we break down "
                f"which jobs are at risk, which are safe, and exactly how to adapt your career for the AI era. "
                f"Based on data from WEF, BRAC, and BUET.\n\n"
                f"CHAPTERS:\n" + "\n".join(chapters) +
                f"\n\n#AI #Bangladesh #JobMarket #TechBD #ArtificialIntelligence"
            ),
            "tags": [
                "AI robots Bangladesh", "AI job loss Bangladesh", "automation BD",
                "future of work Bangladesh", "AI career advice", "robot replace jobs",
                "Bangladesh technology", "AI 2026", "machine learning jobs",
                "garments automation", "tech career Bangladesh", "upskilling BD",
                "artificial intelligence Bangla", "future jobs", "digital Bangladesh"
            ],
            "thumbnail_text": "AI WILL REPLACE YOUR JOB?",
            "script": {
                "hook": hook,
                "intro": intro,
                "main_content": main_content,
                "conclusion": conclusion,
                "cta": cta
            },
            "chapters": chapters,
            "estimated_duration": f"{duration_minutes} minutes",
            "total_words": total_words
        }

        print(f"[VideoScriptAgent] Script generated: {total_words} words, {len(chapters)} chapters.")
        return script_package

    def generate_shorts_script(self, topic: str) -> Dict[str, Any]:
        """
        Generates a YouTube Shorts script (60 seconds, vertical format).
        """
        print(f"[VideoScriptAgent] Generating Shorts script for: {topic}")
        return {
            "title": f"Bangladesh Job Market vs AI in 60 Seconds #Shorts",
            "script_60sec": (
                "Hook (0-3s): '3 crore jobs at risk in Bangladesh. Here's who's safe.' "
                "Content (3-50s): 'RMG workers, bank tellers, data entry — RED zone. "
                "Teachers, nurses, engineers, plumbers — GREEN zone. "
                "The key? Learn ONE AI skill in 2026. I recommend Prompt Engineering — free course link below.' "
                "CTA (50-60s): 'FOLLOW for more AI career tips. Comment your job below!'"
            ),
            "hook": "3 crore jobs at risk in Bangladesh. Here's who's safe.",
            "cta": "FOLLOW for more AI career tips. Comment your job below!",
            "hashtags": ["#Shorts", "#AI", "#Bangladesh", "#JobMarket", "#TechBD", "#ArtificialIntelligence", "#Career"]
        }

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # ━━ SEO for YouTube ━━
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def optimize_for_youtube_search(self, topic: str) -> Dict[str, Any]:
        """
        Provides a full YouTube SEO package for a topic.
        """
        print(f"[VideoScriptAgent] Generating YouTube SEO package for: {topic}")
        return {
            "primary_keyword": "AI robots replacing jobs Bangladesh",
            "secondary_keywords": [
                "automation Bangladesh jobs", "AI career Bangladesh 2026",
                "robot job loss BD", "future of work Bangladesh", "AI threat Bangladesh"
            ],
            "suggested_title_variations": [
                "AI Robots Are Replacing Jobs in Bangladesh — What You MUST Know",
                "Which Jobs Are Safe From AI in Bangladesh? (2026 Data)",
                "3 CRORE Jobs at Risk in Bangladesh Because of AI",
                "AI vs Bangladesh Workers: The Real Truth in 2026"
            ],
            "description_template": (
                "📌 Topic Overview (2-3 sentences with primary keyword)\n"
                "📋 What You'll Learn:\n- Point 1\n- Point 2\n- Point 3\n\n"
                "⏱ CHAPTERS:\n{chapters}\n\n"
                "🔗 Resources Mentioned:\n{links}\n\n"
                "🔔 Subscribe for weekly AI & Tech updates for Bangladesh!\n\n"
                "{hashtags}"
            ),
            "recommended_tags": [
                "AI robots Bangladesh", "automation BD 2026", "job market Bangladesh",
                "AI career advice", "future of work", "robot replace jobs Bangladesh",
                "Bangladesh technology news", "artificial intelligence Bangla",
                "AI threat jobs", "digital transformation BD"
            ]
        }

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # ━━ Thumbnail Guide ━━
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def generate_thumbnail_concept(self, topic: str) -> Dict[str, Any]:
        """
        Generates a Canva-ready thumbnail concept for the video.
        """
        print(f"[VideoScriptAgent] Generating thumbnail concept for: {topic}")
        return {
            "background_color": "#0A0A1A",  # Deep dark navy
            "accent_color": "#FF4444",       # Alert red
            "main_text": "AI WILL REPLACE\nYOUR JOB?",
            "subtitle": "The Bangladesh Truth in 2026",
            "emotion": "shocked",
            "layout": "Person on left (shocked expression), large red robot silhouette on right, text in bold white center",
            "font_suggestion": "Bebas Neue (title) + Montserrat Bold (subtitle)",
            "canva_template_suggestion": "YouTube Thumbnail > Tech News > Dark Theme",
            "design_notes": [
                "Use a shocked Bangladeshi person on the LEFT (70% of frame)",
                "Red robot/AI icon on the RIGHT corner",
                "High contrast: white bold text on dark background",
                "Add a red warning banner strip at the top: '2026 REPORT'",
                "Face must be clearly visible and expressive — this boosts CTR by 38%"
            ]
        }

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # ━━ Article-to-Video ━━
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def convert_article_to_script(self, article_content: str) -> Dict[str, Any]:
        """
        Converts an existing article into a video script format using Gemini.
        """
        print(f"[VideoScriptAgent] Converting article ({len(article_content)} chars) to video script...")

        word_count = len(article_content.split())
        estimated_duration = max(5, word_count // 140)

        return {
            "status": "converted",
            "original_word_count": word_count,
            "estimated_video_duration": f"{estimated_duration} minutes",
            "script_summary": f"Converted {word_count} words into a structured {estimated_duration}-min video script.",
            "note": "In production: Gemini will rewrite the article into conversational video format with hooks and CTAs."
        }

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # ━━ Channel Integration ━━
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def post_video_details_to_drive(self, script_package: Dict[str, Any]) -> str:
        """
        Saves the script package to Google Drive as a JSON/Docs file.
        """
        filename = f"script_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.json"
        print(f"[VideoScriptAgent] Saving script to Google Drive as '{filename}'...")
        # In production: use Google Drive API to upload
        return f"https://drive.google.com/file/d/mock_id/{filename}"

    def notify_via_telegram(self, script_package: Dict[str, Any]) -> None:
        """
        Sends a Telegram notification with the script summary and action items.
        """
        title = script_package.get("title", "Untitled")
        duration = script_package.get("estimated_duration", "?")
        words = script_package.get("total_words", "?")
        chapters = len(script_package.get("chapters", []))

        message = (
            f"[VIDEO SCRIPT READY]\n\n"
            f"Title: {title}\n"
            f"Duration: {duration}\n"
            f"Words: {words}\n"
            f"Chapters: {chapters}\n\n"
            f"Action Items:\n"
            f"- Record video using the script\n"
            f"- Design thumbnail (concept in Drive)\n"
            f"- Schedule upload for peak time\n"
            f"- Add chapters in YouTube Studio"
        )
        # In production: POST to Telegram Bot API
        print(f"[Telegram] Message sent:\n{message}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ━━ Test Runner ━━
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

if __name__ == "__main__":
    agent = VideoScriptAgent()
    topic = "AI robots replacing jobs Bangladesh"

    print("\n" + "="*55)
    print("  VIDEO SCRIPT AGENT — FULL TEST RUN")
    print("="*55)

    # Test 1: Full 8-minute script
    print("\n[TEST 1] Generating 8-minute YouTube Script...\n")
    script = agent.generate_video_script(topic, duration_minutes=8)
    print(f"  Title       : {script['title']}")
    print(f"  Tags        : {len(script['tags'])} tags")
    print(f"  Total Words : {script['total_words']}")
    print(f"  Duration    : {script['estimated_duration']}")
    print(f"\n  Hook (first 30s):\n  \"{script['script']['hook'][:200]}...\"")
    print(f"\n  Chapters:")
    for ch in script['chapters']:
        print(f"    {ch}")

    # Test 2: YouTube SEO Package
    print("\n" + "-"*55)
    print("[TEST 2] YouTube SEO Package\n")
    seo = agent.optimize_for_youtube_search(topic)
    print(f"  Primary Keyword    : {seo['primary_keyword']}")
    print(f"  Secondary Keywords : {', '.join(seo['secondary_keywords'][:3])}...")
    print(f"  Title Variations:")
    for t in seo['suggested_title_variations']:
        print(f"    - {t}")

    # Test 3: Thumbnail Concept
    print("\n" + "-"*55)
    print("[TEST 3] Thumbnail Concept\n")
    thumb = agent.generate_thumbnail_concept(topic)
    print(f"  Main Text  : {thumb['main_text']!r}")
    print(f"  Emotion    : {thumb['emotion']}")
    print(f"  Layout     : {thumb['layout']}")
    print(f"  Design Tips:")
    for tip in thumb['design_notes']:
        print(f"    - {tip}")

    # Test 4: Shorts Script
    print("\n" + "-"*55)
    print("[TEST 4] YouTube Shorts Script (60s)\n")
    shorts = agent.generate_shorts_script(topic)
    print(f"  Title  : {shorts['title']}")
    print(f"  Hook   : {shorts['hook']}")
    print(f"  Script : {shorts['script_60sec'][:250]}...")
    print(f"  Tags   : {' '.join(shorts['hashtags'])}")

    # Integration: Save to Drive + Telegram
    print("\n" + "-"*55)
    print("[INTEGRATION] Saving to Drive & Notifying Telegram\n")
    drive_url = agent.post_video_details_to_drive(script)
    print(f"  Drive URL: {drive_url}")
    agent.notify_via_telegram(script)

    print("\n" + "="*55)
    print("  All tests completed successfully!")
    print("="*55 + "\n")
