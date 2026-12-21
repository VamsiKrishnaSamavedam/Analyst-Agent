"""AI Agent: safe ETL utilities and natural-language PostgreSQL analysis."""


def main() -> None:
    """Load the CLI only when called, not when importing service modules."""
    from ai_agent.cli import main as cli_main

    cli_main()


__all__ = ["main"]
