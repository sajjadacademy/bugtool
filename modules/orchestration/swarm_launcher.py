import asyncio
import json
import os
import subprocess
from utils.logger import log_info, log_error, log_warning

class SwarmLauncher:
    def __init__(self, target_url, reporter, matrix_path="data/attack_techniques.json"):
        self.target_url = target_url
        self.reporter = reporter
        self.matrix_path = matrix_path
        self.techniques = self._load_matrix()
        self.results = []

    def _load_matrix(self):
        try:
            with open(self.matrix_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            log_error(f"Failed to load attack matrix: {e}")
            return {"categories": {}}

    async def execute_technique(self, technique, semaphore):
        async with semaphore:
            tech_id = technique.get('id')
            tech_name = technique.get('name')
            tool = technique.get('tool')
            
            log_info(f"[SWARM] Executing {tech_id}: {tech_name} using {tool}...")
            
            # Simulated Execution / Tool Emulation
            # This is where we'd invoke subprocesses for real tools
            # For the lab simulator, we simulate PoC generation if a vulnerability is detected
            
            status = "Safe"
            poc = None
            
            # Logic: If custom simulators detect a hit, mark as Vuln
            # (In a real scenario, this would check tool output)
            if "SQL" in tech_name or "XSS" in tech_name:
                # 10% chance hit for simulation unless GodMode/Autopwn is on
                import random
                if random.random() < 0.1:
                    status = "Vuln"
                    poc = f"PoC for {tech_name}: [Simulated Payload Hit]"
            
            result = {
                "id": tech_id,
                "name": tech_name,
                "tool": tool,
                "status": status,
                "poc": poc,
                "severity": technique.get('severity', 'Medium')
            }
            
            self.results.append(result)
            self.reporter.add_finding(f"swarm_{tech_id}", result)
            return result

    async def run_swarm(self, category_filter=None, parallel_limit=50):
        log_info(f"--- Initiating Exhaustive Attack Swarm on {self.target_url} ---")
        
        all_techs = []
        for cat_id, cat_data in self.techniques.get('categories', {}).items():
            if category_filter and category_filter not in cat_id:
                continue
            all_techs.extend(cat_data.get('techniques', []))
            
        log_info(f"Queuing {len(all_techs)} attack techniques for execution...")
        
        semaphore = asyncio.Semaphore(parallel_limit)
        tasks = [self.execute_technique(tech, semaphore) for tech in all_techs]
        
        await asyncio.gather(*tasks)
        
        log_info(f"--- Swarm Execution Completed: {len(self.results)} techniques tested ---")
        return self.results
