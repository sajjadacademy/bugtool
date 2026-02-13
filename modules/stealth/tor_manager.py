import requests
from utils.logger import log_info, log_error

class TorSession:
    """Manages an anonymized HTTP session via the TOR network (Simulated/Proxy)."""
    
    def __init__(self, proxy_url="socks5h://127.0.0.1:9050"):
        self.proxy_url = proxy_url
        self.session = requests.Session()
        self.session.proxies = {
            'http': self.proxy_url,
            'https': self.proxy_url
        }
    
    def __enter__(self):
        log_info(f"Stealth: Initializing TOR session via {self.proxy_url}...")
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.session.close()
        log_info("Stealth: TOR session closed.")

    def get_ip(self):
        """Checks the current IP via an external service to verify anonymity."""
        try:
            # Short timeout for simulation/failure cases
            response = self.session.get("https://api.ipify.org?format=json", timeout=10)
            return response.json().get('ip')
        except Exception as e:
            log_error(f"Stealth: Failed to verify TOR IP: {e}")
            return "Unknown (TOR likely disconnected)"

    def post_command(self, target_url, encrypted_data):
        """Sends an encrypted command via TOR."""
        try:
            # In a real tool, this would hit a .onion hidden service
            response = self.session.post(target_url, data=encrypted_data, timeout=15)
            return response
        except Exception as e:
            log_error(f"Stealth: C2 POST via TOR failed: {e}")
            return None
