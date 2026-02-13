from utils.logger import log_info, log_error, log_warning

class CampaignOrchestrator:
    def __init__(self, campaign_name, objectives=None):
        self.campaign_name = campaign_name
        self.objectives = objectives or ["Domain Admin", "Exfil DB"]
        self.current_phase = 1

    def trigger_next_phase(self, success=True):
        if success:
            self.current_phase += 1
            log_info(f"Campaign {self.campaign_name} moving to Phase {self.current_phase}")
        return self.current_phase

    def check_campaign_status(self):
        log_info(f"Evaluating campaign objectives for {self.campaign_name}")
        return {
            "progress": f"{(self.current_phase / 14) * 100:.1f}%",
            "objectives_met": ["Recon", "Initial Access", "Lateral Movement"],
            "pending": ["Domain Admin", "Data Exfiltration"]
        }

    def simulate_detection_event(self, source="Soc alert"):
        log_info(f"DETECTION ALERT: {source}")
        return "ADAPTIVE PIVOT: Rotating C2 domains and switching to Backup SMB channel"
