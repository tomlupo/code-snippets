# Code Snippets

A collection of reusable Python code snippets for common tasks including data visualization and messaging integrations.

## Contents

| Snippet | Description |
|---------|-------------|
| [plotly_prices_chart_with_dynamic_rebasing.py](snippets/plotly_prices_chart_with_dynamic_rebasing.py) | Interactive Plotly chart with dynamic price rebasing |
| [telegram_send_to_bot.py](snippets/telegram_send_to_bot.py) | Utilities for sending messages via Telegram Bot API |

## Installation

```bash
# Clone the repository
git clone https://github.com/tomlupo/code-snippets.git
cd code-snippets

# Install dependencies with uv
uv sync
```

## Usage

### Interactive Price Chart

Creates an interactive chart with time-period buttons that automatically rebase prices to 100.

```python
from snippets.plotly_prices_chart_with_dynamic_rebasing import create_rebased_chart, generate_sample_data

# Using sample data
df = generate_sample_data()
fig = create_rebased_chart(df, output_path='output/chart.html')

# Using your own data (DataFrame with 'Date' and 'Price' columns)
fig = create_rebased_chart(your_dataframe)
```

### Telegram Bot Messaging

Send messages, photos, and documents to Telegram chats.

```bash
# Set environment variables
export TELEGRAM_TOKEN='your-bot-token'
export TELEGRAM_CHAT_ID='your-chat-id'
```

```python
from snippets.telegram_send_to_bot import send_telegram_message, send_telegram_photo

# Send a text message
send_telegram_message("Hello, World!")

# Send a photo
send_telegram_photo("path/to/image.png")
```

## Requirements

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) package manager (recommended)
- See [pyproject.toml](pyproject.toml) for dependencies

## License

MIT License - see [LICENSE](LICENSE) for details.
