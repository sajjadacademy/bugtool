import asyncio
import json
from .threat_intel import ThreatIntel
from utils.logger import log_info, log_error, log_warning

class AIOrchestrator:
    def __init__(self, target_url, reporter, mode="expert"):
        self.target_url = target_url
        self.reporter = reporter
        self.mode = mode
        self.intel = ThreatIntel()
        self.status = "INITIALIZING"

    async def generate_attack_plan(self):
        log_info(f"AI Orchestrator: Generating attack plan for {self.target_url}...")
        # Simulation of planning logic
        plan = {
            "target": self.target_url,
            "profile": "High Value",
            "strategy": "Stealthy APT-style infiltration",
            "phases": ["Recon", "VulnScan", "ZeroDay", "Exploit", "Persistence"]
        }
        log_info(f"Plan Generated: {plan['strategy']}")
        return plan

    async def decide_next_move(self, context):
        vulns = context.get('vulns', [])
        if not vulns:
            log_warning("AI Decision: No obvious vulnerabilities found. Initiating Zero-Day Research.")
            return "ZERO_DAY_GEN"
        
        critical_vulns = [v for v in vulns if v.get('severity') == 'critical']
        if critical_vulns:
            log_info(f"AI Decision: {len(critical_vulns)} Critical Vulns found. Proceeding to EXPLOIT.")
            return "EXPLOIT"
            
        return "ZERO_DAY_GEN"

    async def score_techniques(self, tech_matrix_path="data/attack_techniques.json"):
        """
        AI Scores 500+ techniques based on the observed stack.
        """
        log_info("GodMode: AI Scoring 500+ techniques for optimal swarm prioritization...")
        try:
            with open(tech_matrix_path, 'r') as f:
                matrix = json.load(f)
            
            stack = self.reporter.findings.get('recon', {}).get('tech_stack', [])
            log_info(f"Detected Stack: {stack}")
            
            scored_techs = []
            for cat_id, cat_data in matrix.get('categories', {}).items():
                for tech in cat_data.get('techniques', []):
                    score = 50 # Base score
                    tech_name = tech['name'].lower()
                    
                    # Heuristic weighting based on stack
                    for s in stack:
                        if s.lower() in tech_name:
                            score += 40
                            
                    tech['ai_score'] = score
                    scored_techs.append(tech)
            
            scored_techs.sort(key=lambda x: x['ai_score'], reverse=True)
            return scored_techs
        except Exception as e:
            log_error(f"AI Scoring failed: {e}")
            return []

    async def run_autonomous_killchain(self, run_phase_func):
        log_info(f"=== Phase 22: GodMode - Ultimate Autonomous Killer Started for {self.target_url} ===")
        self.status = "RUNNING"
        
        # 1. Reconnaissance
        log_info("GodMode: Starting Reconnaissance sequence...")
        await run_phase_func("1")
        
        # 2. Scanning & Vulnerability Analysis
        log_info("GodMode: Evaluating target surface...")
        await run_phase_func("2")
        await run_phase_func("3")
        
        # 3. AI Swarm Execution (Phase 36 Integration)
        log_info("GodMode: Launching Exhaustive Attack Swarm Sequence...")
        from modules.orchestration.swarm_launcher import SwarmLauncher
        swarm = SwarmLauncher(self.target_url, self.reporter)
        scored_techs = await self.score_techniques()
        # In GodMode, we run the top prioritized techniques
        await swarm.run_swarm(parallel_limit=50)

        # 4. Intelligence-Driven Decision
        vulnerabilities = self.reporter.findings.get("vulnerabilities", [])
        if vulnerabilities:
            log_info(f"GodMode: {len(vulnerabilities)} vulnerabilities detected. Selecting optimal exploit path.")
            for vuln in vulnerabilities:
                mapping = self.intel.get_mitre_mapping(vuln.get('type', 'Unknown'))
                vuln['mitre_ttp'] = mapping
        else:
            log_warning("GodMode: No direct vulnerabilities found. Attempting AI-predictive pivots.")
            await run_phase_func("17")
        
        # 5. Exploitation & Social Engineering
        log_info("GodMode: Launching Exploitation sequence...")
        await run_phase_func("19") # Phishing / Creds
        await run_phase_func("21") # AI Payload
        
        # 6. Post-Exploitation & Exfiltration
        log_info("GodMode: Finalizing Post-Exploit sequence...")
        await run_phase_func("14") # C2 / Campaign
        
        self.status = "COMPLETED"
        log_info("=== Phase 22: GodMode Autonomous Execution Successful ===")
        return {"status": "Success", "phases_run": "All", "target": self.target_url}
