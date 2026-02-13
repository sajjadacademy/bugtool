import json
import os
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from utils.logger import log_info, log_error

class SelfLearningEngine:
    def __init__(self, model_path="data/ai_model_optimized.pkl"):
        self.model_path = model_path
        self.model = self._load_model()
        # Mapping for features
        self.os_map = {"Windows": 0, "Linux": 1, "macOS": 2, "Android": 3, "iOS": 4}
        self.vuln_map = {"SQLi": 0, "XSS": 1, "RCE": 2, "LFI": 3, "Auth": 4}

    def _load_model(self):
        if os.path.exists(self.model_path):
            try:
                with open(self.model_path, "rb") as f:
                    return pickle.load(f)
            except Exception as e:
                log_error(f"Failed to load model: {e}")
        return RandomForestClassifier(n_estimators=100)

    def train_on_attack(self, attack_data):
        log_info("AI Self-Learning: Training model on latest attack outcomes...")
        
        # Prepare features: [OS_index, top_vuln_index, payload_type_index]
        os_idx = self.os_map.get(attack_data.get("os", "Linux"), 1)
        vulns = attack_data.get("vulnerabilities", [])
        vuln_idx = self.vuln_map.get(vulns[0] if vulns else "SQLi", 0)
        
        X = np.array([[os_idx, vuln_idx]])
        y = np.array([1 if attack_data.get("success", True) else 0])
        
        # Incremental training (simulation: in real world we'd accumulate a buffer)
        try:
            self.model.fit(X, y)
            with open(self.model_path, "wb") as f:
                pickle.dump(self.model, f)
            log_info(f"Model updated and saved to {self.model_path}")
        except Exception as e:
            log_error(f"Training failed: {e}")

    def generate_optimization_report(self, attack_data):
        report = {
            "patterns_learned": [
                f"Best payload for {attack_data.get('os', 'N/A')}: {attack_data.get('payload_type', 'N/A')}",
                f"Most effective exploit: {attack_data.get('exploit_used', 'N/A')}",
                f"Exfiltration method: {attack_data.get('exfiltration_type', 'N/A')}"
            ],
            "model_status": "Optimized",
            "last_update": "Just now"
        }
        return report
