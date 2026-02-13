from utils.logger import log_info

class TargetSelector:
    def __init__(self, reporter):
        self.reporter = reporter

    def get_next_target(self, discoveries):
        log_info("Target Selector: Analyzing discoveries for highest vulnerability score...")
        if discoveries:
            return discoveries[0]
        return None

    def prioritize_targets(self, targets):
        log_info(f"Target Selector: Prioritizing {len(targets)} targets based on AI predictive score.")
        return sorted(targets, key=lambda x: x.get('score', 0), reverse=True)
