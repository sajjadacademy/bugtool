import socket
from utils.logger import log_info, log_error

class IPResolver:
    def __init__(self, target):
        self.target = target

    def resolve(self):
        """
        Resolves the target domain to IP addresses.
        """
        results = {}
        log_info(f"Resolving IP for {self.target}...")
        
        try:
            # IPv4
            ipv4 = socket.gethostbyname(self.target)
            results['ipv4'] = ipv4
            log_info(f"IPv4: {ipv4}")
        except socket.gaierror:
            log_error(f"Could not resolve IPv4 for {self.target}")
            results['ipv4'] = None

        try:
            # IPv6 (if available) - simplify for now, maybe just getaddrinfo
            addr_info = socket.getaddrinfo(self.target, None, socket.AF_INET6)
            ipv6_list = list(set([info[4][0] for info in addr_info]))
            if ipv6_list:
                results['ipv6'] = ipv6_list
                log_info(f"IPv6: {ipv6_list}")
            else:
                results['ipv6'] = []
        except socket.gaierror:
             results['ipv6'] = []

        return results
