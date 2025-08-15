#!/usr/bin/env python3
"""
Iran News Aggregator - Main Application
Collects and displays recent news about Iran from various sources
"""

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
from datetime import datetime
import os

# Initialize FastAPI app
app = FastAPI(
    title="Iran News Aggregator",
    description="A comprehensive news aggregator for Iran-related news",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

# Sample news data (will be replaced with real data from scrapers)
SAMPLE_NEWS = [
    {
        "title": "Iran Nuclear Talks Continue in Vienna",
        "source": "Reuters",
        "summary": "International negotiations on Iran's nuclear program continue in Vienna...",
        "published": "2024-01-15T10:30:00Z",
        "category": "Politics",
        "url": "https://reuters.com/iran-nuclear-talks"
    },
    {
        "title": "Iran's Economy Shows Signs of Recovery",
        "source": "BBC",
        "summary": "Recent economic indicators suggest Iran's economy is stabilizing...",
        "published": "2024-01-15T09:15:00Z",
        "category": "Economy",
        "url": "https://bbc.com/iran-economy"
    },
    {
        "title": "Iranian Tech Startups Gain International Attention",
        "source": "TechCrunch",
        "summary": "Several Iranian technology startups are attracting international investors...",
        "published": "2024-01-15T08:45:00Z",
        "category": "Technology",
        "url": "https://techcrunch.com/iran-startups"
    }
]

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with latest news"""
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "news": SAMPLE_NEWS,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    )

@app.get("/api/news")
async def get_news():
    """API endpoint to get all news"""
    return {"news": SAMPLE_NEWS, "count": len(SAMPLE_NEWS)}

@app.get("/api/news/{category}")
async def get_news_by_category(category: str):
    """API endpoint to get news by category"""
    filtered_news = [item for item in SAMPLE_NEWS if item["category"].lower() == category.lower()]
    return {"news": filtered_news, "category": category, "count": len(filtered_news)}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    print("🚀 Starting Iran News Aggregator...")
    print("📰 News sources: Reuters, BBC, TechCrunch, and more...")
    print("🌐 Web interface: http://localhost:8000")
    print("📊 API docs: http://localhost:8000/docs")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
