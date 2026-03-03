# MaxBot

MaxBot is a Python package for creating bots for Max messenger. This package provides a simple and intuitive interface for building bots that can interact with users through the Max messenger platform.

## Installation

```bash
pip install maxbot
```

## Usage

```python
from maxbot import MaxBot

# Create a new bot instance
bot = MaxBot('your-bot-token')

# Register a handler for incoming messages
@bot.on_message
async def handle_message(client, message):
    # Echo the received message back to the sender
    await client.send_message(message['chat']['id'], f"You said: {message['text']}")

# Start the bot
import asyncio
asyncio.run(bot.start_polling())
```

## Features

- Easy-to-use decorators for handling different types of messages
- Support for command handling
- Asynchronous design for better performance
- Built-in methods for sending, editing, and deleting messages

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.