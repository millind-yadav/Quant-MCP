# Quant-MCP

An open-source Model Context Protocol (MCP) server that exposes a financial time-series feature store to LLM agents, complete with a companion C# client library.

## Project Status

- [ ] **Week 1:** Project scaffolding, schema design, and boilerplate setup.
- [ ] **Week 2:** Core MCP server implementation, SQLite storage integration, and data seeding script.
- [ ] **Week 3:** C# Client implementation, basic observability, and testing.
- [ ] **Week 4:** CI/CD setup, Docker containerization, docs, and benchmarking.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.12, C# (.NET 8) |
| Server | FastAPI, MCP Python SDK, Pydantic v2 |
| Data | SQLite, yfinance |
| Observability | OpenTelemetry, Prometheus |
| Testing | pytest, hypothesis |
| Agents | LangGraph |
| Deployment | Docker, GitHub Actions |

## Quickstart

### Development Setup

1. Copy the `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Generate the lockfile and install dependencies via `uv`:
   ```bash
   uv lock
   uv sync
   ```

3. Run the development server (locally script):
   ```bash
   ./scripts/run_local.sh
   ```

### Benchmarks

Run benchmarks locally using Locust to stress test the API:
```bash
cd benchmarks
locust -f locustfile.py
```
View the results in `benchmarks/README.md` for more details on metrics scaling.
