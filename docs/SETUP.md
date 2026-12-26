# Environment setup

```bash
cp backend/.env.example backend/.env
docker compose up --build
```

Backend: http://localhost:8000/docs

Run tests:

```bash
cd backend
pip install -r requirements.txt
pytest
```

Before production, replace placeholder model and treatment logic with registered, tested, expert-vetted services.
