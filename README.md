# Airbyte Mini Clone

A lightweight pet project designed to act as an open-source data integration / ingestion engine (similar to Airbyte), capable of copying and synchronizing data from various sources (such as S3, databases, files, etc.) to destinations.

## Project Structure

- **`control_plane/`**: FastAPI backend service responsible for managing jobs, scheduling, ingestion control, chunk planning, and retries.
- **`connector_frontend/`**: React frontend built with TanStack Router, Tailwind CSS, and Vite.
- **`helm/`**: Helm charts for deploying the application to Kubernetes, along with a deployment script (`deploy.sh`).

## Getting Started

### 1. Control Plane Backend
Navigate to the `control_plane` directory and run the FastAPI service:
```bash
cd control_plane
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2. Frontend
Navigate to the `connector_frontend` directory and start the dev server:
```bash
connector_frontend
npm install
npm run dev
```

### 3. Kubernetes Deployment (Helm)
Use the provided deploy script in the `helm` folder to install or upgrade the release on your cluster:
```bash
cd helm
./deploy.sh [RELEASE_NAME] [NAMESPACE]
```
