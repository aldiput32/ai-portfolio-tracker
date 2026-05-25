"""
Portfolio Aggregator Agent - Collects balances across 50+ exchanges and 20+ blockchains
"""

from src.utils.mimo_client import MiMoClient

class PortfolioAggregatorAgent:
    """Agent responsible for collects balances across 50+ exchanges and 20+ blockchains"""
    
    def __init__(self, api_key: str):
        self.client = MiMoClient(api_key)
        self.name = "Portfolio Aggregator"
    
    async def analyze(self, context: dict) -> dict:
        """Analyze input and return findings"""
        content = context.get("content", "")
        
        prompt = f"""Analyze the following for collects balances across 50+ exchanges and 20+ blockchains:
        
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
