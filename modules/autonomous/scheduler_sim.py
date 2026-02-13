import asyncio
from utils.logger import log_info

class SchedulerSim:
    def __init__(self, interval=3600):
        self.interval = interval
        self.active = False

    async def start_background_loop(self, task_func):
        log_info(f"Scheduler: Starting 24/7 background operation (Interval: {self.interval}s)")
        self.active = True
        while self.active:
            log_info("Scheduler: Triggering scheduled attack cycle...")
            await task_func()
            log_info(f"Scheduler: Cycle complete. Sleeping for {self.interval}s...")
            await asyncio.sleep(self.interval)

    def stop(self):
        self.active = False
        log_info("Scheduler: Stopping background loop.")
