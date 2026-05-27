from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from news_fetcher import fetch_latest_news
from llm_client import assess_articles_batch
from backtest_service import get_backtest_data

app = FastAPI(title="Portfolio Monitor API")

# Allow requests from the Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AssessRequest(BaseModel):
    model_name: str

@app.get("/")
def read_root():
    return {"message": "Portfolio Monitor API is running"}

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/assess-news")
def assess_news(req: AssessRequest):
    # 1. Fetch articles from the past 30 days (up to 10 per feed)
    articles = fetch_latest_news()
    
    # 2. Process articles with the local LLM in batches of 5
    assessments = []
    chunk_size = 5
    for i in range(0, len(articles), chunk_size):
        batch = articles[i:i + chunk_size]
        batch_results = assess_articles_batch(req.model_name, batch)
        assessments.extend(batch_results)
        
    return {"assessments": assessments}

from backtest_service import get_backtest_data, get_live_weights, SYMBOLS, ASSET_REGISTRY

@app.get("/api/backtest-data")
def backtest_data(start: str = None, end: str = None, rm: str = 'SLPM'):
    data = get_backtest_data(start_date=start, end_date=end, rm=rm)
    return {"data": data}

@app.get("/api/live-rebalance")
def live_rebalance(rm: str = 'SLPM', strat: str = 'Base'):
    data = get_live_weights(rm=rm, strat=strat)
    return {"data": data}

@app.get("/api/assets-config")
def assets_config():
    return {"assets": ASSET_REGISTRY}

import json
import os

TRADES_FILE = "trades.json"

DEFAULT_TRADES = {
    "gld": [
        {"date": "2025-10-15", "type": "BUY", "qty": 0.0375, "price": 169.74}
    ],
    "spy": [
        {"date": "2025-12-01", "type": "BUY", "qty": 0.3, "price": 450}
    ]
}

# Dynamically populate defaults for all registry items
for key in ASSET_REGISTRY.keys():
    lower_key = key.lower()
    if lower_key not in DEFAULT_TRADES:
        DEFAULT_TRADES[lower_key] = []

def load_stored_trades():
    if not os.path.exists(TRADES_FILE):
        with open(TRADES_FILE, "w") as f:
            json.dump(DEFAULT_TRADES, f, indent=2)
        return DEFAULT_TRADES
    try:
        with open(TRADES_FILE, "r") as f:
            data = json.load(f)
            
            # Database key migrations for dynamic symbol alignment
            migrations = {
                "gold": "gld",
                "sp500": "spy"
            }
            updated = False
            for old_key, new_key in migrations.items():
                if old_key in data:
                    if new_key not in data:
                        data[new_key] = data[old_key]
                    elif len(data[new_key]) == 0 and len(data[old_key]) > 0:
                        data[new_key] = data[old_key]
                    del data[old_key]
                    updated = True

            # Self-heal missing registry assets
            for key in ASSET_REGISTRY.keys():
                lower_key = key.lower()
                if lower_key not in data:
                    data[lower_key] = []
                    updated = True
                    
            if updated:
                with open(TRADES_FILE, "w") as f:
                    json.dump(data, f, indent=2)
            return data
    except Exception:
        return DEFAULT_TRADES

@app.get("/api/trades")
def get_trades():
    return load_stored_trades()

@app.post("/api/trades")
def save_trades(trades: dict):
    with open(TRADES_FILE, "w") as f:
        json.dump(trades, f, indent=2)
    return {"status": "success"}

