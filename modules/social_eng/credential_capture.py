from utils.logger import log_info
import base64

class CredentialCapture:
    def __init__(self, reporter):
        self.reporter = reporter

    def process_interception(self, data):
        log_info(f"Credential Capture: Processing new data from social engineering module")
        # For simulation, we just log it and add to report
        self.reporter.add_finding("social_eng_intercept", {
            "raw_data": data,
            "status": "Captured",
            "security_risk": "Critical"
        })

    def exfiltrate_c2(self, username, password):
        log_info(f"Credential Capture: Encrypting and exfiltrating {username} to C2...")
        # Simulating base64 encryption for C2 transport
        creds = f"{username}:{password}"
        encoded = base64.b64encode(creds.encode()).decode()
        return encoded
