
import asyncio
import json
import sys
import os

# Add EPTool to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.orchestration.swarm_launcher import SwarmLauncher
from utils.reporter import Reporter

async def test_swarm():
    reporter = Reporter("reports/test_swarm")
    # SwarmLauncher expects target_url and reporter
    swarm = SwarmLauncher("http://test.lab", reporter)
    
    print(f"Loaded {len(swarm.techniques.get('categories', {}))} categories.")
    
    results = await swarm.run_swarm(parallel_limit=10)
    print(f"Executed {len(results)} techniques.")
    
    # Check if findings were added
    finding_count = len(reporter.findings)
    print(f"Reporter findings count: {finding_count}")
    
    if finding_count > 0:
        print("PASS: Findings added to reporter.")
    else:
        print("FAIL: No findings added.")

if __name__ == "__main__":
    asyncio.run(test_swarm())
