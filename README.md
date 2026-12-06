# 🧑‍💻 Portfolio Engine

![Python](https://img.shields.io/badge/Python-3.12-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688) ![Docker](https://img.shields.io/badge/Docker-ready-2496ED) ![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF) ![License: MIT](https://img.shields.io/badge/License-MIT-green)

Generate a developer portfolio site from **one file** — `portfolio.yaml` (or JSON). Render static HTML, switch light/dark theme, preview it live with FastAPI, and export it for free hosting (Netlify / Vercel / GitHub Pages).

## What it does
- Single source of truth: profile, skills, projects, experience in `portfolio.yaml`.
- `python -m src.cli generate` writes a self-contained `docs/index.html`.
- `GET /preview?theme=dark` renders the same site live; `GET /api/portfolio` returns the raw profile as JSON.

## Features
- [x] YAML + JSON profiles, required-field validation
- [x] Light / dark themes
- [x] Static export + FastAPI preview server
- [x] Example `portfolio.yaml` for Md Muktadir Rahman

## Architecture
```
portfolio.yaml ──▶ generator.py (load → validate → render) ──▶ docs/index.html
                        ▲
                 FastAPI preview (/preview, /api/portfolio)
```

## Tech Stack
| Layer | Choice |
|---|---|
| Language | Python 3.12 |
| Config | YAML (`pyyaml`) |
| Preview API | FastAPI |
| Export | Static HTML (no build step) |
| Tests | pytest + FastAPI TestClient |
| DevOps | Docker, docker-compose, GitHub Actions |

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m src.cli generate --input portfolio.yaml --output docs --theme dark
uvicorn src.main:app --reload   # preview at http://localhost:8000/preview
pytest -q
```

## Docker
```bash
docker build -t portfolio-engine .
docker run -p 8000:8000 portfolio-engine
# or: docker compose up --build
```

## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/api/portfolio` | Profile as JSON |
| GET | `/preview?theme=light\|dark` | Rendered portfolio HTML |

## Project Structure
```
portfolio-engine/
├── portfolio.yaml            # example profile (edit this!)
├── src/generator.py src/cli.py src/main.py
├── tests/test_generator.py
├── Dockerfile docker-compose.yml .github/workflows/ci.yml
├── requirements.txt .env.example
└── README.md LICENSE
```

## Roadmap
- [ ] More themes + custom CSS
- [ ] PDF export
- [ ] Optional OpenAI bio polish behind `OPENAI_API_KEY`

## License
MIT — see `LICENSE`.

---

Built by Md Muktadir Rahman — AI Software Engineer | DevOps
