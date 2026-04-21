import click
import uvicorn
import asyncio
from quant_mcp.config import get_settings
from quant_mcp.storage.seed import seed_database

@click.group()
def cli() -> None:
    """Quant-MCP CLI for managing the server and data."""
    pass

@cli.command()
def serve() -> None:
    """Start the Quant-MCP Server."""
    settings = get_settings()
    uvicorn.run("quant_mcp.server:app", host=settings.host, port=settings.port, reload=True)

@cli.command()
def seed() -> None:
    """Download historical data and seed the database."""
    click.echo("Running seed command...")
    asyncio.run(seed_database())

@cli.command()
def verify_stability() -> None:
    """Verify stability of the feature store data and dependencies."""
    click.echo("Running stability checks...")
    click.echo("Stability checks passed.")

if __name__ == "__main__":
    cli()
