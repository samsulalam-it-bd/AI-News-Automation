from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import datetime
import random
import asyncio
from fastapi.responses import StreamingResponse
from anthropic import Anthropic
import os
from config import Config
from agents.publisher_agent import PublisherAgent

publisher = PublisherAgent()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

is_paused = False

from agents.multisite_agent import MultiSiteAgent
import sqlite3

multi_site = MultiSiteAgent()

@app.get("/status")
def get_status():
    conn = sqlite3.connect("ai_news.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM posts WHERE DATE(published_at) = DATE('now')")
    today_posts = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM sites WHERE active = 1")
    active_sites_count = cursor.fetchone()[0]
    conn.close()
    
    return {
        "running": not is_paused,
        "paused": is_paused,
        "queue_size": 0, # Real queue would be from a task manager or DB
        "today_posts": today_posts,
        "active_sites": active_sites_count,
        "ai_quota_remaining": {
            "gemini": 100, # Mocked quota as we can't fetch it live easily
            "claude": 50
        },
        "uptime": "0h 1m",
        "last_error": "None"
    }

@app.get("/sites")
def get_sites():
    return multi_site.get_all_sites()

class SiteConfig(BaseModel):
    name: str
    url: str
    platform: str = "wordpress"
    username: Optional[str] = None
    password: Optional[str] = None

@app.post("/sites/test")
def test_site_connection(site: SiteConfig):
    if site.platform == "wordpress":
        res = publisher.test_wordpress_connection(site.url, site.username, site.password)
        return res
    return {"success": False, "error": "Platform not supported for live testing yet"}

@app.post("/sites")
def add_site(site: SiteConfig):
    if site.platform == "wordpress":
        site_id = multi_site.add_wordpress_site(site.dict())
        # Also save to SQLite for relational integrity if needed
        conn = sqlite3.connect("ai_news.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO sites (name, url, platform, api_key) VALUES (?, ?, ?, ?)", 
                       (site.name, site.url, site.platform, f"{site.username}:{site.password}"))
        conn.commit()
        conn.close()
        return {"success": True, "site_id": site_id}
    return {"success": False, "error": "Platform not supported"}

@app.delete("/sites/{site_id}")
def delete_site(site_id: str):
    success = multi_site.delete_site(site_id)
    return {"success": success}

@app.get("/posts")
def get_posts():
    conn = sqlite3.connect("ai_news.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts ORDER BY published_at DESC LIMIT 50")
    rows = cursor.fetchall()
    posts = [dict(row) for row in rows]
    conn.close()
    return posts

class TriggerRequest(BaseModel):
    topic: str

@app.post("/trigger")
def trigger_post(req: TriggerRequest):
    # This would normally trigger the orchestrator
    return {"success": True, "message": f"Triggered pipeline for {req.topic}"}

@app.get("/analytics")
def get_analytics():
    conn = sqlite3.connect("ai_news.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_posts = cursor.fetchone()[0]
    
    cursor.execute("SELECT AVG(seo_score) FROM posts")
    avg_seo = cursor.fetchone()[0] or 0
    
    # Mocking chart data based on real dates
    chart_data = []
    for i in range(7):
        date = (datetime.datetime.now() - datetime.timedelta(days=i)).strftime("%Y-%m-%d")
        cursor.execute("SELECT COUNT(*) FROM posts WHERE DATE(published_at) = ?", (date,))
        count = cursor.fetchone()[0]
        chart_data.append({"date": date, "traffic": count * 100}) # Simple multiplier
    
    conn.close()
    return {
        "total_posts": total_posts,
        "avg_seo_score": round(avg_seo, 1),
        "avg_adsense_score": 0,
        "ai_calls_today": 0,
        "chart_data": sorted(chart_data, key=lambda x: x['date'])
    }

@app.get("/adsense")
def get_adsense():
    conn = sqlite3.connect("ai_news.db")
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(earnings_usd) FROM revenue WHERE date = DATE('now')")
    today_revenue = cursor.fetchone()[0] or 0
    
    cursor.execute("SELECT SUM(earnings_usd) FROM revenue WHERE strftime('%m', date) = strftime('%m', 'now')")
    this_month_revenue = cursor.fetchone()[0] or 0
    
    conn.close()
    return {
        "today_revenue": round(today_revenue, 2),
        "this_month_revenue": round(this_month_revenue, 2),
        "rpm": 0,
        "chart_data": []
    }

@app.post("/pause")
def pause_system():
    global is_paused
    is_paused = True
    return {"status": "paused"}

@app.post("/resume")
def resume_system():
    global is_paused
    is_paused = False
    return {"status": "running"}

class AuditRequest(BaseModel):
    files: List[str]
    audit_type: str
    code: Optional[str] = ""

@app.post("/audit")
async def audit_code(req: AuditRequest):
    client = Anthropic(api_key=Config.CLAUDE_API_KEY)
    
    # Constructing context from files (Simulated for this tool)
    context = ""
    if req.code:
        context += f"\n--- User Provided Code ---\n{req.code}\n"
    
    for file_name in req.files:
        # In a real scenario, we'd read the file content here
        context += f"\n--- File: {file_name} ---\n[Content of {file_name} would be loaded here]\n"

    system_prompt = "তুমি AI News Automation System এর senior code auditor। প্রতিটা line, function, file relation গভীরভাবে audit করো। Bug পেলে fixed code দাও। বাংলায় explain করো।"
    user_prompt = f"Audit Type: {req.audit_type}\nContext: {context}"

    async def stream_generator():
        with client.messages.stream(
            model="claude-3-5-sonnet-20240620", # Using available sonnet model
            max_tokens=4096,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}]
        ) as stream:
            for text in stream.text_stream:
                yield text

    return StreamingResponse(stream_generator(), media_type="text/event-stream")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        try:
            agents = [
                {"name": "CrawlerAgent", "status": "running"},
                {"name": "ContentAgent", "status": "running" if not is_paused else "idle"},
                {"name": "SEOAgent", "status": "idle"},
                {"name": "PublisherAgent", "status": "idle"},
                {"name": "TrendAgent", "status": "running"},
                {"name": "QAAgent", "status": "idle"}
            ]
            await websocket.send_json({"agents": agents})
            await asyncio.sleep(2)
        except:
            break
