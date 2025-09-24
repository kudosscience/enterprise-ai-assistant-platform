# Deployment Guide

## Overview

This guide covers deployment options for the Enterprise AI Assistant Platform, from development to production environments.

## Table of Contents

- [Development Deployment](#development-deployment)
- [Docker Deployment](#docker-deployment)
- [Production Deployment](#production-deployment)
- [Cloud Deployment](#cloud-deployment)
- [Monitoring & Observability](#monitoring--observability)
- [Security Considerations](#security-considerations)
- [Scaling & Performance](#scaling--performance)

## Development Deployment

### Local Development Setup

1. **Clone and Setup**
   ```bash
   git clone <repository-url>
   cd enterprise-ai-assistant-platform
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Environment Configuration**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start Dependencies**
   ```bash
   docker-compose up -d neo4j postgres chromadb mlflow
   ```

4. **Run Application**
   ```bash
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## Docker Deployment

### Single Container

Build and run the application in a single container:

```bash
# Build image
docker build -t enterprise-ai-platform .

# Run container
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=your_key \
  -e NEO4J_URI=bolt://host.docker.internal:7687 \
  enterprise-ai-platform
```

### Docker Compose (Recommended)

The complete stack with all dependencies:

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f enterprise-ai-api

# Stop services
docker-compose down
```

### Docker Compose Override

For production, create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  enterprise-ai-api:
    environment:
      - DEBUG=false
      - LOG_LEVEL=INFO
    deploy:
      replicas: 3
      resources:
        limits:
          memory: 2G
        reservations:
          memory: 1G

  neo4j:
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs
    environment:
      - NEO4J_AUTH=neo4j/production_password

volumes:
  neo4j_data:
  neo4j_logs:
```

Run with: `docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d`

## Production Deployment

### Environment Variables

Required production environment variables:

```env
# Application
DEBUG=false
LOG_LEVEL=INFO
API_HOST=0.0.0.0
API_PORT=8000

# Security
SECRET_KEY=your-secret-key-change-in-production
JWT_SECRET=your-jwt-secret
CORS_ORIGINS=https://yourdomain.com

# LLM APIs
OPENAI_API_KEY=prod-key
ANTHROPIC_API_KEY=prod-key
GOOGLE_API_KEY=prod-key

# Databases
NEO4J_URI=bolt://neo4j-prod:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=secure-password
CHROMADB_HOST=chromadb-prod
POSTGRES_URL=postgresql://user:pass@postgres-prod:5432/db

# Monitoring
MLFLOW_TRACKING_URI=http://mlflow-prod:5000
PROMETHEUS_GATEWAY=prometheus-gateway:9091
SENTRY_DSN=your-sentry-dsn
```

### System Requirements

**Minimum Requirements:**
- CPU: 4 cores
- RAM: 8GB
- Storage: 50GB SSD
- Network: 1Gbps

**Recommended (Production):**
- CPU: 8+ cores
- RAM: 16GB+
- Storage: 200GB+ SSD
- Network: 10Gbps
- Load Balancer

### Database Configuration

#### Neo4j Production Setup

```bash
# Neo4j configuration
# docker-compose.prod.yml
neo4j:
  image: neo4j:5.15-enterprise
  environment:
    - NEO4J_AUTH=neo4j/secure_password
    - NEO4J_ACCEPT_LICENSE_AGREEMENT=yes
    - NEO4J_dbms_memory_heap_initial__size=2G
    - NEO4J_dbms_memory_heap_max__size=4G
    - NEO4J_dbms_memory_pagecache_size=2G
  volumes:
    - neo4j_data:/data
    - neo4j_logs:/logs
  deploy:
    resources:
      limits:
        memory: 8G
```

#### PostgreSQL Production Setup

```yaml
postgres:
  image: postgres:15
  environment:
    - POSTGRES_DB=enterprise_ai
    - POSTGRES_USER=ai_user
    - POSTGRES_PASSWORD=secure_password
  volumes:
    - postgres_data:/var/lib/postgresql/data
  deploy:
    resources:
      limits:
        memory: 4G
```

### Reverse Proxy Setup

#### Nginx Configuration

```nginx
upstream enterprise_ai {
    server app1:8000;
    server app2:8000;
    server app3:8000;
}

server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/ssl/certs/cert.pem;
    ssl_certificate_key /etc/ssl/private/key.pem;

    location / {
        proxy_pass http://enterprise_ai;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /ws/ {
        proxy_pass http://enterprise_ai;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

## Cloud Deployment

### AWS Deployment

#### ECS with Fargate

```yaml
# ecs-task-definition.json
{
  "family": "enterprise-ai-platform",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "2048",
  "memory": "4096",
  "executionRoleArn": "arn:aws:iam::account:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "enterprise-ai-api",
      "image": "your-account.dkr.ecr.region.amazonaws.com/enterprise-ai:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "NEO4J_URI",
          "value": "bolt://neo4j.cluster.internal:7687"
        }
      ],
      "secrets": [
        {
          "name": "OPENAI_API_KEY",
          "valueFrom": "arn:aws:secretsmanager:region:account:secret:openai-key"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/enterprise-ai",
          "awslogs-region": "us-west-2",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

#### Terraform Configuration

```hcl
# main.tf
resource "aws_ecs_cluster" "enterprise_ai" {
  name = "enterprise-ai-cluster"
}

resource "aws_ecs_service" "enterprise_ai" {
  name            = "enterprise-ai-service"
  cluster         = aws_ecs_cluster.enterprise_ai.id
  task_definition = aws_ecs_task_definition.enterprise_ai.arn
  desired_count   = 3
  
  network_configuration {
    subnets         = var.private_subnets
    security_groups = [aws_security_group.enterprise_ai.id]
  }
  
  load_balancer {
    target_group_arn = aws_lb_target_group.enterprise_ai.arn
    container_name   = "enterprise-ai-api"
    container_port   = 8000
  }
}
```

### Google Cloud Deployment

#### Cloud Run

```yaml
# cloudbuild.yaml
steps:
- name: 'gcr.io/cloud-builders/docker'
  args: ['build', '-t', 'gcr.io/$PROJECT_ID/enterprise-ai:$COMMIT_SHA', '.']
- name: 'gcr.io/cloud-builders/docker'
  args: ['push', 'gcr.io/$PROJECT_ID/enterprise-ai:$COMMIT_SHA']
- name: 'gcr.io/cloud-builders/gcloud'
  args:
  - 'run'
  - 'deploy'
  - 'enterprise-ai-platform'
  - '--image=gcr.io/$PROJECT_ID/enterprise-ai:$COMMIT_SHA'
  - '--region=us-central1'
  - '--platform=managed'
  - '--memory=2Gi'
  - '--cpu=2'
  - '--max-instances=10'
```

### Azure Deployment

#### Container Instances

```yaml
# azure-container-group.yaml
apiVersion: 2021-03-01
location: eastus
name: enterprise-ai-platform
properties:
  containers:
  - name: enterprise-ai-api
    properties:
      image: youracr.azurecr.io/enterprise-ai:latest
      resources:
        requests:
          cpu: 2
          memoryInGb: 4
      ports:
      - port: 8000
        protocol: TCP
  osType: Linux
  restartPolicy: Always
  ipAddress:
    type: Public
    ports:
    - protocol: TCP
      port: 8000
```

## Monitoring & Observability

### Health Checks

Configure health checks for all deployment environments:

```yaml
# docker-compose.yml
services:
  enterprise-ai-api:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 60s
```

### Logging Configuration

```python
# core/logging.py - Production logging
import logging
import structlog
from pythonjsonlogger import jsonlogger

def setup_production_logging():
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=logging.INFO,
    )
    
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalParametersFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer()
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
```

## Security Considerations

### API Security

1. **Authentication & Authorization**
   ```python
   # Implement JWT authentication
   from fastapi_jwt_auth import AuthJWT
   
   @app.post("/login")
   def login(user: UserLogin, Authorize: AuthJWT = Depends()):
       # Validate user credentials
       access_token = Authorize.create_access_token(subject=user.username)
       return {"access_token": access_token}
   ```

2. **Rate Limiting**
   ```python
   from slowapi import Limiter, _rate_limit_exceeded_handler
   from slowapi.util import get_remote_address
   
   limiter = Limiter(key_func=get_remote_address)
   app.state.limiter = limiter
   app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
   
   @app.post("/api/v1/agents/research")
   @limiter.limit("10/minute")
   def research_endpoint(request: Request):
       # Endpoint logic
   ```

3. **Input Validation**
   ```python
   from pydantic import BaseModel, validator
   
   class SecureRequest(BaseModel):
       task: str
       
       @validator('task')
       def validate_task(cls, v):
           if len(v) > 1000:
               raise ValueError('Task too long')
           return v
   ```

### Network Security

- Use HTTPS/TLS for all communications
- Implement proper firewall rules
- Use VPC/private networks for database connections
- Enable WAF (Web Application Firewall)

### Data Security

- Encrypt sensitive data at rest
- Use secrets management (AWS Secrets Manager, Azure Key Vault)
- Implement proper access controls
- Regular security audits

## Scaling & Performance

### Horizontal Scaling

```yaml
# Kubernetes deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: enterprise-ai-platform
spec:
  replicas: 5
  selector:
    matchLabels:
      app: enterprise-ai-platform
  template:
    metadata:
      labels:
        app: enterprise-ai-platform
    spec:
      containers:
      - name: api
        image: enterprise-ai:latest
        resources:
          requests:
            memory: "1Gi"
            cpu: "500m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
---
apiVersion: v1
kind: Service
metadata:
  name: enterprise-ai-service
spec:
  selector:
    app: enterprise-ai-platform
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
```

### Database Scaling

#### Neo4j Clustering
```yaml
neo4j-core-1:
  image: neo4j:5.15-enterprise
  environment:
    - NEO4J_AUTH=neo4j/password
    - NEO4J_ACCEPT_LICENSE_AGREEMENT=yes
    - NEO4J_causal__clustering_minimum__core__cluster__size__at__formation=3
    - NEO4J_causal__clustering_initial__discovery__members=neo4j-core-1:5000,neo4j-core-2:5000,neo4j-core-3:5000
```

### Caching Strategy

```python
# Redis caching
import redis
from functools import wraps

redis_client = redis.Redis(host='redis', port=6379, db=0)

def cache_result(expiration=3600):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            cache_key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            cached = redis_client.get(cache_key)
            if cached:
                return json.loads(cached)
            
            result = func(*args, **kwargs)
            redis_client.setex(cache_key, expiration, json.dumps(result))
            return result
        return wrapper
    return decorator
```

## Troubleshooting

### Common Issues

1. **Memory Issues**
   - Increase container memory limits
   - Optimize LLM model loading
   - Implement connection pooling

2. **Database Connection Issues**
   - Check network connectivity
   - Verify credentials
   - Monitor connection pools

3. **Performance Issues**
   - Enable caching
   - Optimize database queries
   - Scale horizontally

### Debug Mode

Enable debug mode for troubleshooting:

```bash
export DEBUG=true
export LOG_LEVEL=DEBUG
python -m uvicorn main:app --reload
```

### Log Analysis

```bash
# Docker logs
docker-compose logs -f enterprise-ai-api

# Kubernetes logs
kubectl logs -f deployment/enterprise-ai-platform

# Search logs
grep "ERROR" /var/log/enterprise-ai/*.log
```

## Ultra-Budget Deployment

Deploy on free tiers with minimal cost by combining Render (Web), Supabase (Postgres), and Neo4j Aura (Free graph). Optional static frontends can use Netlify/Vercel free tiers. This suits demos and prototypes; expect cold starts and resource limits.

- Prerequisites: GitHub repo connected; you have accounts on Render, Supabase, Neo4j Aura, and your preferred DNS (Cloudflare recommended for free DNS/TLS).

### 1) Database Setup (Free tiers)

- Supabase Postgres (Free):
  - Create a new project. Copy the connection string (URI).
  - Set `POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` from the URI or use a single `DATABASE_URL` if you later add such support.

- Neo4j Aura Free:
  - Create an AuraDB Free instance. Copy Bolt URI, username, password.
  - Set `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`.

Note: The current code simulates external services and does not strictly require these to run, but setting them enables future real integrations.

### 2) Render Web Service (Free)

- Render detects `render.yaml` and `Dockerfile` in this repo.
- Create a Web Service → Select this repo → Environment: Docker → Instance Type: Free.
- Health check path: `/health/`.
- Environment variables (minimum):
  - `LOG_LEVEL=INFO`
  - `DEBUG=false`
  - `API_HOST=0.0.0.0`
  - `API_PORT=8000` (Render sets `$PORT`; container uses it automatically)
  - Optional: `OPENAI_API_KEY`, `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`, `POSTGRES_*`

Limitations: Free tier sleeps after ~15 minutes idle; first request may take up to ~60s while spinning up. Postgres free on Render expires in 30 days; use Supabase for durable free Postgres.

### 3) Custom Domain (Free DNS)

- Use Cloudflare (Free) or your registrar to point a domain to Render:
  - Add your domain in Render → get the target hostname
  - Create a CNAME record from `app.yourdomain.com` → Render’s hostname
  - Enable HTTPS (Render issues TLS automatically)

### 4) Local Test Before Deploy (optional)

```powershell
# Windows PowerShell
Copy-Item .env.example .env
# Set any needed keys in .env
docker build -t enterprise-ai-platform .
docker run --rm -p 8000:8000 --env-file .env enterprise-ai-platform
# Visit http://localhost:8000/health/
```

### 5) Cost Notes

- Render Web (Free): 750 instance hours/month; sleeps on idle.
- Supabase Postgres: Free tier suitable for dev; generous limits.
- Neo4j Aura Free: node/relationship limits suitable for demos.
- Domain/DNS: Cloudflare DNS free; domain costs ~$10/year depending on TLD.

### 6) Troubleshooting

- 502/Connectivity: Verify `PORT` is used (Dockerfile uses `$PORT` for uvicorn) and health path `/health/`.
- Cold starts: Expect ~30–60s delay after idle; keep-alive pings can help but may conflict with free-tier policies.
- Missing deps: See `requirements.txt` for runtime dependencies.
