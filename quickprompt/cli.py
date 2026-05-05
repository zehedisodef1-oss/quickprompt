"""CLI interface for QuickPrompt."""

import sys
import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown

from . import __version__
from .config import (
    load_config,
    save_config,
    load_history,
    clear_history,
    save_to_history,
)
from .ai import stream_response


console = Console()


def read_stdin():
    """Read content from stdin if available."""
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    return None


@click.group(invoke_without_command=True)
@click.argument("prompt", nargs=-1)
@click.option("--version", "-v", is_flag=True, help="Show version.")
@click.option("--model", "-m", default=None, help="Override the model to use.")
@click.option("--system", "-s", default=None, help="Override system prompt.")
@click.option("--temperature", "-t", type=float, default=None, help="Override temperature.")
@click.pass_context
def cli(ctx, prompt, version, model, system, temperature):
    """⚡ QuickPrompt - Lightning-fast AI prompts from your terminal.

    Usage: qp "your question here"
           echo "some text" | qp "summarize this"
    """
    if version:
        console.print(f"quickprompt v{__version__}")
        return

    if ctx.invoked_subcommand is not None:
        return

    prompt_text = " ".join(prompt) if prompt else None
    stdin_content = read_stdin()

    if not prompt_text and not stdin_content:
        click.echo(ctx.get_help())
        return

    if not prompt_text:
        prompt_text = "Please analyze and respond to the following content:"

    # Apply overrides
    config = load_config()
    if model:
        config["model"] = model
    if system:
        config["system_prompt"] = system
    if temperature is not None:
        config["temperature"] = temperature

    response = stream_response(prompt_text, stdin_content)
    save_to_history(prompt_text, response, config["model"])


@cli.command()
@click.option("--api-key", "-k", default=None, help="Set your OpenAI API key.")
@click.option("--model", "-m", default=None, help="Set default model.")
@click.option("--system", "-s", default=None, help="Set system prompt.")
@click.option("--temperature", "-t", type=float, default=None, help="Set temperature.")
@click.option("--max-tokens", type=int, default=None, help="Set max tokens.")
@click.option("--show", is_flag=True, help="Show current configuration.")
def config(api_key, model, system, temperature, max_tokens, show):
    """Configure QuickPrompt settings."""
    cfg = load_config()

    if show:
        table = Table(title="QuickPrompt Configuration")
        table.add_column("Setting", style="cyan")
        table.add_column("Value", style="green")
        for key, value in cfg.items():
            if key == "api_key" and value:
                value = value[:8] + "..." + value[-4:]
            table.add_row(key, str(value))
        console.print(table)
        return

    changed = False
    if api_key is not None:
        cfg["api_key"] = api_key
        changed = True
    if model is not None:
        cfg["model"] = model
        changed = True
    if system is not None:
        cfg["system_prompt"] = system
        changed = True
    if temperature is not None:
        cfg["temperature"] = temperature
        changed = True
    if max_tokens is not None:
        cfg["max_tokens"] = max_tokens
        changed = True

    if changed:
        save_config(cfg)
        console.print("[bold green]✓ Configuration saved![/bold green]")
    else:
        console.print("Use [cyan]qp config --show[/cyan] to view settings.")
        console.print("Use [cyan]qp config --api-key KEY[/cyan] to set your API key.")


@cli.command()
@click.option("--clear", is_flag=True, help="Clear all history.")
@click.option("--last", "-n", default=5, help="Show last N entries.")
def history(clear, last):
    """View or manage prompt history."""
    if clear:
        clear_history()
        console.print("[bold green]✓ History cleared![/bold green]")
        return

    entries = load_history()
    if not entries:
        console.print("[dim]No history yet. Start asking questions![/dim]")
        return

    entries = entries[-last:]

    for i, entry in enumerate(entries, 1):
        console.print(Panel(
            f"[bold]Prompt:[/bold] {entry['prompt'][:100]}{'...' if len(entry['prompt']) > 100 else ''}\n"
            f"[dim]{entry['timestamp']} • {entry['model']}[/dim]",
            title=f"#{i}",
            border_style="blue",
        ))

    console.print(f"\n[dim]Showing last {len(entries)} entries.[/dim]")


@cli.command()
def models():
    """List popular available models."""
    table = Table(title="Popular OpenAI Models")
    table.add_column("Model", style="cyan")
    table.add_column("Description", style="white")

    models_list = [
        ("gpt-4o", "Most capable, multimodal"),
        ("gpt-4o-mini", "Fast & affordable (default)"),
        ("gpt-4-turbo", "Previous gen, powerful"),
        ("gpt-3.5-turbo", "Fastest, cheapest"),
        ("o1-preview", "Advanced reasoning"),
        ("o1-mini", "Reasoning, cost-effective"),
    ]

    for name, desc in models_list:
        table.add_row(name, desc)

    console.print(table)
    console.print("\nSet model with: [cyan]qp config --model MODEL_NAME[/cyan]")


def main():
    """Entry point."""
    cli()
