import requests
import dns.resolver
import concurrent.futures
from utils.logger import log_info, log_error, log_warning

class SubdomainEnum:
    def __init__(self, domain, wordlist=None, threads=10):
        self.domain = domain
        self.wordlist = wordlist
        self.threads = threads
        self.subdomains = set()

    def run(self):
        """
        Runs both passive and active enumeration.
        """
        log_info(f"Starting subdomain enumeration for {self.domain}...")
        self.passive_enum()
        if self.wordlist:
            self.active_enum()
        
        return list(self.subdomains)

    def passive_enum(self):
        """
        Passive enumeration using crt.sh
        """
        log_info("Performing passive subdomain enumeration (crt.sh)...")
        try:
            url = f"https://crt.sh/?q=%.{self.domain}&output=json"
            response = requests.get(url, timeout=20)
            if response.status_code == 200:
                data = response.json()
                for entry in data:
                    name_value = entry['name_value']
                    # Handle multi-line names
                    subdomains = name_value.split('\n')
                    for sub in subdomains:
                        if "*" not in sub and sub.endswith(self.domain):
                            self.subdomains.add(sub)
                log_info(f"Passive enumeration found {len(self.subdomains)} unique subdomains.")
            else:
                log_warning(f"crt.sh returned status code {response.status_code}")
        except Exception as e:
            log_error(f"Passive enumeration failed: {e}")

    def resolve_subdomain(self, subdomain):
        """
        Helper to resolve a subdomain.
        """
        try:
            dns.resolver.resolve(subdomain, 'A')
            return subdomain
        except:
            return None

    def active_enum(self):
        """
        Active enumeration using DNS bruteforce.
        """
        log_info("Performing active subdomain enumeration (DNS bruteforce)...")
        if not self.wordlist:
            log_warning("No wordlist provided for active enumeration.")
            return

        try:
            with open(self.wordlist, 'r') as f:
                prefixes = [line.strip() for line in f if line.strip()]
            
            log_info(f"Bruteforcing {len(prefixes)} subdomains with {self.threads} threads...")
            
            potential_subdomains = [f"{prefix}.{self.domain}" for prefix in prefixes]
            
            with concurrent.futures.ThreadPoolExecutor(max_workers=self.threads) as executor:
                results = executor.map(self.resolve_subdomain, potential_subdomains)
                
            for result in results:
                if result:
                    self.subdomains.add(result)
                    # print(f"Found: {result}") # Optional verbose

            log_info(f"Total subdomains found after active scan: {len(self.subdomains)}")

        except Exception as e:
            log_error(f"Active enumeration failed: {e}")
