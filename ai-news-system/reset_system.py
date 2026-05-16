import sqlite3
import os
import json

DB_NAME = "ai_news.db"
MULTISITES_JSON = "data/multisites.json"

def reset_system():
    # 1. Reset SQLite Database
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"Removed {DB_NAME}")
    
    # 2. Re-initialize DB
    from database import init_db
    init_db()
    print("Database re-initialized (Empty).")

    # 3. Reset Multisites JSON
    os.makedirs("data", exist_ok=True)
    with open(MULTISITES_JSON, "w") as f:
        json.dump([], f)
    print(f"Reset {MULTISITES_JSON} to empty list.")

    # 4. Clear other data files if any
    perf_metrics = "data/performance_metrics.json"
    if os.path.exists(perf_metrics):
        with open(perf_metrics, "w") as f:
            json.dump({}, f)
        print(f"Reset {perf_metrics}")

if __name__ == "__main__":
    reset_system()
    print("\nSYSTEM IS NOW FRESH AND EMPTY.")
