import random
from utils.logger import log_info, log_error, log_warning

class InternalScanner:
    def __init__(self, pivot_script, internal_cidr):
        self.pivot_script = pivot_script # Simulation: just assume access via pivot
        self.internal_cidr = internal_cidr

    def generate_scan_cmd(self, type="ping"):
        # Commands to run on the compromised host to find others
        if type == "ping":
            # Simple ping sweep one-liner
            return f"for i in {{1..254}}; do ping -c 1 {self.internal_cidr.rsplit('.', 1)[0]}.$i | grep 'ttl'; done"
        elif type == "arp":
            return "arp -a"
        elif type == "nmap":
            # If static nmap is uploaded
            return f"./nmap -sn {self.internal_cidr}"
        elif type == "masscan":
             return f"./masscan -p1-10000 {self.internal_cidr} --rate=1000"
        return ""

    def simulate_scan_results(self):
        # Generate fake internal hosts for report
        base_ip = self.internal_cidr.rsplit('.', 1)[0]
        hosts = []
        
        # Always find a gateway and a few randoms
        hosts.append({'ip': f"{base_ip}.1", 'name': 'Gateway', 'ports': [80, 443, 53]})
        hosts.append({'ip': f"{base_ip}.10", 'name': 'Domain Controller', 'ports': [53, 88, 135, 139, 445, 389, 636]})
        hosts.append({'ip': f"{base_ip}.25", 'name': 'File Server', 'ports': [139, 445, 2049]})
        
        # Random extra
        if random.random() > 0.5:
             hosts.append({'ip': f"{base_ip}.100", 'name': 'Dev Workstation', 'ports': [22, 3389]})
             
        return hosts
