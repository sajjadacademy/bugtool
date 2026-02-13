from utils.logger import log_info, log_error, log_warning

class CleanupSim:
    def __init__(self, target_os):
        self.target_os = target_os

    def generate_cleanup_cmd(self):
        if self.target_os == "linux":
            return "history -c && rm -rf ~/.bash_history && rm -rf /tmp/payload.elf"
        elif self.target_os == "windows":
            return "del C:\\path\\to\\payload.exe && wevtutil cl System && wevtutil cl Security"
        return ""
