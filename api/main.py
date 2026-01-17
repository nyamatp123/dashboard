from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
import random

app = FastAPI()

# Allow frontend to call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

keywords = ["plastic waste", "reusable packaging", "single-use bottles"]

def generate_trend_data(keyword):
    today = datetime.today()
    data = []
    for i in range(90):
        date = (today - timedelta(days=89-i)).strftime("%Y-%m-%d")
        trend_score = random.randint(30, 100)
        eco_score = random.randint(60, 95)  # mock eco score
        data.append({
            "keyword": keyword,
            "date": date,
            "trend_score": trend_score,
            "eco_score": eco_score
        })
    return data

@app.get("/trends")
def get_trends(keyword: str):
    if keyword not in keywords:
        return {"error": "Keyword not tracked"}
    return generate_trend_data(keyword)

@app.get("/trends/summary")
def get_summary():
    summary = {kw: sum([d['trend_score'] for d in generate_trend_data(kw)])/90 for kw in keywords}
    return summary
