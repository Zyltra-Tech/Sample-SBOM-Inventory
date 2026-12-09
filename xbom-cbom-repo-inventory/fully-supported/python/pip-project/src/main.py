"""
XBOM Sample — Data Processing CLI Entry Point.

This module serves as the CLI entry point for the sample data processing
application. It imports and uses all major declared dependencies to provide
realistic source code for SBOM import-tracing tests.
"""

import click
import numpy as np
import pandas as pd
import requests
import yaml

from processor import DataProcessor
from api_client import APIClient
from config import load_config


@click.group()
@click.option("--config", "-c", default="config.yaml", help="Path to config file.")
@click.pass_context
def cli(ctx: click.Context, config: str) -> None:
    """XBOM Sample Data Processor — a sample CLI for SBOM testing."""
    ctx.ensure_object(dict)
    ctx.obj["config"] = load_config(config)
    click.echo(f"Loaded configuration from {config}")


@cli.command()
@click.argument("input_file")
@click.option("--output", "-o", default="output.csv", help="Output file path.")
@click.pass_context
def process(ctx: click.Context, input_file: str, output: str) -> None:
    """Process a CSV data file."""
    config = ctx.obj["config"]
    processor = DataProcessor(config)

    click.echo(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file)
    click.echo(f"Loaded {len(df)} rows with columns: {list(df.columns)}")

    # Use numpy for numerical operations
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    click.echo(f"Found {len(numeric_cols)} numeric columns")

    result = processor.transform(df)
    result.to_csv(output, index=False)
    click.echo(f"Wrote processed data to {output}")


@cli.command()
@click.argument("url")
@click.option("--timeout", "-t", default=30, help="Request timeout in seconds.")
@click.pass_context
def fetch(ctx: click.Context, url: str, timeout: int) -> None:
    """Fetch data from a remote API endpoint."""
    config = ctx.obj["config"]
    client = APIClient(
        base_url=config.get("api", {}).get("base_url", ""),
        timeout=timeout,
    )

    click.echo(f"Fetching data from {url}...")
    data = client.get(url)
    click.echo(f"Received {len(data)} bytes")


@cli.command()
@click.pass_context
def info(ctx: click.Context) -> None:
    """Display environment and version information."""
    click.echo("XBOM Sample Data Processor")
    click.echo(f"  pandas:   {pd.__version__}")
    click.echo(f"  numpy:    {np.__version__}")
    click.echo(f"  requests: {requests.__version__}")
    click.echo(f"  click:    {click.__version__}")
    click.echo(f"  pyyaml:   {yaml.__version__}")


if __name__ == "__main__":
    cli()
