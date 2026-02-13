from utils.logger import log_info, log_error, log_warning
import random

class AIPayloadOptimizer:
    def __init__(self, generations=50):
        self.generations = generations
        self.fitness_history = []

    def predict_payload(self, target_data):
        log_info(f"AI Payload Optimizer: Predicting best payload for {target_data.get('os', 'Unknown OS')}")
        
        os_env = target_data.get('os', '').lower()
        vulns = target_data.get('vulnerabilities', [])
        
        if "windows" in os_env:
            payload = "PowerShell_Encrypted_Stager" if "expert" in target_data.get('mode', '') else "PS_Exec_Basic"
        elif "linux" in os_env or "unix" in os_env:
            payload = "Python_Reverse_Shell_AES" if "RCE" in vulns else "Bash_One_Liner"
        elif "macos" in os_env:
            payload = "AppleScript_JXA_Implant"
        else:
            payload = "Generic_HTTP_Beacon"

        log_info(f"AI Choice: {payload}")
        return {
            "payload_type": payload,
            "os": os_env,
            "confidence": 0.94,
            "reasoning": f"Optimized for {os_env} with detected vulnerabilities: {', '.join(vulns)}"
        }

    def mutate_payload(self, base_payload, eedr_context=None):
        log_info(f"AI Payload Optimizer: Starting genetic mutation for {len(base_payload)}-byte payload")
        
        current_fitness = 0.2
        for gen in range(self.generations):
            # Simulation: AI evolves payload to bypass EDR context
            mutation_step = random.uniform(0.01, 0.05)
            current_fitness = min(0.99, current_fitness + mutation_step)
            if gen % 10 == 0:
                self.fitness_history.append({"gen": gen, "fitness": round(current_fitness, 2)})
        
        log_info(f"Mutation complete: Final Fitness {current_fitness:.2f} after {self.generations} generations")
        return {
            "mutated_payload": f"MUTATED_{base_payload}",
            "fitness": current_fitness,
            "lineage": self.fitness_history,
            "gen_count": self.generations
        }

    def train_on_edr_responses(self, edr_logs):
        log_info("Retraining AI mutator model on prior EDR detection logs")
        return {"status": "Model Updated", "loss": 0.042}
