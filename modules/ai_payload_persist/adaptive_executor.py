from utils.logger import log_info, log_error

class AdaptiveExecutor:
    def __init__(self, reporter):
        self.reporter = reporter

    def adjust_plan(self, target_url, observations):
        log_info(f"Adaptive Executor: Analyzing feedback for {target_url}...")
        
        # Simulated logic: if we see 403 Forbidden, we might try a different WAF bypass
        adjustments = []
        if any("403" in str(obs) for obs in observations):
            adjustments.append("Switching to X-Forwarded-For WAF Bypass")
        if any("timeout" in str(obs).lower() for obs in observations):
            adjustments.append("Increasing request delay (Stealth Mode)")
            
        if adjustments:
            log_info(f"Plan Updated: {', '.join(adjustments)}")
            self.reporter.add_finding("adaptive_adjustment", {
                "target": target_url,
                "changes": adjustments,
                "trigger": "Target Response Feedback"
            })
            return True
        return False
