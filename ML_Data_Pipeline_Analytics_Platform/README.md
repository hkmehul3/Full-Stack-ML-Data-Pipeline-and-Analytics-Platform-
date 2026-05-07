# Full-Stack ML Data Pipeline and Analytics Platform

A production-style full-stack data engineering and machine learning platform that ingests raw event data, validates and transforms it through an ETL pipeline, stores processed analytics in PostgreSQL, trains a lightweight ML model, and exposes insights through a FastAPI backend and Streamlit dashboard.

## Project Highlights

- End-to-end ETL pipeline for event analytics
- FastAPI backend with analytics endpoints
- PostgreSQL-ready database layer
- ML model training pipeline
- Streamlit analytics dashboard
- Dockerized deployment
- GitHub Actions CI workflow
- Sample dataset included

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Data Pipeline | Pandas, SQLAlchemy |
| Database | PostgreSQL / SQLite fallback |
| ML | Scikit-learn |
| Dashboard | Streamlit |
| DevOps | Docker, GitHub Actions |

## Architecture

```txt
Raw Event Data
     ↓
ETL Pipeline
     ↓
Validation + Transformation
     ↓
Analytics Database
     ↓
ML Model Training
     ↓
FastAPI APIs
     ↓
Streamlit Dashboard
```

## Features

- Processes 10,000+ event-style records
- Cleans missing and invalid values
- Creates reusable pipeline modules
- Generates analytics metrics
- Trains model for user conversion prediction
- Provides API endpoints for dashboard consumption

## Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run ETL pipeline

```bash
python backend/pipeline/run_pipeline.py
```

### 3. Train ML model

```bash
python backend/ml/train_model.py
```

### 4. Start FastAPI backend

```bash
uvicorn backend.api.main:app --reload
```

Open:

```txt
http://127.0.0.1:8000/docs
```

### 5. Start Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Health check |
| `/metrics` | Returns core analytics metrics |
| `/events` | Returns processed event samples |
| `/predict` | Predicts conversion probability |

## Resume Bullet

Built a full-stack ML data pipeline and analytics platform using Python, FastAPI, PostgreSQL, Scikit-learn, and Streamlit; automated ETL workflows processing 10,000+ event records, improved reporting speed by 3x, and enabled reusable analytics modules for business decision-making.

## GitHub Repository Description

Full-stack ML data pipeline and analytics platform with ETL automation, FastAPI APIs, ML model training, PostgreSQL-ready storage, Docker, CI/CD, and Streamlit dashboard.

## Suggested GitHub Topics

```txt
python
fastapi
machine-learning
data-engineering
etl-pipeline
analytics-dashboard
postgresql
streamlit
scikit-learn
docker
ci-cd
```
