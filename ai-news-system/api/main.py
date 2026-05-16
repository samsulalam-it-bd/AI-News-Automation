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

@app.get("/status")
def get_status():
    return {
        "running": not is_paused,
        "paused": is_paused,
        "queue_size": random.randint(0, 5),
        "today_posts": random.randint(10, 50),
        "active_sites": 3,
        "ai_quota_remaining": {
            "gemini": random.randint(1000, 5000),
            "claude": random.randint(100, 500)
        },
        "uptime": "48h 12m",
        "last_error": "None"
    }

@app.get("/sites")
def get_sites():
    return [
        {"id": "wp_1", "name": "Tech BD", "platform": "wordpress", "status": "active"},
        {"id": "custom_2", "name": "Global Sports", "platform": "custom", "status": "active"}
    ]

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
    # In production, this would save to database.py
    return {"success": True, "site_id": f"new_{random.randint(1000,9999)}"}

@app.get("/posts")
def get_posts():
    posts = []
    topics = ["AI Startups", "Quantum Tech", "Web3 Gaming", "Cybersecurity Trends", "AdSense Policy 2026"]
    for i in range(5):
        posts.append({
            "id": i,
            "title": topics[i],
            "site": "Tech BD" if i % 2 == 0 else "Global Sports",
            "seo_score": random.randint(75, 99),
            "adsense_score": random.randint(80, 100),
            "status": "Published" if i > 0 else "Processing",
            "time": (datetime.datetime.now() - datetime.timedelta(minutes=i*30)).strftime("%H:%M")
        })
    return posts

class TriggerRequest(BaseModel):
    topic: str

@app.post("/trigger")
def trigger_post(req: TriggerRequest):
    return {"success": True, "message": f"Triggered pipeline for {req.topic}"}

@app.get("/analytics")
def get_analytics():
    return {
        "total_posts": 450,
        "avg_seo_score": 88.5,
        "avg_adsense_score": 92.0,
        "ai_calls_today": 1250,
        "chart_data": [
            {"date": f"2026-05-{10+i:02d}", "traffic": random.randint(1000, 5000)} for i in range(7)
        ]
    }

@app.get("/adsense")
def get_adsense():
    return {
        "today_revenue": round(random.uniform(5.0, 25.0), 2),
        "this_month_revenue": round(random.uniform(200.0, 800.0), 2),
        "rpm": round(random.uniform(5.0, 15.0), 2),
        "chart_data": [
            {"date": f"2026-05-{10+i:02d}", "revenue": round(random.uniform(10.0, 50.0), 2)} for i in range(7)
        ]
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
