# Care AI Agent - Complete Project Structure

This document outlines the complete file structure for the AI Caregiver Agent project.

## Repository Overview

```
care_ai_agent/
├── README.md                           ✅ CREATED
├── LICENSE
├── .gitignore
├── frappe_app/                         # Frappe/ERPNext Integration App
│   └── care_ai_integration/
│       ├── hooks.py                    ✅ CREATED
│       ├── __init__.py
│       ├── modules.txt
│       ├── patches.txt
│       ├── care_ai_integration/
│       │   ├── __init__.py
│       │   ├── doctype/
│       │   │   ├── care_ai_settings/
│       │   │   │   ├── __init__.py
│       │   │   │   ├── care_ai_settings.py
│       │   │   │   └── care_ai_settings.json
│       │   │   ├── care_medication/
│       │   │   │   ├── __init__.py
│       │   │   │   ├── care_medication.py
│       │   │   │   └── care_medication.json
│       │   │   ├── care_health_metric/
│       │   │   │   ├── __init__.py
│       │   │   │   ├── care_health_metric.py
│       │   │   │   └── care_health_metric.json
│       │   │   └── care_emergency_event/
│       │   │       ├── __init__.py
│       │   │       ├── care_emergency_event.py
│       │   │       └── care_emergency_event.json
│       │   ├── integrations/
│       │   │   ├── __init__.py
│       │   │   ├── medication.py       # Medication sync logic
│       │   │   ├── appointment.py      # Appointment sync logic
│       │   │   ├── health_metric.py    # Health metric sync logic
│       │   │   └── emergency.py        # Emergency event sync logic
│       │   ├── api.py                  # Whitelisted API methods
│       │   ├── utils.py                # Utility functions
│       │   └── tasks/
│       │       ├── __init__.py
│       │       ├── sync.py             # Scheduled sync tasks
│       │       └── reports.py          # Report generation tasks
│       └── README.md
├── backend/                            # FastAPI Microservice
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                     # FastAPI application entrypoint
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── health.py           # Health check endpoints
│   │   │       ├── patients.py         # Patient API
│   │   │       ├── medications.py      # Medication API
│   │   │       ├── appointments.py     # Appointment API
│   │   │       ├── health_metrics.py   # Health metrics API
│   │   │       └── emergencies.py      # Emergency API
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py               # Settings management
│   │   │   ├── database.py             # Database connection
│   │   │   ├── security.py             # Auth & security
│   │   │   └── logging.py              # Logging configuration
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── patient.py              # Patient SQLAlchemy model
│   │   │   ├── medication.py           # Medication model
│   │   │   ├── appointment.py          # Appointment model
│   │   │   ├── health_metric.py        # Health metric model
│   │   │   └── chat_history.py         # Chat history model
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── patient.py              # Pydantic schemas
│   │   │   ├── medication.py
│   │   │   ├── appointment.py
│   │   │   ├── health_metric.py
│   │   │   └── chat.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── ai_engine.py            # OpenAI GPT-4 integration
│   │   │   ├── medication_scheduler.py # Medication reminder logic
│   │   │   └── notification_service.py # SMS/Push/Email notifications
│   │   └── tasks/
│   │       ├── __init__.py
│   │       └── scheduler.py            # Celery tasks
│   ├── migrations/
│   │   └── README.md
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_health.py
│   ├── requirements.txt
│   ├── pyproject.toml
│   └── README.md
├── frontend/                           # Web & Mobile Clients
│   ├── web/
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   ├── vite.config.ts
│   │   ├── index.html
│   │   ├── src/
│   │   │   ├── main.tsx
│   │   │   ├── App.tsx
│   │   │   ├── pages/
│   │   │   │   ├── Dashboard.tsx
│   │   │   │   ├── Patients.tsx
│   │   │   │   ├── Medications.tsx
│   │   │   │   └── Appointments.tsx
│   │   │   ├── components/
│   │   │   └── api/
│   │   └── README.md
│   └── mobile/
│       └── README.md                   # Future React Native app
├── infra/                              # Docker, Kubernetes, CI/CD
│   ├── docker-compose.yml              # Local dev environment
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   ├── .env.example
│   ├── k8s/
│   │   ├── dev/
│   │   │   ├── deployment.yaml
│   │   │   ├── service.yaml
│   │   │   └── ingress.yaml
│   │   └── prod/
│   │       ├── deployment.yaml
│   │       ├── service.yaml
│   │       └── ingress.yaml
│   └── README.md
└── docs/                               # Documentation
    ├── architecture.md                 # System architecture overview
    ├── data-model.sql                  # Database schema (from spec)
    ├── api-reference.md                # API documentation
    ├── frappe-integration.md           # Frappe app integration guide
    ├── deployment.md                   # Deployment instructions
    └── development.md                  # Development setup guide
```

## File Creation Priority

### High Priority (Core Functionality)
1. ✅ README.md
2. ✅ frappe_app/care_ai_integration/hooks.py
3. Care AI Settings doctype (JSON + Python)
4. Integration modules (medication.py, appointment.py, health_metric.py)
5. Backend FastAPI main.py and core modules
6. Docker Compose for local development
7. Database models and migrations

### Medium Priority (Enhanced Features)
- Custom Frappe doctypes (Care Medication, Care Health Metric, Care Emergency Event)
- Backend API endpoints (v1/medications, v1/appointments, etc.)
- Frontend web dashboard skeleton
- Documentation files

### Low Priority (Future Enhancements)
- Mobile app structure
- Kubernetes manifests
- Advanced AI services
- CI/CD pipelines

## Next Steps

To continue development:

1. Create doctypes for Care AI Settings, Care Medication, Care Health Metric
2. Implement integration modules in `frappe_app/care_ai_integration/integrations/`
3. Build FastAPI backend with database models
4. Set up Docker Compose for local testing
5. Create frontend dashboard

## Installation

See individual README files in each directory for specific installation instructions.
