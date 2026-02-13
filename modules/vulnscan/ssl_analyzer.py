import socket
import ssl
from datetime import datetime
from utils.logger import log_info, log_error, log_warning

class SSLAnalyzer:
    def __init__(self, target_domain, port=443):
        self.target_domain = target_domain
        self.port = port
        self.results = {}

    def analyze(self):
        log_info(f"Analyzing SSL/TLS configuration for {self.target_domain}...")
        
        try:
            context = ssl.create_default_context()
            with socket.create_connection((self.target_domain, self.port)) as sock:
                with context.wrap_socket(sock, server_hostname=self.target_domain) as ssock:
                    cert = ssock.getpeercert()
                    cipher = ssock.cipher()
                    version = ssock.version()
                    
                    self.results['version'] = version
                    self.results['cipher_suite'] = cipher
                    
                    # Cert details
                    subject = dict(x[0] for x in cert['subject'])
                    issuer = dict(x[0] for x in cert['issuer'])
                    not_before = datetime.strptime(cert['notBefore'], '%b %d %H:%M:%S %Y %Z')
                    not_after = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                    
                    self.results['certificate'] = {
                        'subject': subject,
                        'issuer': issuer,
                        'valid_from': str(not_before),
                        'valid_until': str(not_after),
                        'expired': datetime.now() > not_after
                    }
                    
                    log_info(f"SSL Version: {version}")
                    log_info(f"Cipher: {cipher}")
                    if self.results['certificate']['expired']:
                        log_warning("Certificate is EXPIRED!")
        except Exception as e:
            log_error(f"SSL Analysis failed: {e}")
            self.results['error'] = str(e)
            
        return self.results
