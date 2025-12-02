# AI Caregiver Agent

## Overview

This repository contains the AI Caregiver Agent system - a comprehensive healthcare solution designed to assist elderly individuals and caregivers in managing daily health routines, medication schedules, appointments, emergency protocols, and wellness monitoring.

The system integrates GPT-based conversational AI with enterprise-grade backend architecture (FastAPI), ERPNext integration via a Frappe custom app, and multi-modal user interfaces (mobile app, web dashboard, voice interface).

## Repository Structure

```
care_ai_agent/
├── frappe_app/              # Frappe/ERPNext integration app
│   └── care_ai_integration/ # Installable on Frappe Cloud
├── backend/                 # FastAPI microservice
│   ├── app/                 # Core API application
│   ├── migrations/          # Database migrations
│   └── tests/               # Backend tests
├── frontend/                # Web and mobile clients
│   ├── web/                 # React TypeScript dashboard
│   └── mobile/              # React Native app (future)
├── infra/                   # Docker, Kubernetes, CI/CD
└── docs/                    # Architecture and API documentation
```

## Components

### 1. Frappe App (`frappe_app/care_ai_integration`)

A custom Frappe application that integrates ERPNext with the AI Caregiver backend:
- Custom doctypes for medications, appointments, health metrics
- Hooks into ERPNext Healthcare module
- Sync engine for bidirectional data flow with FastAPI backend
- Installable on Frappe Cloud via GitHub

**Installation on Frappe Cloud:**
```bash
# Add app from GitHub
bench get-app https://github.com/rogerboy38/care_ai_agent --branch main
bench --site sysmayal.frappe.cloud install-app care_ai_integration
```

### 2. Backend (`backend/`)

FastAPI-based microservice with:
- RESTful API for medications, appointments, health metrics
- OpenAI GPT-4 function calling integration
- PostgreSQL + Redis data layer
- Celery task scheduler for reminders
- WebSocket support for real-time updates

### 3. Frontend (`frontend/`)

- Web dashboard (React + TypeScript)
- Mobile app (React Native) - coming soon
- Voice interface integration

## Quick Start

### Development Environment

1. **Clone the repository:**
```bash
git clone https://github.com/rogerboy38/care_ai_agent.git
cd care_ai_agent
```

2. **Start backend with Docker Compose:**
```bash
cd infra
docker-compose up -d
```

3. **Install Frappe app locally:**
```bash
cd frappe_app
bench get-app care_ai_integration
bench --site dev.localhost install-app care_ai_integration
```

## Documentation

- [Architecture Overview](docs/architecture.md)
- [Data Model](docs/data-model.sql)
- [API Reference](docs/api-reference.md)
- [Frappe Integration Guide](docs/frappe-integration.md)

## Key Features

- **Medication Management**: Automated reminders, drug interaction checking, adherence tracking
- **Appointment Scheduling**: Calendar sync, auto-scheduling, transportation coordination
- **Health Monitoring**: Wearable device integration, vital signs tracking, anomaly detection
- **Emergency Protocols**: 3-tiered alert system, geo-location, fall detection
- **AI Conversational Support**: GPT-4 powered 24/7 health inquiries in multiple languages

## Technology Stack

**Backend:**
- FastAPI (Python 3.11+)
- PostgreSQL 15
- Redis 7
- Celery + RabbitMQ
- OpenAI GPT-4 API

**Frontend:**
- React 18 + TypeScript
- Vite
- TailwindCSS

**Integration:**
- Frappe Framework 15+
- ERPNext Healthcare module
- FHIR-compliant EHR endpoints

## Security & Compliance

- HIPAA-compliant encryption (AES-256 at rest, TLS 1.3 in transit)
- Role-based access control (RBAC)
- Multi-factor authentication (MFA)
- Automated audit logging

## Roadmap

- **Q1 2026**: AI model fine-tuning for eldercare
- **Q2 2026**: Caregiver burden analytics
- **Q3 2026**: Predictive hospitalization risk scoring
- **Q4 2026**: Multi-language expansion (10+ languages)

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

[MIT License](LICENSE)

## Support

- Technical Lead: rogerboy38
- Issues: [GitHub Issues](https://github.com/rogerboy38/care_ai_agent/issues)
- Documentation: [docs/](docs/)

## Acknowledgments

Based on the technical specification: [ai-caregiver-agent-spec.md](https://gist.githubusercontent.com/rogerboy38/07d2e1f0258010aee31d056f00c11540/raw/a6360759fc180a24c98d47a7da9405f2f97e1c16/ai-caregiver-agent-spec.md)
