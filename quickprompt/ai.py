"""AI backend for QuickPrompt."""

import sys
from openai import OpenAI

from rich.markdown import Markdown
from rich.console import Console

from .config import get_api_key, load_config


def create_client():
    """Create an OpenAI client with the stored API key."""
    api_key = get_api_key()
    if not api_key:
        console = Console()
        console.print("[bold red]Error:[/bold red] No API key configured.")
        console.print("\nSet your API key with:")
        console.print("  [cyan]qp config --api-key YOUR_KEY[/cyan]")
        console.print("\nOr set the OPENAI_API_KEY environment variable.")
        sys.exit(1)
    return OpenAI(api_key=api_key)


def stream_response(prompt, stdin_content=None):
    """Stream a response from the AI model."""
    config = load_config()
    client = create_client()
    console = Console()

    # Build messages
    messages = [{"role": "system", "content": config["system_prompt"]}]

    # Build user message
    user_content = prompt
    if stdin_content:
        user_content = f"{prompt}\n\n--- Content from stdin ---\n{stdin_content}"

    messages.append({"role": "user", "content": user_content})

    # Stream the response
    collected_chunks = []
    full_response = ""

    try:
        stream = client.chat.completions.create(
            model=config["model"],
            messages=messages,
            max_tokens=config["max_tokens"],
            temperature=config["temperature"],
            stream=True,
        )

        with console.status("[bold green]Thinking..."):
            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    collected_chunks.append(content)
                    full_response += content

        # Render final response as markdown
        console.print()
        console.print(Markdown(full_response))
        console.print()

        return full_response

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        sys.exit(1)
