import random
from utils.logger import log_info

class KnowledgeMesh:
    """Implements collaborative knowledge sharing and insight confidence scoring."""
    
    def __init__(self, node_id):
        self.node_id = node_id
        self.knowledge_base = {} # Maps finding_id to confidence_score

    def share_insight(self, finding_id, local_confidence):
        """Shares a local finding's confidence with the mesh for validation."""
        log_info(f"Knowledge: Node {self.node_id} sharing insight for '{finding_id}' (Confidence: {local_confidence:.2f})")
        # Simulation: average with mesh
        global_conf = (local_confidence + random.uniform(0.7, 0.99)) / 2
        self.knowledge_base[finding_id] = global_conf
        log_info(f"Knowledge: Mesh confidence for '{finding_id}' updated to {global_conf:.2f}")
        return global_conf

    def get_knowledge_report(self):
        return {
            "insights_shared": len(self.knowledge_base),
            "top_insight": max(self.knowledge_base.keys()) if self.knowledge_base else "N/A",
            "mesh_status": "Synchronized"
        }

