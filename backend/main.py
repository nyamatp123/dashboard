from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
import random

# Create FastAPI app
app = FastAPI(title="Sustainability Trend API", version="1.0.0")

# Allow frontend (Streamlit) to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Keywords and brands for demo
keywords = ["plastic waste", "reusable packaging", "single-use bottles"]
brands = ["Brand A", "Brand B", "Brand C"]

# Seed for consistent demo data per keyword-brand pair
def get_seed(keyword, brand):
    return hash(keyword + brand) % 1000

# Function to generate 90-day trend + mock eco-score
def generate_trend_data(keyword, brand):
    today = datetime.today()
    data = []
    
    # Use seed for consistent data per keyword-brand combo
    random.seed(get_seed(keyword, brand))
    
    # Generate base trend with some patterns
    base_trend = random.randint(40, 60)
    base_eco = random.randint(70, 80)
    
    for i in range(90):
        date = (today - timedelta(days=89-i)).strftime("%Y-%m-%d")
        
        # Add some variance and trend
        trend_variance = random.randint(-10, 15)
        eco_variance = random.randint(-5, 10)
        
        # Create upward or downward trend based on brand
        if brand == "Brand A":
            trend_modifier = i * 0.2  # Upward trend
        elif brand == "Brand B":
            trend_modifier = -i * 0.1  # Downward trend
        else:
            trend_modifier = 0  # Stable
        
        trend_score = max(30, min(100, base_trend + trend_variance + int(trend_modifier)))
        eco_score = max(60, min(95, base_eco + eco_variance + int(trend_modifier * 0.1)))
        
        data.append({
            "keyword": keyword,
            "brand": brand,
            "date": date,
            "trend_score": trend_score,
            "eco_score": eco_score
        })
    
    # Reset random seed
    random.seed()
    return data

# Endpoint: /trends
@app.get("/trends")
def get_trends(keyword: str = None, brand: str = None):
    result = []
    if keyword and brand:
        if keyword in keywords and brand in brands:
            result = generate_trend_data(keyword, brand)
    elif keyword:  # all brands for a keyword
        for b in brands:
            result += generate_trend_data(keyword, b)
    else:  # all keywords and brands
        for k in keywords:
            for b in brands:
                result += generate_trend_data(k, b)
    return result

# Endpoint: /trends/summary
@app.get("/trends/summary")
def get_summary():
    """Get summary statistics for all keywords and brands"""
    summary = {}
    
    for k in keywords:
        summary[k] = {}
        for b in brands:
            data = generate_trend_data(k, b)
            trend_scores = [d['trend_score'] for d in data]
            eco_scores = [d['eco_score'] for d in data]
            
            # Calculate metrics
            avg_trend = sum(trend_scores) / len(trend_scores)
            avg_eco = sum(eco_scores) / len(eco_scores)
            current_trend = trend_scores[-1]
            current_eco = eco_scores[-1]
            
            # Determine direction
            if trend_scores[-1] > trend_scores[0] + 5:
                direction = "up"
            elif trend_scores[-1] < trend_scores[0] - 5:
                direction = "down"
            else:
                direction = "stable"
            
            summary[k][b] = {
                "average_trend": round(avg_trend, 2),
                "average_eco": round(avg_eco, 2),
                "current_trend": current_trend,
                "current_eco": current_eco,
                "trend_direction": direction
            }
    
    return summary

# Endpoint: /keywords (list available keywords)
@app.get("/keywords")
def get_keywords():
    """Get list of all available keywords"""
    return {"keywords": keywords}

# Endpoint: /brands (list available brands)
@app.get("/brands")
def get_brands():
    """Get list of all available brands"""
    return {"brands": brands}

# Health check endpoint
@app.get("/")
def root():
    """API health check"""
    return {
        "status": "healthy",
        "api": "Sustainability Trend Tracker",
        "version": "1.0.0"
    }

# Run with python backend/main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
