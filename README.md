# Pharma Inventory SaaS (Demo)

**Stack:** FastAPI + PostgreSQL (or SQLite dev) + React (Vite) + Docker + CI  
**Features:** Products, Clients, Orders, Simple Analytics

## Run (dev, all-in-one)
```bash
# backend
cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
uvicorn app.main:app --reload

# frontend
cd ../frontend && npm install && npm run dev
```

## Test
```bash
cd backend && pytest -q
```

## CI
- Lint + Test on PR
- Build Docker image on main
