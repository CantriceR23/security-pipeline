# Security Data Pipeline

A real-time security data pipeline built with Python, Apache Kafka, PostgreSQL, Redis, and AWS S3 — containerized with Docker.

## Architecture
```
Client → FastAPI → Kafka → Consumer → PostgreSQL / S3
                              ↓
                           Redis (caching)
```

## Tech Stack

- **FastAPI** — REST API for ingesting security logs
- **Apache Kafka** — Message broker for real-time event streaming
- **PostgreSQL + pgvector** — Persistent storage with vector search capability for AI-ready threat detection
- **Redis** — In-memory caching layer
- **AWS S3** — Raw and processed log storage
- **Docker Compose** — Full local orchestration

## Features

- Real-time security log ingestion via REST API
- Event-driven architecture using Kafka topics
- Dual storage strategy — hot cache in Redis, cold storage in S3
- Fully containerized and portable

## Running Locally

1. Clone the repo
2. Create a `.env` file using the provided variables
3. Run `docker compose up --build`
4. API available at `http://localhost:8000`
5. Kafka UI available at `http://localhost:8080`

## Environment Variables
```
POSTGRES_USER
POSTGRES_PASSWORD
POSTGRES_DB
REDIS_HOST
KAFKA_BOOTSTRAP_SERVERS
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
AWS_REGION
S3_BUCKET_RAW
S3_BUCKET_PROCESSED
```

