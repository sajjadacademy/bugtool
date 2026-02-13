import random
from utils.logger import log_info

class P2PNode:
    """Manages decentralized discovery and connectivity between nodes without a central C2."""
    
    def __init__(self, node_id=None):
        self.node_id = node_id or f"node-{random.randint(1000, 9999)}"
        self.peers = []
        self.active = True

    def discover_peers(self):
        """Simulates discovering other nodes on the network via DHT/Gossip."""
        log_info(f"P2P: Node {self.node_id} initiating neighbor discovery...")
        # Simulation: discover random internal IPs as peers
        simulated_peers = [f"192.168.1.{random.randint(2, 254)}" for _ in range(3)]
        self.peers.extend(simulated_peers)
        log_info(f"P2P: Discovered peers: {', '.join(self.peers)}")
        return self.peers

    def sync_state(self, peer):
        """Simulates recursive state synchronization across nodes."""
        log_info(f"P2P: Syncing scan results and node status with {peer}...")
        return {"status": "synced", "integrity": "verified"}

    def heartbeat(self):
        """Checks if the node should remain active or fail-over."""
        if self.active:
            return True
        log_warning(f"P2P: Node {self.node_id} heart-beat failure detected!")
        return False
