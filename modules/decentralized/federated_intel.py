from utils.logger import log_info

class FederatedIntel:
    """Implements Federated Learning (FL) logic for decentralized intelligence sharing."""
    
    def __init__(self, node_id):
        self.node_id = node_id
        self.local_model_weights = {"accuracy": 0.85, "vuln_prediction_rate": 0.92}

    def compute_local_gradients(self, scan_results):
        """Analyses local results and generates model updates (gradients)."""
        log_info(f"Intel: Node {self.node_id} computing federated gradients from scan results...")
        # Simulation: slightly improve local accuracy based on "data"
        self.local_model_weights["accuracy"] += 0.01 
        return {"grad_id": f"grad_{self.node_id}", "delta": 0.01}

    def aggregate_global_model(self, gradient_list):
        """Simulates the aggregation of updates from all peers in the mesh."""
        log_info(f"Intel: Aggregating gradients from {len(gradient_list)} nodes into global model...")
        return {"global_accuracy": 0.96, "status": "Evolution synchronized"}

    def get_training_report(self):
        return {
            "status": "Federated Training Active",
            "local_confidence": f"{self.local_model_weights['accuracy']*100:.2f}%",
            "decentralized_learning": "Enabled"
        }
