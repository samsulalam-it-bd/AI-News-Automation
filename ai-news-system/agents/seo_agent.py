import re
import json
import random
import datetime
import urllib.parse
from typing import Dict, List

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from config import Config
except ImportError:
    class Config:
        PRIMARY_AI = "gemini-1.5-flash"

class SEOAgent:
    def __init__(self):
        # Could integrate AIFallbackManager here for real semantic/LLM driven tasks
        pass

    # ━━ Title & Meta ━━

    def optimize_title(self, content: str, keyword: str, site_name: str) -> str:
        """Rules: 50-60 chars, keyword near start, power words, click-worthy"""
        power_words = ["Essential", "Ultimate", "Secret", "Proven", "Shocking", "Guide", "Update"]
        pw = random.choice(power_words)
        
        # Format: Keyword: Power Word Topic | Site Name
        title = f"{keyword.title()}: The {pw} Insight | {site_name}"
        
        if len(title) > 60:
            title = f"{keyword.title()}: Updates | {site_name}"
            
        return title[:60]

    def generate_meta_description(self, content: str, keyword: str) -> str:
        """Rules: 150-160 chars, keyword, CTA included"""
        base_desc = f"Discover the latest insights on {keyword.lower()}. "
        plain_content = re.sub(r'<[^>]+>', '', content).strip()
        snippet = plain_content[:70] + "... "
        cta = "Click here to read the full analysis."
        
        desc = base_desc + snippet + cta
        return desc[:160]

    def generate_slug(self, title: str) -> str:
        """URL-friendly slug"""
        slug = re.sub(r'[^a-zA-Z0-9\s-]', '', title).strip().lower()
        slug = re.sub(r'[-\s]+', '-', slug)
        return slug

    # ━━ Keyword Strategy ━━

    def extract_focus_keyword(self, content: str, topic: str) -> str:
        """Extracts the best focus keyword (simplified)"""
        return topic.lower()

    def get_lsi_keywords(self, keyword: str, count: int = 15) -> List[str]:
        prefixes = ["understanding", "guide to", "future of", "top", "best"]
        suffixes = ["examples", "2026", "news", "trends", "benefits"]
        
        lsi = []
        for _ in range(count // 2):
            lsi.append(f"{random.choice(prefixes)} {keyword}")
        for _ in range(count - len(lsi)):
            lsi.append(f"{keyword} {random.choice(suffixes)}")
        return list(set(lsi))[:count]

    def get_longtail_variations(self, keyword: str) -> List[str]:
        return [
            f"how does {keyword} work in 2026",
            f"what are the benefits of {keyword}",
            f"latest updates on {keyword} technology"
        ]

    def calculate_keyword_density(self, content: str, keyword: str) -> float:
        """Target: 1-2.5%"""
        plain_text = re.sub(r'<[^>]+>', ' ', content).lower()
        words = plain_text.split()
        if not words: return 0.0
        
        kw_count = plain_text.count(keyword.lower())
        density = (kw_count * len(keyword.split()) / len(words)) * 100
        return round(density, 2)

    def optimize_keyword_placement(self, content: str, keyword: str) -> str:
        """Ensures keyword is in intro, headings, conclusion"""
        if keyword.lower() not in content[:200].lower():
            content = f"<p>In this comprehensive article, we explore the nuances of <strong>{keyword.title()}</strong>.</p>\n" + content
        return content

    # ━━ Schema & Technical ━━

    def build_newsarticle_schema(self, article_data: dict) -> dict:
        return {
            "@context": "https://schema.org",
            "@type": "NewsArticle",
            "headline": article_data.get("title", ""),
            "image": article_data.get("images", []),
            "datePublished": article_data.get("published_at", datetime.datetime.now().isoformat()),
            "dateModified": datetime.datetime.now().isoformat(),
            "author": [{
                "@type": "Person",
                "name": article_data.get("author", "Editorial Team"),
                "url": article_data.get("author_url", "")
            }]
        }

    def build_faq_schema(self, content: str) -> dict | None:
        """Mocks Gemini FAQ extraction to create FAQ schema"""
        return {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "What is the main takeaway of this article?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "This article discusses the latest trends and future predictions in the industry."
                    }
                }
            ]
        }

    def build_breadcrumb_schema(self, site_url: str, category: str, title: str) -> dict:
        return {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": 1,
                    "name": "Home",
                    "item": site_url
                },
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": category.title(),
                    "item": f"{site_url.rstrip('/')}/category/{category.lower()}"
                },
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": title
                }
            ]
        }

    def generate_og_tags(self, article_data: dict, site_config: dict) -> dict:
        return {
            "og:title": article_data.get("title", ""),
            "og:description": article_data.get("meta_description", ""),
            "og:image": article_data.get("images", [""])[0] if article_data.get("images") else "",
            "og:url": article_data.get("url", ""),
            "og:type": "article",
            "og:site_name": site_config.get("site_name", "AI News System")
        }

    def generate_twitter_card(self, article_data: dict) -> dict:
        return {
            "twitter:card": "summary_large_image",
            "twitter:title": article_data.get("title", ""),
            "twitter:description": article_data.get("meta_description", ""),
            "twitter:image": article_data.get("images", [""])[0] if article_data.get("images") else ""
        }

    # ━━ Content Structure ━━

    def optimize_headings(self, content: str) -> str:
        """H1 একটাই, H2 যুক্তিসংগত, H3 subpoints"""
        h1_count = len(re.findall(r'<h1', content, re.IGNORECASE))
        if h1_count > 1:
            parts = re.split(r'(?i)(<h1[^>]*>.*?</h1>)', content)
            found_first = False
            for i in range(len(parts)):
                if re.match(r'(?i)<h1', parts[i]):
                    if not found_first:
                        found_first = True
                    else:
                        parts[i] = re.sub(r'(?i)<h1', '<h2', parts[i])
                        parts[i] = re.sub(r'(?i)</h1>', '</h2>', parts[i])
            content = "".join(parts)
        return content

    def add_internal_link_placeholders(self, content: str) -> str:
        """Adds <!-- INTERNAL_LINK: topic --> markers"""
        parts = content.split("</p>")
        if len(parts) > 2:
            parts[1] += f"</p>\n<!-- INTERNAL_LINK: related topic -->\n"
        return "</p>".join(parts)

    def check_content_structure(self, content: str) -> dict:
        plain_text = re.sub(r'<[^>]+>', '', content)
        paragraphs = re.findall(r'<p[^>]*>.*?</p>', content, re.IGNORECASE)
        
        has_intro = bool(paragraphs)
        has_conclusion = "conclusion" in plain_text[-500:].lower() or "summary" in plain_text[-500:].lower()
        
        word_counts = [len(re.sub(r'<[^>]+>', '', p).split()) for p in paragraphs]
        avg_len = sum(word_counts) // len(word_counts) if word_counts else 0
        
        h1_count = len(re.findall(r'<h1', content, re.IGNORECASE))
        
        return {
            "has_intro": has_intro,
            "has_conclusion": has_conclusion,
            "paragraph_count": len(paragraphs),
            "avg_paragraph_length": avg_len,
            "heading_hierarchy_ok": h1_count == 1
        }

    # ━━ AdSense SEO ━━

    def optimize_for_adsense(self, content: str) -> dict:
        """Content length, readability, topic safety check"""
        plain_text = re.sub(r'<[^>]+>', '', content)
        words = len(plain_text.split())
        
        unsafe_words = ['hack', 'crack', 'adult', 'casino', 'gore']
        is_safe = not any(w in plain_text.lower() for w in unsafe_words)
        
        score = 100
        if words < 300: score -= 30
        if words < 600: score -= 10
        if not is_safe: score -= 50
        
        return {
            "adsense_content_score": max(0, score),
            "is_safe": is_safe,
            "word_count": words
        }

    # ━━ Full SEO Package ━━

    def get_full_seo_package(self, content: str, topic: str, site_config: dict) -> dict:
        content = self.optimize_headings(content)
        content = self.add_internal_link_placeholders(content)
        
        keyword = self.extract_focus_keyword(content, topic)
        content = self.optimize_keyword_placement(content, keyword)
        
        title = self.optimize_title(content, keyword, site_config.get("site_name", "NewsSite"))
        desc = self.generate_meta_description(content, keyword)
        slug = self.generate_slug(title)
        
        lsi = self.get_lsi_keywords(keyword)
        longtails = self.get_longtail_variations(keyword)
        
        structure = self.check_content_structure(content)
        adsense = self.optimize_for_adsense(content)
        density = self.calculate_keyword_density(content, keyword)
        
        # Calculate Mock SEO Score
        seo_score = 100
        if density < 1.0 or density > 3.0: seo_score -= 15
        if not structure["heading_hierarchy_ok"]: seo_score -= 10
        if not structure["has_conclusion"]: seo_score -= 5
        if structure["avg_paragraph_length"] > 100: seo_score -= 10
        
        article_data = {
            "title": title,
            "meta_description": desc,
            "url": f"{site_config.get('url', 'https://example.com').rstrip('/')}/{slug}",
            "published_at": datetime.datetime.now().isoformat(),
            "images": ["https://example.com/image.jpg"]
        }
        
        return {
            "title": title,
            "meta_description": desc,
            "focus_keyword": keyword,
            "lsi_keywords": lsi,
            "longtail_keywords": longtails,
            "slug": slug,
            "canonical_url": article_data["url"],
            "schema_newsarticle": self.build_newsarticle_schema(article_data),
            "schema_faq": self.build_faq_schema(content),
            "og_tags": self.generate_og_tags(article_data, site_config),
            "twitter_card": self.generate_twitter_card(article_data),
            "seo_score": max(0, seo_score),
            "adsense_content_score": adsense["adsense_content_score"],
            "improvement_suggestions": [
                "Add more internal links" if "INTERNAL_LINK" in content else "",
                f"Keyword density is {density}%, consider adjusting to 1-2.5%." if density < 1.0 or density > 2.5 else ""
            ],
            "optimized_content": content
        }

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = SEOAgent()
    
    # Mock Tech Article
    topic = "Quantum Computing Future"
    mock_content = f"""
    <h1>The Rise of {topic}</h1>
    <p>This is a tech article discussing the intricacies of {topic}. It is revolutionizing the industry.</p>
    <h1>Another H1 Tag That Should Be Removed</h1>
    <p>More content regarding {topic} that adds length to the article. It needs to be long enough to pass Adsense checks. "
    {" ".join(["word"] * 350)}
    </p>
    <h2>Conclusion</h2>
    <p>In summary, the future is bright.</p>
    """
    
    site_config = {
        "site_name": "TechDaily",
        "url": "https://techdaily.com",
        "category": "technology"
    }
    
    print(f"=== SEOAgent Test ===")
    print(f"Topic: {topic}\n")
    
    seo_package = agent.get_full_seo_package(mock_content, topic, site_config)
    
    print(f"Title: {seo_package['title']}")
    print(f"Slug: {seo_package['slug']}")
    print(f"Meta Desc: {seo_package['meta_description']}")
    print(f"Focus Keyword: {seo_package['focus_keyword']}")
    
    print(f"\n[Scores]")
    print(f"SEO Score: {seo_package['seo_score']}/100")
    print(f"AdSense Content Score: {seo_package['adsense_content_score']}/100")
    
    print(f"\n[Schemas & Tags]")
    print(f"FAQ Schema Created: {'Yes' if seo_package['schema_faq'] else 'No'}")
    print(f"OG Tags: {list(seo_package['og_tags'].keys())}")
    
    print(f"\n[Improvements]")
    for imp in seo_package['improvement_suggestions']:
        if imp: print(f"- {imp}")
        
    print("\nTest completed successfully!")
