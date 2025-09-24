# Ultra-Budget Deployment Guide

Deploy the Enterprise AI Assistant Platform for minimal or zero cost using Render (backend), Supabase (Postgres), Neo4j Aura (graph), and free DNS. This guide is for demos, prototypes, and personal projects.

---

## Prerequisites

- GitHub account and this repo pushed to GitHub
- Accounts on Render, Supabase, Neo4j Aura, and (optionally) Cloudflare
- Basic familiarity with environment variables and DNS

---

## 1. Database Setup (Free Tiers)

### Supabase Postgres (Free)

1. Go to [Supabase](https://supabase.com/) and create a new project.
2. Copy the connection string (URI) from the project settings.
3. Extract and set these environment variables:

   - `POSTGRES_HOST`
   - `POSTGRES_PORT`
   - `POSTGRES_DB`

### Neo4j Aura Free

1. Go to [Neo4j Aura](https://neo4j.com/cloud/aura/) and create a free instance.
2. Copy the Bolt URI, username, and password.
3. Set these environment variables:

   - `NEO4J_URI`
   - `NEO4J_USER`
   - `NEO4J_PASSWORD`

---

## 2. Deploy Backend on Render (Free Tier)

1. Log in to [Render](https://render.com/).
2. Click **New → Web Service** and connect your GitHub repo.
3. Render will detect `render.yaml` and `Dockerfile` automatically.

**Notes:**

---

## 3. Add a Custom Domain (Free DNS)

1. In Render, add your domain (e.g., `app.yourdomain.com`).
2. Render will provide a target hostname (e.g., `your-app.onrender.com`).
3. In your DNS provider (Cloudflare recommended), create a CNAME from your subdomain to Render’s hostname.

---

## 4. Local Test Before Deploy (Optional)

```powershell
Copy-Item .env.example .env
# Edit .env with your keys and connection info
# Build and run the container

docker build -t enterprise-ai-platform .
docker run --rm -p 8000:8000 --env-file .env enterprise-ai-platform
# Visit http://localhost:8000/health/ and http://localhost:8000/docs
```

---

## 5. Cost Breakdown

- **Render Web (Free):** 750 instance hours/month; sleeps on idle
- **Supabase Postgres:** Free tier, generous limits
- **Neo4j Aura Free:** Node/relationship limits suitable for demos

---

## 6. Troubleshooting

- **502/Connectivity:** Ensure Dockerfile uses `$PORT` and health path is `/health/`
- **Cold starts:** Expect 30–60s delay after idle
- **Missing deps:** See `requirements.txt` for runtime dependencies

---

## 7. Quick Try-it Commands

### Local Python (no Docker)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Run Tests

```powershell
python run_tests.py
```

---

## 8. References

- [Render Free Tier](https://render.com/docs/free)
- [Supabase Free Tier](https://supabase.com/pricing)
- [Neo4j Aura Free](https://neo4j.com/cloud/aura/)

---

For more details, see `docs/deployment.md` in this repo.
# Ultra-Budget Deployment Guide

Deploy the Enterprise AI Assistant Platform for minimal or zero cost using Render (backend), Supabase (Postgres), Neo4j Aura (graph), and free DNS. This guide is for demos, prototypes, and personal projects.

---

## Prerequisites
- GitHub account and this repo pushed to GitHub
- Accounts on Render, Supabase, Neo4j Aura, and (optionally) Cloudflare
- Basic familiarity with environment variables and DNS

---

## 1. Database Setup (Free Tiers)

### Supabase Postgres (Free)
1. Go to [Supabase](https://supabase.com/) and create a new project.
2. Copy the connection string (URI) from the project settings.
3. Extract and set these environment variables:
   - `POSTGRES_HOST`
   - `POSTGRES_PORT`
   - `POSTGRES_DB`
   - `POSTGRES_USER`
   - `POSTGRES_PASSWORD`
   (Or use `DATABASE_URL` if you add support for it.)

### Neo4j Aura Free
1. Go to [Neo4j Aura](https://neo4j.com/cloud/aura/) and create a free instance.
2. Copy the Bolt URI, username, and password.
3. Set these environment variables:
   - `NEO4J_URI`
   - `NEO4J_USER`
   - `NEO4J_PASSWORD`

---

## 2. Deploy Backend on Render (Free Tier)
1. Log in to [Render](https://render.com/).
2. Click **New → Web Service** and connect your GitHub repo.
3. Render will detect `render.yaml` and `Dockerfile` automatically.
4. Set environment to **Docker** and instance type to **Free**.
5. Set health check path to `/health/`.
6. Add these environment variables:
   - `LOG_LEVEL=INFO`
   - `DEBUG=false`
   - `API_HOST=0.0.0.0`
   - `API_PORT=8000` (Render sets `$PORT` automatically)
   - Optionally: `OPENAI_API_KEY`, `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`, `POSTGRES_*`
7. Click **Create Web Service** and wait for the build to finish.

**Notes:**
- Free tier sleeps after ~15 minutes idle. First request after sleep may take 30–60s.
- Render's free Postgres expires after 30 days—use Supabase for persistent free Postgres.

---

## 3. Add a Custom Domain (Free DNS)
1. In Render, add your domain (e.g., `app.yourdomain.com`).
2. Render will provide a target hostname (e.g., `your-app.onrender.com`).
3. In your DNS provider (Cloudflare recommended), create a CNAME from your subdomain to Render’s hostname.
4. Enable HTTPS (Render provides free TLS certificates).

---

## 4. Local Test Before Deploy (Optional)
```powershell
Copy-Item .env.example .env
# Edit .env with your keys and connection info
# Build and run the container

docker build -t enterprise-ai-platform .
docker run --rm -p 8000:8000 --env-file .env enterprise-ai-platform
# Visit http://localhost:8000/health/ and http://localhost:8000/docs
```

---

## 5. Cost Breakdown
- **Render Web (Free):** 750 instance hours/month; sleeps on idle
- **Supabase Postgres:** Free tier, generous limits
- **Neo4j Aura Free:** Node/relationship limits suitable for demos
- **Domain/DNS:** Cloudflare DNS free; domain costs ~$10/year

---

## 6. Troubleshooting
- **502/Connectivity:** Ensure Dockerfile uses `$PORT` and health path is `/health/`
- **Cold starts:** Expect 30–60s delay after idle
- **Missing deps:** See `requirements.txt` for runtime dependencies

---

## 7. Quick Try-it Commands

### Local Python (no Docker)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Run Tests
```powershell
python run_tests.py
```

---

## 8. References
- [Render Free Tier](https://render.com/docs/free)
- [Supabase Free Tier](https://supabase.com/pricing)
- [Neo4j Aura Free](https://neo4j.com/cloud/aura/)
- [Cloudflare Free DNS](https://www.cloudflare.com/plans/)

---

For more details, see `docs/deployment.md` in this repo.
