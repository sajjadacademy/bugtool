import aiohttp
import asyncio
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from utils.logger import log_info, log_error, log_warning

class Crawler:
    def __init__(self, start_url, depth=2, max_urls=50):
        self.start_url = start_url
        self.depth = depth
        self.max_urls = max_urls
        self.visited = set()
        self.found_links = set()
        self.forms = []
        self.domain = urlparse(start_url).netloc

    async def fetch(self, session, url):
        try:
            async with session.get(url, timeout=10, allow_redirects=True) as response:
                if response.status == 200 and 'text/html' in response.headers.get('Content-Type', ''):
                    return await response.text()
        except:
            return None
        return None

    async def crawl_page(self, session, url, current_depth):
        if current_depth > self.depth or len(self.visited) >= self.max_urls:
            return

        if url in self.visited:
            return

        self.visited.add(url)
        # log_info(f"Crawling: {url}") # Verbose

        html = await self.fetch(session, url)
        if not html:
            return

        soup = BeautifulSoup(html, 'lxml')

        # Extract links
        for link in soup.find_all('a', href=True):
            href = link['href']
            full_url = urljoin(url, href)
            parsed_url = urlparse(full_url)

            if parsed_url.netloc == self.domain: # Only internal links
                # Remove fragment
                full_url = full_url.split('#')[0]
                if full_url not in self.found_links:
                    self.found_links.add(full_url)
                    await self.crawl_page(session, full_url, current_depth + 1)

        # Extract forms
        for form in soup.find_all('form'):
            action = form.get('action')
            method = form.get('method', 'get').lower()
            inputs = []
            for input_tag in form.find_all('input'):
                input_name = input_tag.get('name')
                if input_name:
                    inputs.append({'name': input_name, 'type': input_tag.get('type', 'text')})
            
            self.forms.append({
                'action': urljoin(url, action) if action else url,
                'method': method,
                'inputs': inputs,
                'source_url': url
            })

    async def run(self):
        log_info(f"Starting crawl on {self.start_url} (Depth: {self.depth})...")
        async with aiohttp.ClientSession() as session:
            await self.crawl_page(session, self.start_url, 0)
        
        log_info(f"Crawl finished. Found {len(self.found_links)} internal links and {len(self.forms)} forms.")
        return {
            'links': list(self.found_links),
            'forms': self.forms
        }
