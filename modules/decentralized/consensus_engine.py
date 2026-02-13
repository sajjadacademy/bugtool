from utils.logger import log_info

class ConsensusEngine:
    """Distributed voting mechanism for reaching network-wide agreement on findings."""
    
    def __init__(self, node_id):
        self.node_id = node_id

    def propose_finding(self, finding_id, criticality):
        """Proposes a found vulnerability to the P2P mesh for validation."""
        log_info(f"Consensus: Node {self.node_id} proposing validation for '{finding_id}' (Level: {criticality})")
        return {"proposal_id": f"prop_{finding_id}", "node": self.node_id}

    def reach_consensus(self, votes):
        """Analyzes votes from peers and determines if a findings is 'True Positive'."""
        log_info(f"Consensus: Analyzing votes from {len(votes)} nodes...")
        # Simulation: if > 50% agree, consensus is high
        agreement = sum(1 for v in votes if v.get('agree')) / len(votes) if votes else 1.0
        
        status = "Confirmed" if agreement > 0.5 else "Rejected"
        log_info(f"Consensus: Decision reached - {status} ({agreement*100:.0f}% Agreement)")
        return status

    def get_consensus_report(self):
        return {
            "mechanism": "Byzantine Fault Tolerant (Simulated)",
            "participation": 1.0,
            "validation_engine": "Active"
        }
