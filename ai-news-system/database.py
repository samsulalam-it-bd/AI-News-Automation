import sqlite3
import os

DB_NAME = "ai_news.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # posts table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT,
        url TEXT,
        site_id INTEGER,
        seo_score INTEGER,
        adsense_score INTEGER,
        status TEXT,
        published_at DATETIME
    )
    ''')

    # trends table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS trends (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        keyword TEXT,
        category TEXT,
        country TEXT,
        score REAL,
        first_seen DATETIME,
        used BOOLEAN DEFAULT 0
    )
    ''')

    # sites table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sites (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        url TEXT,
        platform TEXT,
        api_key TEXT,
        active BOOLEAN DEFAULT 1,
        adsense_status TEXT
    )
    ''')

    # performance table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS performance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER,
        rank INTEGER,
        clicks INTEGER,
        impressions INTEGER,
        date DATE
    )
    ''')

    # ai_usage table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ai_usage (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ai_name TEXT,
        tokens INTEGER,
        requests INTEGER,
        date DATE
    )
    ''')

    # learning_data table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS learning_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pattern TEXT,
        value TEXT,
        confidence REAL,
        updated_at DATETIME
    )
    ''')

    # revenue table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS revenue (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        site_id INTEGER,
        earnings_usd REAL,
        impressions INTEGER,
        clicks INTEGER,
        rpm REAL,
        date DATE
    )
    ''')

    # social_shares table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS social_shares (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER,
        platform TEXT,
        share_url TEXT,
        status TEXT,
        shared_at DATETIME
    )
    ''')

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database tables created successfully! Testing DB initialization... Success.")
