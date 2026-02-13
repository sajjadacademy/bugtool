from utils.logger import log_info, log_error, log_warning

class OpSecAnalyzer:
    def __init__(self, campaign_name):
        self.campaign_name = campaign_name

    def score_ttp_stealth(self, ttp_list):
        log_info("Scoring TTP OpSec stealth metrics")
        score = 100
        penalties = []
        if "mimikatz" in str(ttp_list).lower():
            score -= 30
            penalties.append("High-visibility tool detected (Mimikatz)")
        if "powershell" in str(ttp_list).lower() and "bypass" in str(ttp_list).lower():
            score -= 15
            penalties.append("Common PS bypass signature used")
        return {"score": max(score, 0), "penalties": penalties}

    def generate_evasion_rules(self, edr_type):
        log_info(f"Generating evasion rules for {edr_type}")
        return [
            "Use syscalls for process injection to bypass EDR hooks",
            "Reflective DLL loading for lateral movement",
            "ETW Patching to blind host-based logging"
        ]

    def scan_for_artifacts(self, loot_dir):
        log_info(f"Scanning {loot_dir} for OpSec artifacts")
        return ["temp_shell.exe", "log_sweep.bat", "persistence_key_added"]
