# Guru Technology Website

Full-stack monorepo for [Guru Technology](https://gurutechnology.com.np) — an AI consulting company based in Kathmandu, Nepal. The project is organized into four independent modules that communicate over HTTP.

## Project Structure

```
guru-tech-website/
├── frontend/               # Next.js application (port 3000)
├── api/                    # FastAPI service (port 8000)
├── backend/                # Data & business logic (port 8001)
├── chatbot/                # AI chatbot service (port 8002)
├── scripts/
│   └── dev.sh              # Start all services locally
├── docker-compose.yml      # Orchestrate all services
├── .env.example            # Environment variable template
└── README.md               # This file
```

### Module Overview

| Module | Technology | Port | Purpose |
|--------|-----------|------|---------|
| `frontend/` | Next.js (TypeScript) | 3000 | UI, SSR, SEO |
| `api/` | FastAPI (Python) | 8000 | Public API, validation, email, routing |
| `backend/` | FastAPI (Python) | 8001 | Content CRUD, database, file storage |
| `chatbot/` | FastAPI (Python) | 8002 | AI chat responses via OpenAI |

### Communication Flow

```
Browser → Frontend (3000) → API (8000) → Backend (8001)
                                       → Chatbot (8002) → OpenAI
```

## Prerequisites

- **Node.js** >= 18
- **Python** >= 3.11
- **npm** (comes with Node.js)
- **pip** (comes with Python)
- **Docker & Docker Compose** (optional, for containerized development)

## Setup

1. Clone the repository:

   ```bash
   git clone <repo-url>
   cd guru-tech-website
   ```

2. Copy the environment template and fill in your values:

   ```bash
   cp .env.example .env
   ```

3. Install dependencies for each module:

   ```bash
   # Frontend
   cd frontend && npm install && cd ..

   # API
   cd api && pip install -r requirements.txt && cd ..

   # Backend
   cd backend && pip install -r requirements.txt && cd ..

   # Chatbot
   cd chatbot && pip install -r requirements.txt && cd ..
   ```

## Running the Project

### Option 1: All services at once (script)

```bash
./scripts/dev.sh
```

This starts all four services in the background. Press `Ctrl+C` to stop them all.

### Option 2: Docker Compose

```bash
docker-compose up
```

### Option 3: Run modules individually

#### Frontend

```bash
cd frontend
npm run dev
# Runs on http://localhost:3000
```

#### API

```bash
cd api
uvicorn app.main:app --reload --port 8000
# Runs on http://localhost:8000
# API docs at http://localhost:8000/docs
```

#### Backend

```bash
cd backend
uvicorn app.main:app --reload --port 8001
# Runs on http://localhost:8001
```

#### Chatbot

```bash
cd chatbot
uvicorn app.main:app --reload --port 8002
# Runs on http://localhost:8002
```

## Testing

```bash
# Frontend (Vitest)
cd frontend && npm run test:run

# Frontend (Playwright e2e)
cd frontend && npm run test:e2e

# API
cd api && pytest

# Backend
cd backend && pytest

# Chatbot
cd chatbot && pytest
```

## Environment Variables

See [`.env.example`](.env.example) for all required variables and their descriptions.

## License

Private — Guru Technology Pvt. Ltd.
