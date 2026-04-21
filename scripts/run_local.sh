#!/bin/bash
set -e

if [ ! -f ".env" ]; then
    echo "Error: .env file not found. Please run 'cp .env.example .env' first."
    exit 1
fi

# Run docker-compose for dependencies + fast API reload
echo "Starting local dev environment (requires Docker)..."
docker-compose up -d prometheus jaeger
echo "Starting FastAPI server..."
uvicorn quant_mcp.server:app --reload --host 0.0.0.0 --port 8000
