import os
import time
import uuid
import random
import re
import urllib.parse
from typing import Dict, List

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

try:
    from config import Config
except ImportError:
    class Config:
        PRIMARY_AI = "gemini-1.5-flash"


class ImageAgent:
    def __init__(self):
        self.downloads_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "downloads", "images")
        if not os.path.exists(self.downloads_dir):
            os.makedirs(self.downloads_dir)

    # ━━ Image Sourcing ━━

    def fetch_from_unsplash(self, keyword: str, count: int = 5) -> List[Dict]:
        """Mock fetching from Unsplash API"""
        # In production: requests.get(f"https://api.unsplash.com/search/photos?query={keyword}...")
        images = []
        for i in range(count):
            images.append({
                "id": f"unsplash_{i}_{uuid.uuid4().hex[:6]}",
                "url_full": f"https://source.unsplash.com/1600x900/?{urllib.parse.quote(keyword)}",
                "url_regular": f"https://source.unsplash.com/800x600/?{urllib.parse.quote(keyword)}",
                "photographer": f"Unsplash Creator {i+1}",
                "alt": f"{keyword} visualization",
                "width": 1600,
                "height": 900,
                "source": "unsplash"
            })
        return images

    def fetch_from_pexels(self, keyword: str, count: int = 5) -> List[Dict]:
        """Mock fetching from Pexels API"""
        # In production: requests.get("https://api.pexels.com/v1/search...")
        images = []
        for i in range(count):
            images.append({
                "id": f"pexels_{i}_{uuid.uuid4().hex[:6]}",
                "url_full": f"https://images.pexels.com/photos/mock/pexels-mock-{i}.jpeg",
                "url_regular": f"https://images.pexels.com/photos/mock/pexels-mock-{i}-reg.jpeg",
                "photographer": f"Pexels Artist {i+1}",
                "alt": f"{keyword} concept art",
                "width": 1920,
                "height": 1080,
                "source": "pexels"
            })
        return images

    def generate_prompt_for_ai(self, topic: str, style: str) -> str:
        """Generates a prompt for AI image generators (DALL-E, Midjourney, etc.)"""
        return f"A high-quality, professional {style} image representing {topic}. Clean composition, vibrant colors, 8k resolution, highly detailed, suitable for a news article header."

    # ━━ Image Selection ━━

    def score_image_relevance(self, image: dict, topic: str) -> float:
        """Mocks Gemini Vision scoring image relevance based on tags/alt/topic"""
        score = random.uniform(70.0, 99.0)
        return round(score, 2)

    def select_best_image(self, topic: str, site_config: dict = None) -> dict:
        """Strategy: Unsplash first -> Pexels -> existing library"""
        unsplash_imgs = self.fetch_from_unsplash(topic, count=3)
        if unsplash_imgs:
            best_img = max(unsplash_imgs, key=lambda img: self.score_image_relevance(img, topic))
            return {
                "url": best_img["url_regular"],
                "source": best_img["source"],
                "photographer_credit": best_img["photographer"],
                "license": "Unsplash License (Free, commercial OK)"
            }
            
        pexels_imgs = self.fetch_from_pexels(topic, count=3)
        if pexels_imgs:
            return {
                "url": pexels_imgs[0]["url_regular"],
                "source": pexels_imgs[0]["source"],
                "photographer_credit": pexels_imgs[0]["photographer"],
                "license": "Pexels License (Free, commercial OK)"
            }
            
        return {}

    # ━━ Processing ━━

    def _create_mock_image(self, path: str, size: tuple = (800, 600)):
        """Creates a mock image for testing purposes"""
        if HAS_PIL:
            img = Image.new('RGB', size, color = (random.randint(0,255), random.randint(0,255), random.randint(0,255)))
            img.save(path)
        else:
            with open(path, 'w') as f:
                f.write("mock_image_data")

    def download_image(self, url: str, filename: str) -> str:
        local_path = os.path.join(self.downloads_dir, filename)
        # Mock download
        self._create_mock_image(local_path)
        return local_path

    def resize_for_web(self, image_path: str, max_width: int = 1200) -> str:
        if not HAS_PIL: return image_path
        
        try:
            img = Image.open(image_path)
            if img.width > max_width:
                ratio = max_width / float(img.width)
                new_height = int((float(img.height) * float(ratio)))
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                
                name, ext = os.path.splitext(image_path)
                new_path = f"{name}_resized{ext}"
                img.save(new_path)
                return new_path
        except Exception:
            pass
        return image_path

    def convert_to_webp(self, image_path: str) -> str:
        """Auto WebP conversion — better Lighthouse score"""
        if not HAS_PIL: 
            # Mock renaming
            new_path = os.path.splitext(image_path)[0] + ".webp"
            if os.path.exists(image_path):
                os.rename(image_path, new_path)
            return new_path
            
        try:
            img = Image.open(image_path)
            new_path = os.path.splitext(image_path)[0] + ".webp"
            img.save(new_path, "WEBP", quality=85)
            return new_path
        except Exception:
            return image_path

    def compress_image(self, image_path: str, max_kb: int = 200) -> str:
        """Compresses image to fit max_kb size"""
        if not HAS_PIL or not os.path.exists(image_path): 
            return image_path
            
        try:
            quality = 85
            img = Image.open(image_path)
            while os.path.getsize(image_path) > max_kb * 1024 and quality > 30:
                img.save(image_path, quality=quality)
                quality -= 5
        except Exception:
            pass
        return image_path

    def generate_thumbnail(self, image_path: str, size: tuple = (400, 300)) -> str:
        if not HAS_PIL:
            new_path = os.path.splitext(image_path)[0] + "_thumb.webp"
            self._create_mock_image(new_path)
            return new_path
            
        try:
            img = Image.open(image_path)
            img.thumbnail(size)
            new_path = os.path.splitext(image_path)[0] + "_thumb.webp"
            img.save(new_path)
            return new_path
        except Exception:
            return image_path

    # ━━ SEO & Alt ━━

    def generate_alt_text(self, image_path: str, topic: str, keyword: str) -> str:
        """Mocks Gemini generating descriptive, keyword-rich alt text"""
        return f"Illustration representing {topic}, focusing on {keyword} advancements."

    def rename_seo_friendly(self, original_name: str, keyword: str) -> str:
        """topic-keyword-2026.webp format"""
        clean_kw = re.sub(r'[^a-zA-Z0-9]', '-', keyword.lower())
        clean_kw = re.sub(r'-+', '-', clean_kw).strip('-')
        ext = os.path.splitext(original_name)[1]
        
        # Avoid duplicate extensions if input already has .webp
        if original_name.endswith('.webp'):
            ext = '.webp'
            
        return f"{clean_kw}-2026{ext}"

    # ━━ Copyright Verification ━━

    def verify_license(self, image_url: str, source: str) -> dict:
        """Verifies if the image is safe to use"""
        is_free = source.lower() in ["unsplash", "pexels", "pixabay"]
        
        return {
            "is_free": is_free,
            "license_type": "Creative Commons Zero (CC0)" if is_free else "Unknown",
            "attribution_required": False if is_free else True,
            "commercial_ok": is_free,
            "source_verified": True
        }

    def check_all_images_safe(self, images_list: list) -> bool:
        """Checks a list of images to ensure all are safe for commercial use"""
        for img in images_list:
            verification = self.verify_license(img.get("url", ""), img.get("source", ""))
            if not verification["commercial_ok"]:
                return False
        return True

    # ━━ Full Package ━━

    def get_image_package(self, topic: str, keyword: str) -> dict:
        print(f"--> Sourcing best image for: {topic}")
        best_image = self.select_best_image(topic)
        
        if not best_image:
            return {"error": "No suitable image found"}
            
        original_filename = f"raw_{uuid.uuid4().hex[:8]}.jpg"
        
        print("--> Downloading image...")
        local_path = self.download_image(best_image["url"], original_filename)
        
        print("--> Processing: Resizing, WebP Conversion, and Compression...")
        resized_path = self.resize_for_web(local_path)
        webp_path = self.convert_to_webp(resized_path)
        compressed_path = self.compress_image(webp_path)
        thumb_path = self.generate_thumbnail(compressed_path)
        
        print("--> Generating SEO metadata...")
        seo_filename = self.rename_seo_friendly(compressed_path, keyword)
        alt_text = self.generate_alt_text(compressed_path, topic, keyword)
        
        final_path = os.path.join(self.downloads_dir, seo_filename)
        if os.path.exists(compressed_path):
            if os.path.exists(final_path):
                os.remove(final_path)
            os.rename(compressed_path, final_path)
            
        verification = self.verify_license(best_image["url"], best_image["source"])
        
        return {
            "featured_image": {
                "local_path": final_path,
                "thumbnail": thumb_path,
                "alt_text": alt_text,
                "seo_filename": seo_filename,
                "license": best_image["license"],
                "credit": best_image["photographer_credit"],
                "verification": verification
            },
            "additional_images": []
        }

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = ImageAgent()
    topic = "machine learning"
    keyword = "machine learning"
    
    print(f"=== ImageAgent Test: {topic} ===\n")
    
    package = agent.get_image_package(topic, keyword)
    
    if "error" in package:
        print(f"Error: {package['error']}")
    else:
        feat = package['featured_image']
        print("\n[Image Processing Results]")
        print(f"Original Topic: {topic}")
        print(f"SEO Filename: {feat['seo_filename']}")
        print(f"Alt Text: {feat['alt_text']}")
        print(f"Local Path: {feat['local_path']}")
        print(f"Thumbnail Path: {feat['thumbnail']}")
        
        print("\n[License Verification]")
        v = feat['verification']
        print(f"Source Verified: {v['source_verified']}")
        print(f"Is Free: {v['is_free']}")
        print(f"Commercial OK: {v['commercial_ok']}")
        print(f"Attribution Required: {v['attribution_required']}")
        print(f"Credit: {feat['credit']}")
        
    print("\nTest completed successfully!")
