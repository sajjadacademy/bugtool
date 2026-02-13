import random
from utils.logger import log_info

class SwarmCoordinator:
    """Manages AI-driven task allocation and resource balancing in the decentralized swarm."""
    
    def __init__(self, node_id):
        self.node_id = node_id
        self.tasks = []

    def allocate_task(self, target, complexity):
        """Splits a scan/attack task into sub-tasks for distribution across peers."""
        log_info(f"Swarm: Node {self.node_id} analyzing task for {target} (Complexity: {complexity})...")
        
        # Simulation: split into 3 sub-tasks
        sub_tasks = [
            {"id": f"sub-{random.randint(100, 999)}", "type": "recon", "weight": 0.3},
            {"id": f"sub-{random.randint(100, 999)}", "type": "exploit", "weight": 0.5},
            {"id": f"sub-{random.randint(100, 999)}", "type": "cleanup", "weight": 0.2}
        ]
        
        log_info(f"Swarm: Task split into {len(sub_tasks)} sub-tasks for distribution.")
        return sub_tasks

    def balance_resources(self, mesh_load):
        """Adjusts node priority based on global network congestion/load."""
        log_info("Swarm: Computing dynamic resource allocation based on mesh load...")
        new_priority = "Normal" if mesh_load < 0.7 else "Stealthy-Low"
        log_info(f"Swarm: Resource priority adjusted to: {new_priority}")
        return new_priority



