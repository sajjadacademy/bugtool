import asyncio
from utils.logger import log_info, log_error, log_warning
from utils.helpers import get_domain_from_url

class RecursiveOrchestrator:
    def __init__(self, main_func, args):
        self.main_func = main_func
        self.args = args
        self.visited_targets = set()
        self.target_queue = asyncio.Queue()

    async def add_target(self, url):
        if url not in self.visited_targets:
            log_info(f"Recursive: Adding new target to queue: {url}")
            await self.target_queue.put(url)

    async def run(self, initial_url):
        await self.add_target(initial_url)
        
        while not self.target_queue.empty():
            current_url = await self.target_queue.get()
            if current_url in self.visited_targets:
                self.target_queue.task_done()
                continue
            
            log_info(f"\n{'='*60}\nRECURSIVE SIEGE: Targeting {current_url}\n{'='*60}")
            self.visited_targets.add(current_url)
            
            try:
                # Run the main exploitation flow for this target
                # We expect main_func to be the async main_execution loop
                subdomains = await self.main_func(current_url, self.args)
                
                if self.args.recursive and subdomains:
                    for sub in subdomains:
                        # Construct URL for subdomain (assuming http for now, or mirroring original)
                        scheme = "https" if current_url.startswith("https") else "http"
                        sub_url = f"{scheme}://{sub}"
                        await self.add_target(sub_url)
                        
            except Exception as e:
                log_error(f"Recursive Siege on {current_url} failed: {e}")
            
            self.target_queue.task_done()
            log_info(f"Recursive: Completed target {current_url}. Queue size: {self.target_queue.qsize()}")

        log_info(f"Recursive Siege Completed. Total targets processed: {len(self.visited_targets)}")
