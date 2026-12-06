"""FastAPI preview server for Portfolio Engine."""
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from src.generator import load_profile, render

app = FastAPI(title="Portfolio Engine API", version="1.0.0")
PROFILE = os.getenv("PORTFOLIO_FILE", "portfolio.yaml")

@app.get("/health")
def health():
    return {"status": "ok", "service": "portfolio-engine"}

@app.get("/api/portfolio")
def api_portfolio():
    try:
        return load_profile(PROFILE)
    except FileNotFoundError:
        raise HTTPException(404, "portfolio.yaml not found")
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.get("/preview", response_class=HTMLResponse)
def preview(theme: str = "light"):
    try:
        return render(load_profile(PROFILE), theme if theme in ("light", "dark") else "light")
    except FileNotFoundError:
        raise HTTPException(404, "portfolio.yaml not found")
