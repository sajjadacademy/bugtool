from utils.logger import log_info, log_error, log_warning

class SCADAAbuser:
    def __init__(self, target_hmi):
        self.target_hmi = target_hmi

    def hmi_screens_loot(self):
        log_info(f"Simulating HMI screen scraping for {self.target_hmi}")
        return ["Main Panel - Water Pump Control", "Historian Setup", "PLC Force Registers"]

    def simulate_logic_overwrite(self):
        log_info("Simulating PLC Ladder Logic Overwrite")
        return "Logic change: If Pressure > 100 Then Open Valve (Bypassed to: Stay Closed)"

    def historian_dump_poc(self):
        return f"sqlcmd -S {self.target_hmi} -Q 'SELECT * FROM ProcessLogs'"
