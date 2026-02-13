import whois
from utils.logger import log_info, log_error

class WhoisLookup:
    def __init__(self, target):
        self.target = target

    def lookup(self):
        """
        Performs a WHOIS lookup on the target.
        """
        log_info(f"Performing WHOIS lookup for {self.target}...")
        try:
            w = whois.whois(self.target)
            results = {
                'registrar': w.registrar,
                'creation_date': str(w.creation_date),
                'expiration_date': str(w.expiration_date),
                'emails': w.emails,
                'name_servers': w.name_servers,
                'org': w.org
            }
            log_info(f"WHOIS lookup successful. Registrar: {w.registrar}")
            return results
        except Exception as e:
            log_error(f"WHOIS lookup failed: {e}")
            return {"error": str(e)}
