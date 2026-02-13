from utils.logger import log_info, log_error, log_warning

class CORSCSPBypass:
    def __init__(self, headers):
        self.headers = headers

    def analyze_cors(self):
        log_info("Analyzing CORS headers")
        origin = self.headers.get('Access-Control-Allow-Origin', '')
        if origin == '*' or origin == 'null':
            return {"issue": "Permissive CORS Policy", "severity": "Medium", "value": origin}
        return None

    def analyze_csp(self):
        log_info("Analyzing CSP headers")
        csp = self.headers.get('Content-Security-Policy', '')
        if not csp:
            return {"issue": "Missing CSP Header", "severity": "Low"}
        if "unsafe-inline" in csp or "unsafe-eval" in csp:
            return {"issue": "Insecure CSP (Unsafe Directives)", "severity": "Medium", "value": csp}
        return None
