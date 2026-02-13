from utils.logger import log_info

class ThreatIntel:
    def __init__(self):
        self.intel_db = {
            "SQL Injection": {"tactic": "Initial Access", "technique": "T1190"},
            "XSS": {"tactic": "Initial Access", "technique": "T1189"},
            "Reverse Shell": {"tactic": "Execution", "technique": "T1059"},
            "Registry Run Key": {"tactic": "Persistence", "technique": "T1547.001"},
            "Crontab Persistence": {"tactic": "Persistence", "technique": "T1053.003"},
            "DNS Tunneling": {"tactic": "Exfiltration", "technique": "T1041"}
        }

    def get_mitre_mapping(self, activity):
        intel = self.intel_db.get(activity, {"tactic": "Unknown", "technique": "N/A"})
        log_info(f"Threat Intel: Mapping '{activity}' to MITRE {intel['technique']} ({intel['tactic']})")
        return intel

    def query_virus_total(self, indicator):
        # Simulated VirusTotal query
        log_info(f"Threat Intel: Querying VirusTotal for {indicator}...")
        return {"reputation": "Malicious", "positives": 42, "total": 70}

    def get_zero_day_intel(self, tech_stack):
        log_info(f"Threat Intel: Searching for Zero-Day intel for {tech_stack}")
        return {
            "CVE-2026-GODMODE": {
                "description": "Simulated RCE in modern web frameworks",
                "severity": "Critical"
            }
        }
