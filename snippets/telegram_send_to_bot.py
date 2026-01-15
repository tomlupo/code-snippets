# -*- coding: utf-8 -*-
"""
Telegram Bot Messaging Utilities

A collection of functions for sending messages, photos, and documents
to Telegram chats via the Telegram Bot API.

Usage:
    Set environment variables TELEGRAM_TOKEN and TELEGRAM_CHAT_ID,
    then use the provided functions to send messages.

Example:
    export TELEGRAM_TOKEN='your-bot-token'
    export TELEGRAM_CHAT_ID='your-chat-id'
    python telegram_send_to_bot.py
"""

import os
import requests
from tabulate import tabulate
import pandas as pd

# Configuration from environment variables
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN', '')
TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', '')

def send_telegram_message(message: str, use_html: bool = True) -> dict:
    """
    Send a text message to a Telegram chat.

    Args:
        message: The message text to send
        use_html: If True, wraps message in <pre> tags for monospace formatting

    Returns:
        dict: Response from Telegram API
    """
    url = f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage'
    text = f"<pre>{message}</pre>" if use_html else message
    payload = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': text,
        'parse_mode': 'HTML' if use_html else None
    }
    response = requests.post(url, data=payload)
    return response.json()


def send_telegram_photo(photo_path: str) -> dict:
    """
    Send a photo to a Telegram chat.

    Args:
        photo_path: Path to the image file

    Returns:
        dict: Response from Telegram API
    """
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendPhoto"
    with open(photo_path, 'rb') as photo:
        files = {'photo': photo}
        data = {'chat_id': TELEGRAM_CHAT_ID}
        response = requests.post(url, files=files, data=data)
    return response.json()


def send_telegram_document(document_path: str) -> dict:
    """
    Send a document/file to a Telegram chat.

    Args:
        document_path: Path to the document file

    Returns:
        dict: Response from Telegram API
    """
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendDocument"
    with open(document_path, 'rb') as document:
        files = {'document': document}
        data = {'chat_id': TELEGRAM_CHAT_ID}
        response = requests.post(url, files=files, data=data)
    return response.json()


def format_dataframe_for_telegram(df: pd.DataFrame, float_format: str = '{:.4f}') -> str:
    """
    Format a pandas DataFrame as a table string suitable for Telegram.

    Args:
        df: DataFrame to format
        float_format: Format string for float columns

    Returns:
        str: Formatted table string
    """
    df_formatted = df.copy()

    # Format float columns
    for col in df_formatted.select_dtypes(include=['float64', 'float32']).columns:
        df_formatted[col] = df_formatted[col].map(float_format.format)

    return tabulate(df_formatted, headers='keys', tablefmt='pipe',
                    numalign="right", stralign="right")


# Example usage (only runs when script is executed directly)
if __name__ == "__main__":
    # Verify credentials are set
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("Error: Set TELEGRAM_TOKEN and TELEGRAM_CHAT_ID environment variables")
        exit(1)

    # Example: Send a simple message
    response = send_telegram_message("Hello from code-snippets!")
    print(f"Message sent: {response.get('ok', False)}")