# ⚡ QuickPrompt

<!-- Logo placeholder -->
<div align="center">

# ⚡ qp

**Lightning-fast AI prompts from your terminal**

[![Python 3.7+](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://img.shields.io/badge/pypi-1.0.0-green.svg)](https://pypi.org/)

*Ask AI questions without leaving your terminal. Pipe files, stream responses, keep history.*

[Installation](#-installation) • [Usage](#-usage) • [Features](#-features) • [Configuration](#-configuration) • [Contributing](#-contributing)

</div>

---

## 🚀 Demo

```bash
$ qp "Explain quantum computing in simple terms"

# Output (rendered with beautiful markdown):
# Quantum computing uses quantum bits (qubits) instead of classical bits...
```

```bash
$ cat error.log | qp "What's causing this error?"
```

## 📦 Installation

```bash
# Clone and install
git clone https://github.com/zehedisodef1-oss/quickprompt.git
cd quickprompt
pip install -e .

# Or install directly
pip install git+https://github.com/zehedisodef1-oss/quickprompt.git
```

### Quick Setup

```bash
# Set your OpenAI API key
qp config --api-key sk-your-key-here

# Or use environment variable
export OPENAI_API_KEY=sk-your-key-here
```

## 💡 Usage

### Basic Questions

```bash
# Ask a question
qp "What is the difference between TCP and UDP?"

# Ask about code
qp "Explain this regex: ^(?=.*[A-Z]).{8,}$"
```

### Pipe Support

```bash
# Summarize a file
cat README.md | qp "Summarize this in 3 bullet points"

# Analyze logs
tail -n 50 server.log | qp "Find the errors and explain them"

# Review code
cat main.py | qp "Review this code and suggest improvements"
```

### Configuration

```bash
# View current settings
qp config --show

# Change model
qp config --model gpt-4o

# Set temperature
qp config --temperature 0.5

# Set system prompt
qp config --system "You are a senior Python developer"
```

### History

```bash
# View last 5 prompts
qp history

# View last 20
qp history --last 20

# Clear history
qp history --clear
```

### Override Options

```bash
# Use a different model for one query
qp "Explain monads" --model gpt-4o

# Custom system prompt
qp "Write a haiku" --system "You are a Japanese poet"
```

## ✨ Features

- ⚡ **Instant prompts** — Just type `qp "your question"` and get answers
- 🔄 **Streaming responses** — See the AI typing in real-time
- 📝 **Markdown rendering** — Beautiful formatted output with syntax highlighting
- 🔧 **Pipe support** — `cat file.txt | qp "summarize"` works out of the box
- 📜 **History tracking** — All your prompts and responses are saved locally
- 🎛️ **Configurable** — Change model, temperature, system prompt on the fly
- 🔑 **Secure** — API key stored locally, never sent to third parties
- 🎨 **Beautiful CLI** — Powered by [Rich](https://github.com/Textualize/rich)
- 🖥️ **Multiple models** — Support for all OpenAI models

## ⚙️ Configuration

Configuration is stored in `~/.quickprompt/config.json`.

| Setting | Default | Description |
|---------|---------|-------------|
| `model` | `gpt-4o-mini` | Default OpenAI model |
| `max_tokens` | `2048` | Maximum response tokens |
| `temperature` | `0.7` | Response creativity (0.0-2.0) |
| `system_prompt` | _helpful assistant_ | Default system instructions |
| `history_enabled` | `true` | Save prompt history |
| `max_history` | `100` | Maximum history entries |

## 🛠️ Requirements

- Python 3.7+
- OpenAI API key

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Commit** your changes: `git commit -m 'Add amazing feature'`
4. **Push** to the branch: `git push origin feature/amazing-feature`
5. **Open** a Pull Request

### Ideas for Contributions

- 🌈 Support for more AI providers (Anthropic, Google, etc.)
- 📊 Token usage tracking
- 🔍 Web search integration
- 💾 Conversation threading
- 🎯 Custom prompt templates

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ⚡ by [zehedisodef1-oss](https://github.com/zehedisodef1-oss)**

If you find QuickPrompt useful, consider giving it a ⭐!

</div>
