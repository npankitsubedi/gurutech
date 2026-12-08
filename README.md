# Guru Technology Website

Full-stack monorepo for [Guru Technology](https://gurutechnology.com.np) — an AI consulting company based in Kathmandu, Nepal. The project is organized into four independent modules that communicate over HTTP.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Browser                                  │
└────────────────────────────┬────────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────────┐
│              Frontend (Next.js, port 3000)                       │
│         UI • SSR • SEO • Sitemap • JSON-LD                      │
└────────────────────────────┬────────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────────┐
│            API Gateway (FastAPI, port 8000)                      │
│      Public API • Validation • CORS • Email (SMTP)              │
└──────────┬─────────────────────────────────────┬────────────────┘
           │                                     │
┌──────────▼──────────────┐     ┌────────────────▼────────────────┐
│  Backend (FastAPI, 8001) │     │   Chatbot (FastAPI, 8002)       │
│  CRUD • SQLite • Images  │     │   RAG • ChromaDB • Handoff      │
└──────────────────────────┘     └─────────────────────────────────┘
```

### Module Overview

| Module | Technology | Port | Purpose |
|--------|-----------|------|---------|
| `frontend/` | Next.js (TypeScript) | 3000 | UI, SSR, SEO, sitemap, structured data |
| `api/` | FastAPI (Python) | 8000 | Public API gateway, validation, email (SMTP), routing |
| `backend/` | FastAPI (Python) | 8001 | Content CRUD, SQLite database, file storage |
| `chatbot/` | FastAPI (Python) | 8002 | RAG-based AI chat, ChromaDB, human handoff |

### Communication Flow

```
Browser → Frontend (3000) → API Gateway (8000) → Backend (8001)
                                                → Chatbot (8002) → API Gateway (handoff email)
```

- The Frontend communicates exclusively with the API Gateway
- The API Gateway proxies requests to Backend and Chatbot
- The Chatbot calls the API Gateway for handoff emails

## Prerequisites

- **Node.js** >= 18
- **Python** >= 3.11
- **npm** (comes with Node.js)
- **pip** (comes with Python)
- **Docker & Docker Compose** (optional, for containerized development)

## Resource Requirements

| Resource | Minimum | Notes |
|----------|---------|-------|
| RAM | 6 GB | The chatbot embedding model (~90MB) and ChromaDB run in-memory |
| CPU | Any modern CPU | All inference is CPU-only |
| GPU | Not required | The embedding model runs on CPU; no CUDA dependencies |
| Disk | ~2 GB | For dependencies, model weights, and vector store |

The chatbot uses the pre-trained `all-MiniLM-L6-v2` sentence-transformers model for embeddings. This model is loaded lazily on first request and performs CPU-only inference — no training or GPU is involved.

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

   See the [Environment Variables](#environment-variables) section below for details on each variable.

3. Install dependencies for each module:

   ```bash
   # Frontend
   cd frontend && npm install && cd ..

   # API Gateway
   cd api && pip install -r requirements.txt && cd ..

   # Backend
   cd backend && pip install -r requirements.txt && cd ..

   # Chatbot
   cd chatbot && pip install -r requirements.txt && cd ..
   ```

   > The chatbot dependencies include `sentence-transformers` and `chromadb`. The embedding model weights (~90MB) are downloaded automatically on first use.

## Running the Project

### Option 1: Docker Compose (recommended)

```bash
docker-compose up
```

This builds and starts all four services with correct networking. The chatbot container is limited to 2GB memory.

Services become available at:
- Frontend: http://localhost:3000
- API Gateway: http://localhost:8000 (docs at http://localhost:8000/docs)
- Backend: http://localhost:8001
- Chatbot: http://localhost:8002

## Vercel deployment

The repository includes Vercel entrypoints for all three FastAPI services. Create
three Vercel projects with their **Root Directory** set to `api/`, `backend/`,
and `chatbot/`, respectively, and deploy the `frontend/` directory as a
fourth project. The frontend project should have:

```text
NEXT_PUBLIC_BASE_URL=https://your-production-domain
NEXT_PUBLIC_API_URL=https://your-api-gateway-domain
```

The API gateway project should have:

```text
FRONTEND_ORIGIN=https://your-production-domain
FRONTEND_ORIGINS=https://your-preview-domain.vercel.app
BACKEND_URL=https://your-backend-domain
CHATBOT_URL=https://your-chatbot-domain
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USERNAME=...
SMTP_PASSWORD=...
SMTP_FROM_ADDRESS=noreply@your-domain
SMTP_CUSTOMER_SERVICE_EMAIL=...
```

SMTP credentials are read only from Vercel environment variables and must not
be committed to the repository. Configure them separately for Preview and
Production environments.

The `api/` gateway is stateless and is suitable for Vercel serverless
functions. The `backend/` and `chatbot/` entrypoints are included for
compatibility, but production deployments should use a persistent service for
them: the content service needs durable database/file storage, while the
chatbot needs durable ChromaDB storage and enough memory for the embedding
model. If they are deployed on Vercel, use an external database/object store
and vector store and treat the local filesystem and in-memory handoff state as
ephemeral.

### Option 2: Dev script (all services at once)

```bash
./scripts/dev.sh
```

Starts services in dependency order: Backend → Chatbot → API Gateway → Frontend. Press `Ctrl+C` to stop all services.

### Option 3: Run modules individually

#### Frontend

```bash
cd frontend
npm run dev
# Runs on http://localhost:3000
```

#### API Gateway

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

## Environment Variables

All environment variables are documented in `.env.example`. Copy it to `.env` and fill in your values.

### Frontend

| Variable | Description | Default |
|----------|-------------|---------|
| `NEXT_PUBLIC_BASE_URL` | Public base URL of the site (used for sitemap, OG tags) | `http://localhost:3000` |
| `NEXT_PUBLIC_API_URL` | URL of the API Gateway (used by browser requests) | `http://localhost:8000` |

### API Gateway

| Variable | Description | Default |
|----------|-------------|---------|
| `FRONTEND_ORIGIN` | Allowed CORS origin (the frontend URL) | `http://localhost:3000` |
| `BACKEND_URL` | Internal URL of the Backend service | `http://localhost:8001` |
| `CHATBOT_URL` | Internal URL of the Chatbot service | `http://localhost:8002` |
| `SMTP_HOST` | SMTP server hostname | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP server port (587 for TLS) | `587` |
| `SMTP_USERNAME` | SMTP authentication username | — |
| `SMTP_PASSWORD` | SMTP authentication password | — |
| `SMTP_FROM_ADDRESS` | Sender email address for outgoing emails | — |
| `SMTP_CUSTOMER_SERVICE_EMAIL` | Recipient for contact form and handoff emails | — |

### Backend

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | SQLite database connection string | `sqlite:///./storage/guru_tech.db` |

### Chatbot

| Variable | Description | Default |
|----------|-------------|---------|
| `API_GATEWAY_URL` | URL of the API Gateway (for handoff email calls) | `http://localhost:8000` |
| `EMBEDDING_MODEL` | Sentence-transformers model name | `all-MiniLM-L6-v2` |
| `CONFIDENCE_THRESHOLD` | Minimum confidence for RAG answers (0.0–1.0) | `0.6` |
| `TOP_K` | Number of document chunks to retrieve | `5` |
| `CHUNK_SIZE` | Target chunk size in tokens | `400` |
| `CHUNK_OVERLAP` | Overlap between chunks in tokens | `50` |
| `MAX_HISTORY` | Max conversation messages to retain | `10` |
| `CHROMA_PERSIST_DIRECTORY` | Path for ChromaDB persistent storage | `storage/chroma` |

## Testing

```bash
# Frontend (Vitest unit tests)
cd frontend && npm run test:run

# Frontend (Playwright e2e tests)
cd frontend && npm run test:e2e

# API Gateway
cd api && pytest

# Backend
cd backend && pytest

# Chatbot
cd chatbot && pytest
```

### Property-Based Tests

The project uses property-based testing (Hypothesis for Python, fast-check for TypeScript) to verify correctness properties across many randomized inputs. These run as part of the standard test suites above.

## Health Checks

Each service exposes a health endpoint:

| Service | Endpoint |
|---------|----------|
| API Gateway | `GET http://localhost:8000/health` |
| Backend | `GET http://localhost:8001/health` |
| Chatbot | `GET http://localhost:8002/health` |

## Chatbot Administration

The chatbot includes an admin endpoint to rebuild the knowledge base index:

```bash
curl -X POST http://localhost:8002/admin/reindex
```

This re-indexes all source documents from the knowledge base into ChromaDB.

## License

Private — Guru Technology Pvt. Ltd.
