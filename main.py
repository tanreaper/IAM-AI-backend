"""Main entry point for Private AI IAM application."""

import click
import uvicorn
from pathlib import Path


@click.group()
def cli():
    """Private AI for IAM - AI-powered Identity & Access Management."""
    pass


@cli.command()
@click.option('--host', default='0.0.0.0', help='Host to bind to')
@click.option('--port', default=8000, help='Port to bind to')
@click.option('--reload', is_flag=True, help='Enable auto-reload')
def serve(host, port, reload):
    """Start the FastAPI server."""
    click.echo(f"Starting Private AI IAM server on {host}:{port}...")
    uvicorn.run(
        "api.app:create_app",
        host=host,
        port=port,
        reload=reload,
        factory=True
    )


@cli.command()
def seed():
    """Generate and load seed data."""
    click.echo("Generating seed data...")
    from scripts.seed_data import main as seed_main
    seed_main()


@cli.command()
def index():
    """Index data into RAG knowledge base."""
    click.echo("Indexing knowledge base...")
    from scripts.index_knowledge_base import main as index_main
    index_main()


@cli.command()
def demo():
    """Run the investor demo."""
    from scripts.run_demo import main as demo_main
    demo_main()


@cli.command()
def chat():
    """Start interactive chat CLI."""
    click.echo("Starting interactive chat...")
    click.echo("(This feature is not yet implemented)")
    # TODO: Implement interactive chat CLI


@cli.command()
def setup():
    """Initial setup - create directories, seed data, and index."""
    click.echo("Running initial setup...")

    # Create data directory
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    click.echo(f"✓ Created data directory: {data_dir}")

    # Create docs directory
    docs_dir = Path("docs")
    docs_dir.mkdir(exist_ok=True)
    click.echo(f"✓ Created docs directory: {docs_dir}")

    # Generate seed data
    click.echo("\nGenerating seed data...")
    from scripts.seed_data import main as seed_main
    seed_main()

    # Index knowledge base
    click.echo("\nIndexing knowledge base...")
    from scripts.index_knowledge_base import main as index_main
    index_main()

    click.echo("\n✅ Setup complete! You can now run:")
    click.echo("  python main.py serve    # Start the API server")
    click.echo("  python main.py demo     # Run the demo")


if __name__ == '__main__':
    cli()