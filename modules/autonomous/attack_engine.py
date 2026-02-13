import asyncio
from utils.logger import log_info, log_error, log_warning
from modules.ai_learning import SelfLearningEngine

class AutonomousAttackEngine:
    def __init__(self, reporter, mode="expert"):
        self.reporter = reporter
        self.mode = mode
        self.learning_engine = SelfLearningEngine()
        self.running = False

    async def run_cycle(self, target_url, run_phase_func):
        log_info(f"=== Phase 24: Autonomous Attack Cycle Started for {target_url} ===")
        self.running = True
        
        # 1. Target Intelligence & Selection
        log_info("Autonomous: Selecting optimal attack vectors...")
        
        # 2. Sequential Execution (Phase 1 to 23 integration)
        phases_to_run = ["1", "2", "3", "17", "19", "21", "22", "23"]
        
        for phase in phases_to_run:
            if not self.running:
                break
            log_info(f"Autonomous: Triggering Phase {phase}...")
            try:
                await run_phase_func(phase)
            except Exception as e:
                log_error(f"Autonomous: Phase {phase} failed: {e}. AI recommending pivot...")
                # Adaptive logic: if phase fails, learning engine records it
                self.learning_engine.train_on_attack({
                    "os": "Unknown",
                    "vulnerabilities": [],
                    "success": False,
                    "exploit_used": phase
                })
        
        log_info("=== Phase 24: Autonomous Attack Cycle Completed ===")
        self.running = False

    def stop(self):
        self.running = False
        log_info("Autonomous Attack Engine stopping...")
