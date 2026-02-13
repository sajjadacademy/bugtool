import aiohttp
import asyncio
from urllib.parse import urljoin, urlparse, parse_qs, urlencode
from utils.logger import log_info, log_error, log_warning

class XSSScanner:
    def __init__(self, target_url, forms, payloads_file, threads=10):
        self.target_url = target_url
        self.forms = forms
        self.payloads_file = payloads_file
        self.threads = threads
        self.vulnerabilities = []

    async def check_xss(self, session, form, payload):
        target = form['action']
        method = form['method']
        inputs = form.get('inputs', [])
        
        data = {}
        for inp in inputs:
             if inp.get('type') in ['text', 'search', 'password']:
                data[inp['name']] = payload
             else:
                data[inp['name']] = 'test'

        try:
            if method == 'post':
                async with session.post(target, data=data) as response:
                    text = await response.text()
            else:
                async with session.get(target, params=data) as response:
                    text = await response.text()
            
            if payload in text:
                return {
                    'type': 'Reflected XSS',
                    'url': target,
                    'payload': payload,
                    'indicator': 'Payload reflected in response'
                }
        except:
            pass
        return None

    async def run(self):
        log_info(f"Starting XSS scan on {len(self.forms)} forms...")
        
        try:
            with open(self.payloads_file, 'r') as f:
                payloads = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            log_error(f"Payload file not found: {self.payloads_file}")
            return []

        tasks = []
        semaphore = asyncio.Semaphore(self.threads)

        async def sem_check(session, form, payload):
            async with semaphore:
                return await self.check_xss(session, form, payload)

        async with aiohttp.ClientSession() as session:
            for form in self.forms:
                for payload in payloads:
                    tasks.append(sem_check(session, form, payload))
            
            results = await asyncio.gather(*tasks)

        for res in results:
            if res:
                self.vulnerabilities.append(res)
                log_info(f"Possible XSS found: {res['url']} with payload {res['payload']}")

        return self.vulnerabilities
