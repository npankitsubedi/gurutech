#!/bin/bash
# Start all services for local development
# Usage: ./scripts/dev.sh

set -e

trap 'echo "Stopping all services..."; kill 0' EXIT

echo "Starting Backend (port 8001)..."
(cd backend && uvicorn app.main:app --reload --port 8001) &

echo "Starting Chatbot (port 8002)..."
(cd chatbot && uvicorn app.main:app --reload --port 8002) &

echo "Starting API (port 8000)..."
(cd api && uvicorn app.main:app --reload --port 8000) &

echo "Starting Frontend (port 3000)..."
(cd frontend && npm run dev) &

echo ""
echo "All services started!"
echo "  Frontend: http://localhost:3000"
echo "  API:      http://localhost:8000"
echo "  Backend:  http://localhost:8001"
echo "  Chatbot:  http://localhost:8002"
echo ""
echo "Press Ctrl+C to stop all services."

wait
