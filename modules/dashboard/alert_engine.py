from utils.logger import log_info
import winsound # For Windows alert sound

class AlertEngine:
    def __init__(self, dashboard=None):
        self.dashboard = dashboard

    def trigger_critical(self, message):
        log_info(f"ALERT: {message}")
        if self.dashboard and self.dashboard.alerts_area:
            self.dashboard.alerts_area.insert("1.0", f"🔥 CRITICAL: {message}\n")
            # Basic beep on windows if possible
            try:
                winsound.Beep(1000, 500)
            except:
                pass

    def trigger_success(self, module_name):
        log_info(f"SUCCESS: {module_name} exploitation successful")
        if self.dashboard and self.dashboard.status_var:
            self.dashboard.status_var.set(f"Status: {module_name} SUCCESS!")
