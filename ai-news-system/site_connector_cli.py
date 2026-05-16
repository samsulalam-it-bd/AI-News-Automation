import sys
import os
import base64
import requests
import json
from typing import Dict

# Add root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from site_manager import SiteManager

def test_wp_connection(url: str, username: str, app_password: str) -> Dict:
    """Verifies WordPress REST API connection with Application Password."""
    print(f"\n[Testing] Connecting to {url}...")
    
    if Config.MOCK_MODE:
        print("[MOCK_MODE] Simulating successful WordPress connection.")
        return {"success": True, "message": "Mock connection successful."}
    
    url = url.rstrip('/')
    auth_string = f"{username}:{app_password}"
    auth_header = base64.b64encode(auth_string.encode('utf-8')).decode('utf-8')
    headers = {"Authorization": f"Basic {auth_header}"}
    
    try:
        # 1. Check if REST API is enabled
        res = requests.get(f"{url}/wp-json/wp/v2/users/me", headers=headers, timeout=10)
        if res.status_code == 200:
            user_data = res.json()
            return {
                "success": True, 
                "message": f"Connected as {user_data.get('name')} (ID: {user_data.get('id')})",
                "site_name": url.split('//')[-1]
            }
        else:
            return {
                "success": False, 
                "message": f"Auth failed (HTTP {res.status_code}). Check Username and Application Password."
            }
    except Exception as e:
        return {"success": False, "message": str(e)}

def main():
    print("="*60)
    print("   WORDPRESS EASY SITE CONNECTOR")
    print("="*60)
    
    url = input("Enter Site URL (e.g., https://mysite.com): ").strip()
    username = input("Enter WP Username: ").strip()
    app_password = input("Enter Application Password (24 chars): ").strip()
    
    result = test_wp_connection(url, username, app_password)
    
    if result["success"]:
        print(f"\n✅ {result['message']}")
        confirm = input("Save this site to database? (y/n): ").lower()
        if confirm == 'y':
            sm = SiteManager()
            site_id = sm.add_site(
                name=result.get("site_name", url),
                url=url,
                platform="wordpress",
                credentials=f"{username}:{app_password}"
            )
            print(f"🚀 Site added successfully! ID: {site_id}")
    else:
        print(f"\n❌ Connection Failed: {result['message']}")
        print("\nTroubleshooting:")
        print("1. Ensure 'Application Passwords' are enabled in WP Admin -> Users -> Profile.")
        print("2. Ensure URL is correct and includes https://.")
        print("3. Check if your hosting blocks REST API requests.")

if __name__ == "__main__":
    main()
