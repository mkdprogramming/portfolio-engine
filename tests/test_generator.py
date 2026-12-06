from fastapi.testclient import TestClient
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.generator import load_profile, render, generate
from src.main import app
client = TestClient(app)

def test_load_example():
    d = load_profile("portfolio.yaml")
    assert d["name"] == "Md Muktadir Rahman"
    assert "Docker" in d["skills"]

def test_render_contains_sections(tmp_path):
    d = load_profile("portfolio.yaml")
    html = render(d, theme="dark")
    assert "Md Muktadir Rahman" in html and "ShopCoffee" in html and "#111827" in html
    out = generate("portfolio.yaml", str(tmp_path), theme="light")
    assert os.path.exists(out) and "AI Software Engineer" in open(out).read()

def test_api_and_preview():
    assert client.get("/health").json()["status"] == "ok"
    assert client.get("/api/portfolio").json()["title"].startswith("AI Software Engineer")
    assert "Md Muktadir Rahman" in client.get("/preview?theme=dark").text
