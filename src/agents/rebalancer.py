"""
Rebalancer Agent - Optimal allocation suggestions based on risk tolerance
"""

from src.utils.mimo_client import MiMoClient

class RebalancerAgent:
    """Agent responsible for optimal allocation suggestions based on risk tolerance"""
    
    def __init__(self, api_key: str):
        self.client = MiMoClient(api_key)
        self.name = "Rebalancer"
    
    async def analyze(self, context: dict) -> dict:
        """Analyze input and return findings"""
        content = context.get("content", "")
        
        prompt = f"""Analyze the following for optimal allocation suggestions based on risk tolerance:
        
{content}

Provide:
1. Key findings
2. Issues or opportunities
3. Recommendations
4. Priority level (high/medium/low)
"""
        
        response = await self.client.analyze(prompt)
        
        return {
            "agent": self.name,
            "analysis": response,
            "status": "complete"
        }
