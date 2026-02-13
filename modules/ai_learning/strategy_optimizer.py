from utils.logger import log_info

class StrategyOptimizer:
    def __init__(self, reporter):
        self.reporter = reporter

    def optimize_sequence(self, target_url, observations):
        log_info(f"AI Strategy Optimizer: Refining attack sequence for {target_url}...")
        
        # Simulated optimization: if we see frequent WAF blocks, prioritize stealthier tunnels
        priorities = ["Recon", "VulnScan"]
        if any("WAF" in str(obs) for obs in observations):
            priorities.insert(0, "Stealth Proxy")
            priorities.append("DNS Tunneling")
            log_info("Optimization: Prioritizing Stealth & DNS Tunneling due to WAF detection.")
        else:
            priorities.append("Direct Exploitation")
            
        self.reporter.add_finding("strategy_optimization", {
            "target": target_url,
            "new_priority_list": priorities,
            "reason": "Adaptive learning from target environment"
        })
        return priorities

    def recognize_attack_patterns(self, global_history):
        log_info("AI Pattern Recognition: Analyzing recurring vulnerabilities across systems...")
        # Simulate pattern detection
        common_vuln = "SQL Injection (Apache 2.4)"
        log_info(f"Pattern detected: {common_vuln} is effective across multiple targets.")
        return {"most_effective_vector": common_vuln, "count": 12}
