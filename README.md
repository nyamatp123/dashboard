# 🌱 Sustainability Trend Tracking System

A modular sustainability trend tracking system with a FastAPI backend and interactive Streamlit frontend dashboard.

## 📋 Features

### Backend (FastAPI)
- ✅ Mock trend data generation for 90 days
- ✅ Eco-scores for multiple keywords and brands
- ✅ REST API endpoints:
  - `GET /trends` - Get trend data for specific keyword/brand
  - `GET /trends/summary` - Get summary statistics for all data
  - `GET /keywords` - List available keywords
  - `GET /brands` - List available brands
  - `GET /` - Health check
- ✅ CORS support for frontend integration
- ✅ Consistent mock data with seed-based generation

### Frontend (Streamlit)
- ✅ Interactive keyword and brand selection
- ✅ Three view modes:
  1. **Single Brand View** - Detailed analysis of one brand
  2. **Multi-Brand Comparison** - Compare all brands for a keyword
  3. **All Trends Overview** - Global view with top performers
  
- ✅ Visualizations:
  - Line charts with Plotly (interactive)
  - Trend scores with rolling averages
  - Eco-scores with area charts
  - Multi-brand comparison charts
  - Heatmap of trend directions
  
- ✅ Metrics:
  - Current trend score
  - Current eco-score
  - Average scores (90-day)
  - Trend direction (📈 Up / 📉 Down / ➡️ Stable)
  - Color-coded indicators
  
- ✅ Highlights:
  - Top 5 trend scores
  - Top 5 eco-scores
  - Trend direction heatmap

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the Backend

```bash
python backend/main.py
```

The API will run on: http://127.0.0.1:8000

You can check the API docs at: http://127.0.0.1:8000/docs

### 3. Start the Frontend (in a new terminal)

```bash
streamlit run frontend/app.py
```

The dashboard will open in your browser at: http://localhost:8501

## 📊 Current Keywords & Brands

**Keywords:**
- plastic waste
- reusable packaging
- single-use bottles

**Brands:**
- Brand A (shows upward trend)
- Brand B (shows downward trend)
- Brand C (shows stable trend)

## 🏗️ Architecture

```
trend_dashboard/
├── backend/
│   └── main.py          # FastAPI backend with trend data generation
├── frontend/
│   └── app.py           # Streamlit dashboard
├── api/
│   ├── __init__.py
│   └── main.py          # Alternative API location
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔌 API Endpoints

### Get Trends
```bash
curl "http://127.0.0.1:8000/trends?keyword=plastic%20waste&brand=Brand%20A"
```

### Get Summary
```bash
curl "http://127.0.0.1:8000/trends/summary"
```

### Get Keywords
```bash
curl "http://127.0.0.1:8000/keywords"
```

### Get Brands
```bash
curl "http://127.0.0.1:8000/brands"
```

## 🎨 Dashboard Views

### Single Brand View
- Detailed metrics for one keyword-brand combination
- Separate trend and eco-score charts
- Rolling averages (7-day)
- Combined view option
- Raw data table

### Multi-Brand Comparison
- Side-by-side comparison of all brands
- Interactive trend score chart
- Interactive eco-score chart
- Summary table with metrics

### All Trends Overview
- Top 5 performers (trend & eco scores)
- Trend direction heatmap
- Comprehensive summary table
- Global insights

## 🔮 Future Extensions

This system is designed for easy extension:

- 🔄 **Real Google Trends Integration**: Replace mock data with actual Google Trends API
- 🌍 **Geographic Data**: Add location-based trend analysis
- 🔗 **Related Queries**: Show related search terms
- 📊 **Advanced Analytics**: Add forecasting and anomaly detection
- 🏢 **Custom Brands**: User-defined brand monitoring
- 📈 **Export Features**: Download charts and data
- 🔔 **Alerts**: Notifications for significant trend changes
- 💾 **Database Integration**: Store historical data
- 🔐 **Authentication**: User accounts and saved dashboards

## 📦 Dependencies

- **fastapi** - Modern web framework for the API
- **uvicorn** - ASGI server
- **streamlit** - Interactive dashboard framework
- **pandas** - Data manipulation
- **plotly** - Interactive visualizations
- **requests** - HTTP client

## 🐛 Troubleshooting

**Backend not starting?**
- Make sure port 8000 is available
- Check if uvicorn is installed: `pip install uvicorn`

**Frontend shows connection error?**
- Ensure the backend is running first
- Check that the backend is on http://127.0.0.1:8000
- Verify no firewall is blocking the connection

**Missing dependencies?**
- Run: `pip install -r requirements.txt`
- If plotly is missing: `pip install plotly`

## 📄 License

This is a demo project for sustainability trend tracking.

## 🤝 Contributing

This is a modular system designed for collaboration and extension. Feel free to add new features, keywords, brands, or data sources!
