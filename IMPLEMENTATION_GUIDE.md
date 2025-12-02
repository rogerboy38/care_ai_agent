# Care AI Agent - Implementation Guide

This document provides complete code and instructions for implementing all critical files in the Care AI Agent project.

## Quick Reference

Repository: https://github.com/rogerboy38/care_ai_agent
Spec: https://gist.githubusercontent.com/rogerboy38/07d2e1f0258010aee31d056f00c11540/raw/a6360759fc180a24c98d47a7da9405f2f97e1c16/ai-caregiver-agent-spec.md

## Files Already Created ✅

1. README.md
2. frappe_app/care_ai_integration/hooks.py
3. frappe_app/care_ai_integration/PROJECT_STRUCTURE.md

## Critical Files to Create Next

### 1. infra/docker-compose.yml

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: care_ai
      POSTGRES_PASSWORD: care_ai_password
      POSTGRES_DB: care_ai
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  backend:
    build:
      context: ../backend
      dockerfile: ../infra/Dockerfile.backend
    environment:
      - DATABASE_URL=postgresql+psycopg://care_ai:care_ai_password@postgres:5432/care_ai
      - REDIS_URL=redis://redis:6379/0
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - redis
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

  celery_worker:
    build:
      context: ../backend
      dockerfile: ../infra/Dockerfile.backend
    environment:
      - DATABASE_URL=postgresql+psycopg://care_ai:care_ai_password@postgres:5432/care_ai
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - postgres
      - redis
    command: celery -A app.tasks.scheduler worker --loglevel=info

  celery_beat:
    build:
      context: ../backend
      dockerfile: ../infra/Dockerfile.backend
    environment:
      - DATABASE_URL=postgresql+psycopg://care_ai:care_ai_password@postgres:5432/care_ai
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - postgres
      - redis
    command: celery -A app.tasks.scheduler beat --loglevel=info

volumes:
  postgres_data:
```

### 2. backend/requirements.txt

```
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
psycopg[binary]==3.1.13
alembic==1.12.1
pydantic==2.5.0
pydantic-settings==2.1.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
redis==5.0.1
celery==5.3.4
openai==1.3.5
requests==2.31.0
python-dotenv==1.0.0
```

### 3. backend/app/main.py

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1 import health, patients, medications, appointments, health_metrics

app = FastAPI(
    title="AI Caregiver Agent API",
    version="0.1.0",
    description="FastAPI backend for AI Caregiver Agent",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(patients.router, prefix="/api/v1/patients", tags=["patients"])
app.include_router(medications.router, prefix="/api/v1/medications", tags=["medications"])
app.include_router(appointments.router, prefix="/api/v1/appointments", tags=["appointments"])
app.include_router(health_metrics.router, prefix="/api/v1/health-metrics", tags=["health_metrics"])

@app.get("/")
async def root():
    return {
        "status": "ok",
        "service": "care_ai_agent",
        "version": "0.1.0",
        "environment": settings.ENV
    }
```

### 4. backend/app/core/config.py

```python
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Environment
    ENV: str = "development"
    
    # Database
    DATABASE_URL: str = "postgresql+psycopg://care_ai:care_ai@localhost:5432/care_ai"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # OpenAI
    OPENAI_API_KEY: Optional[str] = None
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    BACKEND_CORS_ORIGINS: list = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

### 5. backend/app/core/database.py

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=True if settings.ENV == "development" else False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 6. backend/app/api/v1/health.py

```python
from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "care_ai_agent_backend"
    }
```

### 7. frappe_app/care_ai_integration/care_ai_integration/integrations/medication.py

```python
import frappe
import requests
from frappe import _

def _get_settings():
    \"\"\"Get Care AI Settings\"\"\"
    settings = frappe.get_single("Care AI Settings")
    if not settings.base_url or not settings.api_key:
        frappe.throw(_("Care AI Settings are not configured"))
    return settings

def after_insert(doc, method=None):
    \"\"\"Sync medication to backend after insert\"\"\"
    _sync_medication(doc, action="create")

def on_update(doc, method=None):
    \"\"\"Sync medication to backend after update\"\"\"
    _sync_medication(doc, action="update")

