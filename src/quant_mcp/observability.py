from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from fastapi import FastAPI


def setup_fastapi_instrumentation(app: FastAPI) -> None:
    # In a full implementation, you'd wire up a tracer provider,
    # exporter (like Jaeger or OTLP), etc.
    FastAPIInstrumentor.instrument_app(app)
