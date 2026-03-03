"""API client for Max messenger"""

import aiohttp
from typing import Dict, Any, Optional


class MaxClient:
    """API client for interacting with Max messenger API"""
    
    def __init__(self, token: str):
        """
        Initialize the client with an API token
        
        Args:
            token: The bot API token
        """
        self.token = token
        self.base_url = "https://api.maximessenger.com/v1"  # Placeholder URL
        self.session: Optional[aiohttp.ClientSession] = None
    
    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()
    
    async def get_updates(self) -> list:
        """Get updates from the Max API"""
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        try:
            url = f"{self.base_url}/getUpdates"
            headers = {"Authorization": f"Bearer {self.token}"}
            
            async with self.session.get(url, headers=headers) as response:
                data = await response.json()
                return data.get('result', [])
        except Exception as e:
            print(f"Error fetching updates: {e}")
            return []
    
    async def send_message(self, chat_id: str, text: str, **kwargs) -> Dict[str, Any]:
        """
        Send a message to a chat
        
        Args:
            chat_id: ID of the chat to send the message to
            text: Text of the message
            **kwargs: Additional parameters
            
        Returns:
            Response from the API
        """
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        try:
            url = f"{self.base_url}/sendMessage"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.token}"
            }
            payload = {
                "chat_id": chat_id,
                "text": text,
                **kwargs
            }
            
            async with self.session.post(url, json=payload, headers=headers) as response:
                return await response.json()
        except Exception as e:
            print(f"Error sending message: {e}")
            return {}
    
    async def edit_message(self, message_id: str, text: str, **kwargs) -> Dict[str, Any]:
        """
        Edit an existing message
        
        Args:
            message_id: ID of the message to edit
            text: New text for the message
            **kwargs: Additional parameters
            
        Returns:
            Response from the API
        """
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        try:
            url = f"{self.base_url}/editMessage"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.token}"
            }
            payload = {
                "message_id": message_id,
                "text": text,
                **kwargs
            }
            
            async with self.session.post(url, json=payload, headers=headers) as response:
                return await response.json()
        except Exception as e:
            print(f"Error editing message: {e}")
            return {}
    
    async def delete_message(self, message_id: str) -> Dict[str, Any]:
        """
        Delete a message
        
        Args:
            message_id: ID of the message to delete
            
        Returns:
            Response from the API
        """
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        try:
            url = f"{self.base_url}/deleteMessage"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.token}"
            }
            payload = {
                "message_id": message_id
            }
            
            async with self.session.post(url, json=payload, headers=headers) as response:
                return await response.json()
        except Exception as e:
            print(f"Error deleting message: {e}")
            return {}