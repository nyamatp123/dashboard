#!/bin/bash

# Quick Start Script for Sustainability Trend Dashboard
# This script starts both backend and frontend

echo "🌱 Sustainability Trend Tracker - Quick Start"
echo "=============================================="
echo ""

# Get the directory where the script is located
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Check if dependencies are installed
echo "📦 Checking dependencies..."
if ! command -v uvicorn &> /dev/null; then
    echo "⚠️  uvicorn not found. Installing dependencies..."
    pip install -r requirements.txt -q
fi

# Kill any existing processes on port 8000
echo "🧹 Cleaning up existing processes..."
lsof -ti:8000 | xargs kill -9 2>/dev/null
pkill -f "streamlit run frontend/app.py" 2>/dev/null

# Start backend
echo "🚀 Starting backend API..."
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload > /tmp/backend.log 2>&1 &
BACKEND_PID=$!

# Wait for backend to start
echo "⏳ Waiting for backend to be ready..."
sleep 3

# Check if backend is running
if curl -s http://127.0.0.1:8000/ > /dev/null 2>&1; then
    echo "✅ Backend is running on http://127.0.0.1:8000"
    echo "📚 API docs available at http://127.0.0.1:8000/docs"
else
    echo "❌ Backend failed to start. Check /tmp/backend.log for errors"
    exit 1
fi

echo ""
echo "🌱 Starting frontend dashboard..."
echo "📍 Dashboard will open at http://localhost:8501"
echo ""
echo "💡 Press Ctrl+C to stop both services"
echo "=============================================="
echo ""

# Start frontend (this will block)
streamlit run frontend/app.py

# Cleanup on exit
echo ""
echo "🧹 Shutting down..."
kill $BACKEND_PID 2>/dev/null
echo "✅ All services stopped"
