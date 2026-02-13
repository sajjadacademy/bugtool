import random
from utils.logger import log_info

class ClusterManager:
    """Dynamically organizes swarm nodes into specialized clusters for targeted efficiency."""
    
    def __init__(self):
        self.clusters = {
            "Cloud-Node-Alpha": ["10.0.0.5", "10.0.0.8"],
            "IoT-Sentinel-Beta": ["192.168.1.10", "192.168.1.12"],
            "GodMode-Core": ["master-01"]
        }

    def assign_to_cluster(self, node_id, target_type):
        """Determines the best cluster for a node based on the current target."""
        log_info(f"Clusters: AI analyzing target type '{target_type}' for node {node_id} assignment...")
        
        target_cluster = "GodMode-Core"
        if "cloud" in target_type.lower():
            target_cluster = "Cloud-Node-Alpha"
        elif "iot" in target_type.lower():
            target_cluster = "IoT-Sentinel-Beta"
            
        log_info(f"Clusters: Node {node_id} assigned to specialized cluster: {target_cluster}")
        return target_cluster

    def get_cluster_report(self):
        return {
            "active_clusters": len(self.clusters),
            "primary_cluster": "GodMode-Core",
            "topology": "Self-Healing Distributed"
        }

