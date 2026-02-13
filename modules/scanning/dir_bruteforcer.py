import aiohttp
import asyncio
from utils.logger import log_info, log_error, log_warning

class DirectoryBruteforcer:
    def __init__(self, target, wordlist, threads=20, extensions=None):
        self.target = target
        self.wordlist = wordlist
        self.threads = threads
        self.extensions = extensions if extensions else []
        self.results = []

    async def check_url(self, session, url):
        """
        Checks a single URL for existence.
        """
        try:
            async with session.get(url, allow_redirects=False, timeout=5) as response:
                if response.status in [200, 204, 301, 302, 307, 401, 403]:
                    return (url, response.status)
        except:
            pass
        return None

    async def run_async_scan(self):
        """
        Runs the async directory brute force.
        """
        log_info(f"Starting directory bruteforce on {self.target}...")

        if not self.target.startswith("http"):
            base_url = f"http://{self.target}"
        else:
            base_url = self.target.rstrip("/")

        try:
            with open(self.wordlist, 'r') as f:
                paths = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
             log_error(f"Wordlist file not found: {self.wordlist}")
             return []

        # Generate full list of URLs
        urls = []
        for path in paths:
            urls.append(f"{base_url}/{path}")
            for ext in self.extensions:
                urls.append(f"{base_url}/{path}.{ext}")

        log_info(f"Generated {len(urls)} URLs to check.")

        tasks = []
        semaphore = asyncio.Semaphore(self.threads)

        async def sem_check(session, url):
            async with semaphore:
                return await self.check_url(session, url)

        async with aiohttp.ClientSession() as session:
            for url in urls:
                tasks.append(sem_check(session, url))
            
            responses = await asyncio.gather(*tasks)

        for res in responses:
            if res:
                self.results.append({"url": res[0], "status": res[1]})
                log_info(f"Found: {res[0]} (Status: {res[1]})")

        return self.results

    async def run(self):
        """
        Main entry point.
        """
        results = await self.run_async_scan()
        return results
