from utils.logger import log_info, log_error, log_warning

class TunnelManager:
    def __init__(self, pivot_host):
        self.pivot_host = pivot_host
        self.tunnels = []

    def setup_dns_tunnel(self, domain):
        # iodine simulation
        cmd_server = f"iodined -f -c -P password -n {self.pivot_host} 10.0.0.1 {domain}"
        cmd_client = f"iodine -f -P password {domain}"
        self.tunnels.append({'type': 'DNS', 'domain': domain, 'server_cmd': cmd_server, 'client_cmd': cmd_client})
        return self.tunnels[-1]

    def setup_icmp_tunnel(self, destination):
        # ptunnel simulation
        cmd_server = "ptunnel"
        cmd_client = f"ptunnel -p {self.pivot_host} -lp 8000 -da {destination} -dp 22"
        self.tunnels.append({'type': 'ICMP', 'dest': destination, 'server_cmd': cmd_server, 'client_cmd': cmd_client})
        return self.tunnels[-1]

    def list_tunnels(self):
        return self.tunnels
