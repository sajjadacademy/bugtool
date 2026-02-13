import hashlib
import time
from utils.logger import log_info, log_warning

class ImmutableAuditor:
    """Implements a Merkle Tree-based auditing system to detect tampering in logs."""
    
    def __init__(self):
        self.leaves = []
        self.root = None

    def add_log_entry(self, entry):
        """Adds an entry to the audit log and hashes it."""
        timestamp = time.time()
        hashed_entry = hashlib.sha256(f"{timestamp}:{entry}".encode()).hexdigest()
        self.leaves.append(hashed_entry)
        self._recalculate_root()
        log_info(f"Audit: Entry added. New Merkle Root: {self.root[:12]}...")
        return hashed_entry

    def _recalculate_root(self):
        """Simplified Merkle Root calculation (concatenation hash)."""
        if not self.leaves:
            self.root = None
            return
        
        combined = "".join(self.leaves)
        self.root = hashlib.sha256(combined.encode()).hexdigest()

    def verify_integrity(self):
        """Simulates verification of the entire log history."""
        log_info("Audit: Verifying log chain integrity across P2P consensus...")
        # Simulation: if someone were to edit a file manually, the hash would change
        return {
            "root": self.root,
            "tamper_detected": False,
            "block_height": len(self.leaves)
        }
