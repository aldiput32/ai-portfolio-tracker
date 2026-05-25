#!/usr/bin/env python3
"""
AI Portfolio Tracker - Intelligent crypto & stock portfolio tracker with AI-powered market analysis and risk assessment

Powered by Xiaomi MiMo V2.5 Pro
"""

import os
import sys
import json
import argparse
import asyncio
from pathlib import Path
from typing import Dict, List, Any

from src.orchestrator import Orchestrator
from src.utils.config import load_config
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Intelligent crypto & stock portfolio tracker with AI-powered market analysis and risk assessment")
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument("--output", "-o", help="Output file path")
    parser.add_argument("--format", "-f", choices=["json", "text", "markdown"], default="text")
    parser.add_argument("--config", "-c", default="config.yaml", help="Config file path")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    args = parser.parse_args()

    # Load configuration
    config = load_config(args.config)
    
    # Validate API key
    api_key = config.get("mimo_api_key") or os.getenv("MIMO_API_KEY")
    if not api_key:
        logger.error("MIMO_API_KEY not set. Configure in .env or config.yaml")
        sys.exit(1)

    # Initialize orchestrator
    orchestrator = Orchestrator(api_key, config)

    # Process input
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error(f"Input path does not exist: {input_path}")
        sys.exit(1)

    logger.info(f"Starting analysis of {input_path}")
    
    # Run analysis
    if input_path.is_file():
        results = asyncio.run(orchestrator.process_file(input_path))
    else:
        results = asyncio.run(orchestrator.process_directory(input_path))

    # Format output
    report = orchestrator.format_results(results, args.format)

    # Output
    if args.output:
        Path(args.output).write_text(report)
        logger.info(f"Report saved to {args.output}")
    else:
        print(report)

    logger.info("Analysis complete!")

if __name__ == "__main__":
    main()