def on_trash(doc, method=None):
    \"\"\"Notify backend when medication is deleted\"\"\"
    settings = _get_settings()
    if not settings.enable_medications:
        return
    
    if not doc.care_ai_agent_id:
        return  # Never synced to backend
    
    headers = {
        "Authorization": f"Bearer {settings.api_key}",
        "Content-Type": "application/json",
    }
    
    url = f\"{settings.base_url.rstrip('/')}/api/v1/medications/{doc.care_ai_agent_id}\"
    try:
        resp = requests.delete(url, headers=headers, timeout=5)
        resp.raise_for_status()
    except Exception as exc:
        frappe.log_error(frappe.get_traceback(), "Care AI Medication Delete Failed")

def _sync_medication(doc, action="create"):
    \"\"\"Internal method to sync medication\"\"\"
    settings = _get_settings()
    if not settings.enable_medications:
        return
    
    # Build payload matching backend API
    payload = {
        "patient_external_id": doc.patient,
        "medication_name": doc.medication_name,
        "dosage": doc.dosage,
        "frequency": doc.frequency,
        "reminder_times": doc.reminder_times or [],
        "start_date": str(doc.start_date) if doc.start_date else None,
        "end_date": str(doc.end_date) if doc.end_date else None,
        "prescribing_doctor": doc.prescribing_doctor,
        "notes": doc.notes,
    }
    
    headers = {
        "Authorization": f"Bearer {settings.api_key}",
        "Content-Type": "application/json",
    }
    
    try:
        if action == "create":
            url = f\"{settings.base_url.rstrip('/')}/api/v1/medications\"
            resp = requests.post(url, json=payload, headers=headers, timeout=5)
        else:  # update
            if not doc.care_ai_agent_id:
                # First time sync, treat as create
                url = f\"{settings.base_url.rstrip('/')}/api/v1/medications\"
                resp = requests.post(url, json=payload, headers=headers, timeout=5)
            else:
                url = f\"{settings.base_url.rstrip('/')}/api/v1/medications/{doc.care_ai_agent_id}\"
                resp = requests.patch(url, json=payload, headers=headers, timeout=5)
        
        resp.raise_for_status()
        data = resp.json()
        
        # Store backend ID for future updates
        if "id" in data and not doc.care_ai_agent_id:
            frappe.db.set_value("Care Medication", doc.name, "care_ai_agent_id", data["id"], update_modified=False)
            
    except Exception as exc:
        frappe.log_error(frappe.get_traceback(), "Care AI Medication Sync Failed")
        frappe.throw(_(f"Failed to sync medication with Care AI Agent: {exc}"))
```

### 8. Dockerfile.backend

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    postgresql-client \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Default command (overridden in docker-compose)
CMD [\"uvicorn\", \"app.main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]
```

### 9. docs/data-model.sql

```sql
-- Paste the SQL from the spec here
-- Patients, Medications, Appointments, Health Metrics, Chat History tables

CREATE TABLE patients (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    dob DATE,
    gender VARCHAR(10),
    blood_type VARCHAR(5),
    allergies JSONB,
    chronic_conditions TEXT[],
    emergency_contacts JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Add remaining tables from spec...
```

## Next Steps

1. **Create all files** listed above using GitHub web interface or git clone + local editing
2. **Set up environment**:
   ```bash
   cd infra
   cp .env.example .env
   # Edit .env with your OPENAI_API_KEY
   docker-compose up -d
   ```

3. **Install Frappe app** on your Frappe Cloud site:
   ```bash
   bench get-app https://github.com/rogerboy38/care_ai_agent --branch main
   bench --site sysmayal.v.frappe.cloud install-app care_ai_integration
   ```

4. **Configure Care AI Settings** in ERPNext:
   - Navigate to Care AI Settings doctype
   - Set Base URL (e.g., http://backend:8000)
   - Set API Key
   - Enable sync modules

## Additional Resources

- See PROJECT_STRUCTURE.md for complete file tree
- See README.md for project overview
- See technical spec: https://gist.githubusercontent.com/rogerboy38/07d2e1f0258010aee31d056f00c11540/raw/a6360759fc180a24c98d47a7da9405f2f97e1c16/ai-caregiver-agent-spec.md
