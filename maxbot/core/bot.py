"""Main bot class for Max messenger"""

import asyncio
from typing import Dict, Any, Callable, Optional
from ..api.client import MaxClient


class MaxBot:
    """Main class for creating Max messenger bots"""
    
    def __init__(self, token: str):
        """
        Initialize the bot with an API token
        
        Args:
            token: The bot API token
        """
        self.token = token
        self.client = MaxClient(token)
        self.handlers: Dict[str, Callable] = {}
        
    def on_message(self, func: Callable):
        """Decorator to register a handler for incoming messages"""
        self.handlers['message'] = func
        return func
    
    def on_command(self, command: str):
        """Decorator to register a handler for specific commands"""
        def decorator(func: Callable):
            self.handlers[f'command_{command}'] = func
            return func
        return decorator
    
    async def handle_update(self, update: Dict[str, Any]):
        """Handle incoming updates from the Max API"""
        if 'message' in update:
            message = update['message']
            
            # Check if it's a command
            if message.get('text') and message['text'].startswith('/'):
                command_parts = message['text'][1:].split()
                command = command_parts[0]
                
                if f'command_{command}' in self.handlers:
                    await self.handlers[f'command_{command}'](self.client, message)
            else:
                # Handle regular message
                if 'message' in self.handlers:
                    await self.handlers['message'](self.client, message)
    
    async def start_polling(self):
        """Start polling for updates from Max API"""
        print("Starting bot polling...")
        
        while True:
            try:
                updates = await self.client.get_updates()
                
                for update in updates:
                    await self.handle_update(update)
                    
                await asyncio.sleep(1)  # Small delay between polling
                
            except Exception as e:
                print(f"Error during polling: {e}")
                await asyncio.sleep(5)  # Wait longer before retrying after error