import requests
from utils.logger import log_info, log_error

class HeadersAnalyzer:
    def __init__(self, target):
        self.target = target

    def analyze(self):
        """
        Analyzes HTTP headers for security configurations.
        """
        log_info(f"Analyzing HTTP headers for {self.target}...")
        try:
            # Ensure target has protocol
            if not self.target.startswith("http"):
                 url = "http://" + self.target
            else:
                url = self.target

            response = requests.head(url, timeout=10, allow_redirects=True)
            headers = response.headers
            
            security_headers = [
                "Strict-Transport-Security",
                "Content-Security-Policy",
                "X-Frame-Options",
                "X-Content-Type-Options",
                "Referrer-Policy",
                "Permissions-Policy"
            ]

            findings = {
                "server": headers.get("Server", "Unknown"),
                "x_powered_by": headers.get("X-Powered-By", "Unknown"),
                "missing_security_headers": [],
                "present_security_headers": {}
            }

            for header in security_headers:
                if header in headers:
                    findings["present_security_headers"][header] = headers[header]
                else:
                    findings["missing_security_headers"].append(header)
            
            log_info(f"Server: {findings['server']}")
            log_info(f"Missing Headers: {findings['missing_security_headers']}")

            return findings
            
        except requests.RequestException as e:
            log_error(f"Header analysis failed: {e}")
            return {"error": str(e)}
