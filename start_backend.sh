#!/bin/bash

echo "🚀 Starting Sustainability Trend Tracker Backend..."
echo "📍 API will be available at: http://127.0.0.1:8000"
echo "📚 API documentation at: http://127.0.0.1:8000/docs"
echo ""

cd "$(dirname "$0")"
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
