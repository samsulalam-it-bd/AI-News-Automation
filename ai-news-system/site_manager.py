import sqlite3
import requests
from database import DB_NAME

class SiteManager:
    def __init__(self):
        self.db_name = DB_NAME

    def _get_connection(self):
        return sqlite3.connect(self.db_name)

    def add_site(self, name: str, url: str, platform: str, credentials: str) -> int:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO sites (name, url, platform, api_key, active, adsense_status) VALUES (?, ?, ?, ?, ?, ?)",
            (name, url, platform, credentials, True, "pending")
        )
        site_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return site_id

    def remove_site(self, site_id: int) -> bool:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM sites WHERE id = ?", (site_id,))
        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()
        return rows_affected > 0

    def get_active_sites(self) -> list:
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sites WHERE active = 1")
        sites = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return sites

    def test_connection(self, site_id: int) -> dict:
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sites WHERE id = ?", (site_id,))
        site = cursor.fetchone()
        conn.close()
        
        if not site:
            return {"success": False, "error": "Site not found"}
        
        if site['platform'].lower() == 'wordpress':
            try:
                # Basic WordPress REST API check
                wp_api_url = f"{site['url'].rstrip('/')}/wp-json/"
                response = requests.get(wp_api_url, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "success": True, 
                        "platform": "wordpress", 
                        "version": data.get("namespaces", [])
                    }
                else:
                    return {"success": False, "error": f"HTTP {response.status_code}"}
            except Exception as e:
                return {"success": False, "error": str(e)}
        else:
            return {"success": False, "error": "Unsupported platform"}

    def update_site_config(self, site_id: int, config: dict) -> bool:
        if not config:
            return False
            
        conn = self._get_connection()
        cursor = conn.cursor()
        
        set_clause = ", ".join([f"{key} = ?" for key in config.keys()])
        values = list(config.values())
        values.append(site_id)
        
        try:
            cursor.execute(f"UPDATE sites SET {set_clause} WHERE id = ?", tuple(values))
            rows_affected = cursor.rowcount
            conn.commit()
            success = rows_affected > 0
        except sqlite3.Error:
            success = False
        finally:
            conn.close()
            
        return success
