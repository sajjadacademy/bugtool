import random
from utils.logger import log_info

class GrowthSimulator:
    """Simulates the autonomous expansion of the research mesh through discovery of authorized nodes."""
    
    def __init__(self):
        self.mesh_size = random.randint(5, 15)

    def simulate_expansion(self):
        """Simulates discovering new authorized nodes on the internal network."""
        log_info("Growth: AI scanning for authorized internal nodes to join the mesh...")
        
        # Simulation: 25% chance to find a new node
        if random.random() < 0.25:
            new_nodes = random.randint(1, 3)
            self.mesh_size += new_nodes
            log_info(f"Growth: Discovered {new_nodes} new authorized nodes. Mesh size: {self.mesh_size}")
            return new_nodes
        
        log_info(f"Growth: No new nodes found. Mesh stable at {self.mesh_size}.")
        return 0

    def get_growth_report(self):
        return {
            "mesh_size": self.mesh_size,
            "scaling_mode": "Autonomous Swarm",
            "coverage": f"{random.randint(60, 95)}% of target segment"
        }

