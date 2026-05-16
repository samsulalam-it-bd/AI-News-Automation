# AI News Automation System 🚀

A powerful, 24/7 autonomous news production pipeline powered by Multi-LLM (Gemini, Claude, GPT-4) and Next.js.

## ✨ Features
- **Autonomous Trend Discovery**: Scans Google Trends, RSS, and NewsAPI.
- **Multi-LLM Fallback**: Gemini 1.5 -> Claude 3.5 -> GPT-4o-mini rotation.
- **Smart SEO Engine**: LSI keyword injection and metadata optimization.
- **Multi-Site Distribution**: Manage 100+ WordPress sites from a single dashboard.
- **AdSense Optimized**: Quality assurance agent to prevent policy violations.
- **24h Autopilot**: Scheduled cycles (Morning, Working, Evening, Night).

## 🛠 Tech Stack
- **Backend**: FastAPI (Python 3.10+)
- **Frontend**: Next.js 14, Tailwind CSS, Recharts
- **Database**: SQLite
- **Agents**: Python-based autonomous agents

## 🚀 Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd AI-News
```

### 2. Setup Backend
```bash
cd ai-news-system
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
```

### 3. Setup Frontend
```bash
cd ../dashboard
npm install
```

## 🚥 How to Run

1. **Start Backend**:
   ```bash
   cd ai-news-system
   python -m uvicorn api.main:app --port 8000 --reload
   ```

2. **Start Dashboard**:
   ```bash
   cd dashboard
   npm run dev
   ```

3. **Start Autopilot**:
   ```bash
   cd ai-news-system
   python agents/autopilot_agent.py
   ```

## 📁 Project Structure
- `ai-news-system/`: Core logic, agents, and API.
- `dashboard/`: Next.js administrative interface.
- `data/`: Local storage for site configurations.

## 📄 License
MIT License - See [LICENSE](LICENSE) for details.
