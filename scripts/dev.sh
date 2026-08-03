#!/bin/bash
# =============================================================================
# Guru Technology Website — Local Development Script
# =============================================================================
# Starts all four services in dependency order:
#   1. Backend (port 8001)
#   2. Chatbot (port 8002)
#   3. API Gateway (port 8000)
#   4. Frontend (port 3000)
#
# Usage: ./scripts/dev.sh
# =============================================================================

set -e

# Store PIDs for cleanup
PIDS=()

cleanup() {
    echo ""
    echo "Stopping all services..."
    for pid in "${PIDS[@]}"; do
        if kill -0 "$pid" 2>/dev/null; then
            kill "$pid" 2>/dev/null
        fi
    done
    # Wait briefly for graceful shutdown, then force kill
    sleep 1
    for pid in "${PIDS[@]}"; do
        if kill -0 "$pid" 2>/dev/null; then
            kill -9 "$pid" 2>/dev/null
        fi
    done
    echo "All services stopped."
    exit 0
}

trap cleanup SIGINT SIGTERM EXIT

wait_for_port() {
    local port=$1
    local name=$2
    local max_attempts=30
    local attempt=0
    while ! nc -z localhost "$port" 2>/dev/null && [ $attempt -lt $max_attempts ]; do
        sleep 1
        attempt=$((attempt + 1))
    done
    if [ $attempt -eq $max_attempts ]; then
        echo "WARNING: $name (port $port) did not start within ${max_attempts}s"
    else
        echo "$name is ready on port $port"
    fi
}

# Load environment variables from root .env if it exists
if [ -f .env ]; then
    echo "Loading environment from .env"
    set -a
    source .env
    set +a
fi

# 1. Start Backend (port 8001)
echo "Starting Backend (port 8001)..."
(cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8001) &
PIDS+=($!)
wait_for_port 8001 "Backend"

# 2. Start Chatbot (port 8002)
echo "Starting Chatbot (port 8002)..."
(cd chatbot && uvicorn app.main:app --reload --host 0.0.0.0 --port 8002) &
PIDS+=($!)
wait_for_port 8002 "Chatbot"

# 3. Start API Gateway (port 8000)
echo "Starting API Gateway (port 8000)..."
(cd api && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000) &
PIDS+=($!)
wait_for_port 8000 "API Gateway"

# 4. Start Frontend (port 3000)
echo "Starting Frontend (port 3000)..."
(cd frontend && npm run dev) &
PIDS+=($!)

echo ""
echo "============================================="
echo " All services started!"
echo "============================================="
echo "  Frontend:    http://localhost:3000"
echo "  API Gateway: http://localhost:8000"
echo "  Backend:     http://localhost:8001"
echo "  Chatbot:     http://localhost:8002"
echo "============================================="
echo ""
echo "Press Ctrl+C to stop all services."
echo ""

# Wait for all background processes
wait
