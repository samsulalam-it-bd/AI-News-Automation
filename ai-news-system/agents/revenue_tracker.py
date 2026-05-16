import os
import random
import datetime
import sqlite3

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import DB_NAME

try:
    from agents.telegram_agent import TelegramAgent
    HAS_TELEGRAM = True
except ImportError:
    HAS_TELEGRAM = False

class RevenueTracker:
    def __init__(self):
        self.db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), DB_NAME)
        
    def _execute(self, query, params=(), fetch=False):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(query, params)
        if fetch:
            res = cursor.fetchall()
            conn.close()
            return [dict(row) for row in res]
        conn.commit()
        conn.close()

    # ━━ AdSense Data ━━
    
    def sync_adsense_data(self, publisher_id: str, date_range: str) -> dict:
        """Mocks fetching earnings from AdSense API"""
        impressions = random.randint(1000, 50000)
        clicks = int(impressions * random.uniform(0.01, 0.05))
        rpm = round(random.uniform(1.0, 15.0), 2)
        earnings = round((impressions / 1000) * rpm, 2)
        
        return {
            "earnings_usd": earnings,
            "impressions": impressions,
            "clicks": clicks,
            "ctr": round((clicks / impressions) * 100, 2),
            "rpm": rpm,
            "date": datetime.date.today().isoformat()
        }

    def store_daily_earnings(self, site_id: int, earnings_data: dict) -> None:
        self._execute('''
            INSERT INTO revenue (site_id, earnings_usd, impressions, clicks, rpm, date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (site_id, earnings_data["earnings_usd"], earnings_data["impressions"],
              earnings_data["clicks"], earnings_data["rpm"], earnings_data["date"]))

    def get_earnings_history(self, site_id: int, days: int = 30) -> list:
        cutoff = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
        return self._execute('''
            SELECT * FROM revenue 
            WHERE site_id = ? AND date >= ? 
            ORDER BY date DESC
        ''', (site_id, cutoff), fetch=True)

    def get_total_earnings(self, site_id: int) -> dict:
        history = self.get_earnings_history(site_id, days=30)
        today = datetime.date.today().isoformat()
        week_ago = (datetime.date.today() - datetime.timedelta(days=7)).isoformat()
        
        return {
            "today": sum(r["earnings_usd"] for r in history if r["date"] == today),
            "this_week": sum(r["earnings_usd"] for r in history if r["date"] >= week_ago),
            "this_month": sum(r["earnings_usd"] for r in history),
            "all_time": sum(r["earnings_usd"] for r in self._execute("SELECT earnings_usd FROM revenue WHERE site_id=?", (site_id,), fetch=True))
        }

    # ━━ Traffic Analytics ━━
    
    def sync_search_console_data(self, site_id: int) -> dict:
        return {
            "clicks": random.randint(500, 2000),
            "impressions": random.randint(5000, 50000),
            "position": round(random.uniform(5.0, 25.0), 1)
        }

    def get_top_performing_posts(self, site_id: int, count: int = 10) -> list:
        return [
            {"post_id": i, "title": f"Viral News {i}", "traffic": random.randint(100, 1000)}
            for i in range(1, count + 1)
        ]

    def get_traffic_trends(self, site_id: int, days: int = 30) -> dict:
        return {
            "trend": random.choice(["up", "down", "stable"]),
            "growth_pct": round(random.uniform(-10.0, 30.0), 1)
        }

    # ━━ Revenue Estimation ━━
    
    def estimate_monthly_revenue(self, site_id: int) -> dict:
        traffic = random.randint(5000, 100000)
        rpm = round(random.uniform(5.0, 20.0), 2)
        est = (traffic / 1000) * rpm
        
        return {
            "current_traffic": traffic,
            "estimated_rpm": rpm,
            "monthly_estimate_usd": round(est, 2),
            "to_reach_100_usd": int((100 / rpm) * 1000) if rpm > 0 else 0,
            "to_reach_1000_usd": int((1000 / rpm) * 1000) if rpm > 0 else 0,
            "growth_needed_pct": round(((100 - est) / max(est, 1)) * 100, 2) if est < 100 else 0.0
        }

    def estimate_revenue_per_post(self, post_id: int) -> dict:
        traffic = random.randint(50, 5000)
        rpm = 8.5
        return {
            "traffic_30days": traffic,
            "estimated_earnings_usd": round((traffic / 1000) * rpm, 2),
            "rpm": rpm
        }

    # ━━ Reports ━━
    
    def generate_revenue_report(self, period: str = "monthly") -> dict:
        sites = [1, 2, 3] # Mock site IDs
        by_site = {}
        total = 0
        for s in sites:
            earn = self.get_total_earnings(s)["this_month"]
            by_site[f"Site_{s}"] = earn
            total += earn
            
        return {
            "period": period,
            "total_earnings": round(total, 2),
            "by_site": by_site,
            "top_posts": self.get_top_performing_posts(1, 3),
            "growth_pct": 12.5,
            "projections": {"next_month": round(total * 1.15, 2)}
        }

    def send_revenue_report_telegram(self) -> None:
        report = self.generate_revenue_report()
        text = f"💰 <b>Revenue Report ({report['period'].title()})</b>\n\n"
        text += f"💵 <b>Total Earnings:</b> ${report['total_earnings']}\n"
        text += f"📈 <b>Growth:</b> +{report['growth_pct']}%\n\n"
        text += "🌐 <b>By Site:</b>\n"
        for site, earn in report['by_site'].items():
            text += f" - {site}: ${earn}\n"
        text += f"\n🔮 <b>Projection (Next Month):</b> ${report['projections']['next_month']}"
        
        if HAS_TELEGRAM:
            try:
                TelegramAgent().send_personal(text)
            except:
                print("\n[Telegram Mock]\n" + text)
        else:
            print("\n[Telegram Mock]\n" + text)

    # ━━ Multi-Site Revenue ━━
    
    def get_all_sites_revenue(self) -> dict:
        return {
            "Site_1": {"name": "Tech BD", "earnings": 150.25, "traffic": 12000, "rpm": 12.5},
            "Site_2": {"name": "Global Sports", "earnings": 85.50, "traffic": 8500, "rpm": 10.0}
        }

    def get_best_performing_site(self) -> dict:
        revs = self.get_all_sites_revenue()
        best = max(revs.items(), key=lambda x: x[1]["earnings"])
        return {"id": best[0], **best[1]}

    def get_revenue_ranking(self) -> list:
        revs = self.get_all_sites_revenue()
        ranked = sorted([{"id": k, **v} for k, v in revs.items()], key=lambda x: x["earnings"], reverse=True)
        return ranked

    # ━━ Recommendations ━━
    
    def get_revenue_optimization_tips(self, site_id: int) -> list:
        return [
            "Increase word count on Top 5 posts to boost dwell time and ad refresh.",
            "Add high-CPC keywords related to 'Software' and 'Finance'.",
            "Place a sticky sidebar ad unit for better viewability."
        ]


if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    tracker = RevenueTracker()
    
    print("=== RevenueTracker Test ===")
    
    # 1. Mock earnings data insert
    print("\n[1] Inserting Mock Earnings Data...")
    for i in range(5):
        data = tracker.sync_adsense_data(f"pub-mock-{i}", "today")
        tracker.store_daily_earnings(1, data)
    print("Data inserted.")
    
    # 2. Revenue report generate
    print("\n[2] Generating Revenue Report...")
    report = tracker.generate_revenue_report()
    print(f"Total: ${report['total_earnings']} (Growth: {report['growth_pct']}%)")
    for site, earn in report['by_site'].items():
        print(f" - {site}: ${earn}")
        
    # 3. Telegram-এ report পাঠাও
    print("\n[3] Sending Telegram Report...")
    tracker.send_revenue_report_telegram()
    
    # 4. Revenue optimization tips
    print("\n[4] Revenue Optimization Tips:")
    tips = tracker.get_revenue_optimization_tips(1)
    for tip in tips:
        print(f" -> {tip}")
        
    print("\nTest completed successfully!")
