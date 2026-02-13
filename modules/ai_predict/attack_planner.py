from utils.logger import log_info, log_error, log_warning

class AttackPlanner:
    def __init__(self):
        pass

    def create_exploit_sequence(self, predictions, exploits):
        log_info("Attack Planner: Generating optimal exploitation sequence based on AI scoring")
        
        sequence = []
        for exploit in exploits:
            sequence.append({
                "step": f"Execute {exploit['name']}",
                "goal": f"Achieve {exploit['type']}",
                "priority": "Critical" if exploit['impact'] == "High" else "Medium"
            })
            
        return sequence
