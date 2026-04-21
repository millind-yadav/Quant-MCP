# Architecture & Design

## Four-Week Plan
1. Project scaffolding & schema layout
2. MCP server & basic SQLite backend
3. C# Client UI/library wrappers, Testing
4. CI/CD & Docker

## Decision Log

### Architecture
- FastAPI serves as the base for the MCP JSON-RPC protocol parser.

### Tool Schema
- Standardizing around four primary tools: price fetching, feature calculation, backtest execution and schema discovery.

### Auth Model
- Auth is enforced uniformly in all environments; local development uses a well-known key value set via .env, not a code-level bypass.

### Observability
- OpenTelemetry and Prometheus for tracking latency.

### Open Questions
- How do we handle extremely large array returns for financial datasets over JSON?
