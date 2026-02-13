import threading
import concurrent.futures
from utils.logger import log_info, log_error, log_warning

class MultiTargetRunner:
    def __init__(self, targets, max_workers=5):
        self.targets = targets
        self.max_workers = max_workers

    def run_exploit(self, exploit_func, *args, **kwargs):
        log_info(f"Multi-Target: Launching parallel execution on {len(self.targets)} targets (Workers: {self.max_workers})")
        
        results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_target = {executor.submit(exploit_func, target, *args, **kwargs): target for target in self.targets}
            
            for future in concurrent.futures.as_completed(future_to_target):
                target = future_to_target[future]
                try:
                    data = future.result()
                    results[target] = data
                    log_info(f"Multi-Target: Attack on {target} completed successfully")
                except Exception as e:
                    log_error(f"Multi-Target: Attack on {target} generated an exception: {e}")
                    results[target] = {"error": str(e)}
                    
        return results
