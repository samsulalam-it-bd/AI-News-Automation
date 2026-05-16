# AI News Automation System

A robust, multi-site Python-based AI news generation and publishing automation system.

## Features
- **Primary AI**: Google Gemini Free (`gemini-1.5-flash`)
- **Multi-site Support**: Automated publishing to multiple WordPress sites.
- **Agent Architecture**: Modular agent system for trends, content, SEO, and more.
- **SQLite Database**: Lightweight, file-based database for tracking posts, trends, and performance.

## Setup
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment.
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in your API keys.
6. Initialize the database: `python database.py`
7. Run the orchestrator: `python orchestrator.py`
