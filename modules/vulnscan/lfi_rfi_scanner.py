import aiohttp
import asyncio
from utils.logger import log_info, log_error, log_warning

class LFIScanner:
    def __init__(self, base_url, params, payloads_file, threads=10):
        self.base_url = base_url
        self.params = params # List of URLs with params to fuzz
        self.payloads_file = payloads_file
        self.threads = threads
        self.vulnerabilities = []

    async def check_lfi(self, session, url, payload):
        # Construct URL with payload in parameter
        # Simplified: append payload to query string for now
        # Ideally, replace param values
        target = f"{url}{payload}"

        try:
            async with session.get(target) as response:
                text = await response.text()
                
                indicators = [
                    "root:x:0:0",
                    "daemon:x:1:1",
                    "[boot loader]",
                    "127.0.0.1"
                ]
                
                for indicator in indicators:
                    if indicator in text:
                        return {
                            'type': 'LFI',
                            'url': target,
                            'payload': payload,
                            'indicator': indicator
                        }
        except:
            pass
        return None

    async def run(self):
        log_info(f"Starting LFI scan on {len(self.params)} URLs...")
        
        try:
            with open(self.payloads_file, 'r') as f:
                payloads = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            log_error(f"Payload file not found: {self.payloads_file}")
            return []

        tasks = []
        semaphore = asyncio.Semaphore(self.threads)

        async def sem_check(session, url, payload):
             async with semaphore:
                return await self.check_lfi(session, url, payload)

        async with aiohttp.ClientSession() as session:
             for url in self.params:
                for payload in payloads:
                    # Very simple fuzzer: append payload. 
                    # Real impl would parse QS and replace values.
                    # For demo: assume url ends in param=
                    if '=' in url:
                         tasks.append(sem_check(session, url, payload))
            
             results = await asyncio.gather(*tasks)

        for res in results:
            if res:
                self.vulnerabilities.append(res)
                log_info(f"Possible LFI found: {res['url']} with payload {res['payload']}")

        return self.vulnerabilities
