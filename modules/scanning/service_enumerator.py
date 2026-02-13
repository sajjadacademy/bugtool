import socket
from utils.logger import log_info, log_error

class ServiceEnumerator:
    def __init__(self, target, ports):
        self.target = target
        self.ports = ports
        self.results = {}

    def run(self):
        """
        Enumerates services on open ports via banner grabbing.
        """
        log_info(f"Enumerating services on {len(self.ports)} ports...")
        
        for port in self.ports:
            banner = self.grab_banner(port)
            if banner:
                self.results[port] = banner.strip()
                log_info(f"Port {port}: {banner.strip()}")
            else:
                self.results[port] = "No banner"
        
        return self.results

    def grab_banner(self, port, timeout=2):
        """
        Connects to a port and retrieves the banner.
        """
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout)
            s.connect((self.target, port))
            
            # Send a basic byte to trigger response from some services
            # s.send(b'HEAD / HTTP/1.0\r\n\r\n') 
            
            banner = s.recv(1024).decode('utf-8', errors='ignore')
            s.close()
            return banner
        except:
            return None
