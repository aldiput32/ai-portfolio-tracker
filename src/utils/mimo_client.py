"""
Xiaomi MiMo V2.5 API Client
"""

import requests
from typing import Optional, Dict, Any

class MiMoClient:
    """Client for Xiaomi MiMo V2.5 API"""
    
    BASE_URL = "https://api.xiaomimimo.com/v1"
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    async def analyze(self, prompt: str, context: str = "", system: str = None) -> str:
        """Send analysis request to MiMo V2.5"""
        messages = []
        
        if system:
            messages.append({"role": "system", "content": system})
        else:
            messages.append({"role": "system", "content": "You are an expert analyst. Provide detailed, actionable insights."})
        
        if context:
            messages.append({"role": "user", "content": f"Context:\n{context}\n\nTask: {prompt}"})
        else:
            messages.append({"role": "user", "content": prompt})
        
        payload = {
            "model": "mimo-v2.5-pro",
            "messages": messages,
            "temperature": 0.3,
            "max_tokens": 2000
        }
        
        response = requests.post(
            f"{self.BASE_URL}/chat/completions",
            headers=self.headers,
            json=payload,
            timeout=60
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
