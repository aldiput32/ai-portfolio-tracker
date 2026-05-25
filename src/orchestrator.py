"""
Orchestrator Agent - Coordinates multi-agent workflow
"""

import asyncio
from typing import Dict, List, Any, Optional
from pathlib import Path

from src.agents.portfolio_aggregator import PortfolioAggregatorAgent
from src.agents.market_analyzer import MarketAnalyzerAgent
from src.agents.risk_assessor import RiskAssessorAgent
from src.agents.rebalancer import RebalancerAgent
from src.agents.alert_system import AlertSystemAgent
from src.utils.mimo_client import MiMoClient

class Orchestrator:
    """Main orchestrator that coordinates all specialized agents"""
    
    def __init__(self, api_key: str, config: Dict[str, Any]):
        self.client = MiMoClient(api_key)
        self.config = config
        
        # Initialize all agents
        self.portfolio_aggregator_agent = PortfolioAggregatorAgent(api_key)
        self.market_analyzer_agent = MarketAnalyzerAgent(api_key)
        self.risk_assessor_agent = RiskAssessorAgent(api_key)
        self.rebalancer_agent = RebalancerAgent(api_key)
        self.alert_system_agent = AlertSystemAgent(api_key)
    
    async def process_file(self, file_path: Path) -> Dict[str, Any]:
        """Process a single file"""
        content = file_path.read_text(errors="ignore")
        context = {"content": content, "path": str(file_path), "type": "file"}
        return await self._run_agents(context)
    
    async def process_directory(self, dir_path: Path) -> Dict[str, Any]:
        """Process all files in a directory"""
        results = []
        for file_path in dir_path.rglob("*"):
            if file_path.is_file() and file_path.suffix in [".py", ".js", ".ts", ".java", ".go"]:
                result = await self.process_file(file_path)
                results.append(result)
        return {"directory": str(dir_path), "files": results}
    
    async def _run_agents(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Run all agents in parallel"""
        results = {}
        
        # Execute all agents concurrently
        results['portfolio_aggregator'] = await self.portfolio_aggregator_agent.analyze(context)
            results['market_analyzer'] = await self.market_analyzer_agent.analyze(context)
            results['risk_assessor'] = await self.risk_assessor_agent.analyze(context)
            results['rebalancer'] = await self.rebalancer_agent.analyze(context)
            results['alert_system'] = await self.alert_system_agent.analyze(context)
        
        # Synthesize results
        results["synthesis"] = await self._synthesize(results)
        return results
    
    async def _synthesize(self, results: Dict[str, Any]) -> str:
        """Synthesize all agent results into final output"""
        prompt = f"Synthesize these analysis results into actionable insights: {results}"
        return await self.client.analyze(prompt)
    
    def format_results(self, results: Dict[str, Any], format: str) -> str:
        """Format results for output"""
        if format == "json":
            import json
            return json.dumps(results, indent=2, default=str)
        elif format == "markdown":
            return self._to_markdown(results)
        else:
            return self._to_text(results)
    
    def _to_text(self, results: Dict[str, Any]) -> str:
        lines = ["=" * 60, f"Analysis Report", "=" * 60, ""]
        for key, value in results.items():
            if key != "synthesis":
                lines.append(f"{key}:")
                lines.append(f"  {str(value)[:200]}")
                lines.append("")
        if "synthesis" in results:
            lines.append("Summary:")
            lines.append(results["synthesis"])
        return "\n".join(lines)
    
    def _to_markdown(self, results: Dict[str, Any]) -> str:
        md = ["# Analysis Report", ""]
        for key, value in results.items():
            if key != "synthesis":
                md.append(f"## {key.title()}")
                md.append(f"```\n{str(value)[:500]}\n```")
                md.append("")
        if "synthesis" in results:
            md.append("## Summary")
            md.append(results["synthesis"])
        return "\n".join(md)
