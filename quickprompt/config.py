"""Configuration management for QuickPrompt."""

import os
import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".quickprompt"
CONFIG_FILE = CONFIG_DIR / "config.json"
HISTORY_FILE = CONFIG_DIR / "history.json"

DEFAULT_CONFIG = {
    "api_key": "",
    "model": "gpt-4o-mini",
    "max_tokens": 2048,
    "temperature": 0.7,
    "system_prompt": "You are a helpful assistant. Respond concisely and format output in markdown when appropriate.",
    "history_enabled": True,
    "max_history": 100,
}


def ensure_config_dir():
    """Create config directory if it doesn't exist."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)


def load_config():
    """Load configuration from file, creating default if missing."""
    ensure_config_dir()
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r") as f:
            saved = json.load(f)
        # Merge with defaults for any missing keys
        config = {**DEFAULT_CONFIG, **saved}
        return config
    save_config(DEFAULT_CONFIG)
    return DEFAULT_CONFIG.copy()


def save_config(config):
    """Save configuration to file."""
    ensure_config_dir()
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def get_api_key():
    """Get API key from config or environment variable."""
    config = load_config()
    api_key = config.get("api_key", "") or os.environ.get("OPENAI_API_KEY", "")
    return api_key


def load_history():
    """Load conversation history."""
    if not HISTORY_FILE.exists():
        return []
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)


def save_to_history(prompt, response, model):
    """Save a prompt/response pair to history."""
    config = load_config()
    if not config.get("history_enabled", True):
        return

    history = load_history()

    entry = {
        "timestamp": __import__("datetime").datetime.now().isoformat(),
        "model": model,
        "prompt": prompt,
        "response": response,
    }

    history.append(entry)

    # Trim to max history size
    max_hist = config.get("max_history", 100)
    if len(history) > max_hist:
        history = history[-max_hist:]

    ensure_config_dir()
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


def clear_history():
    """Clear all history."""
    if HISTORY_FILE.exists():
        HISTORY_FILE.unlink()
