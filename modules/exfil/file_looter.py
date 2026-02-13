from utils.logger import log_info, log_error, log_warning
import re

class FileLooter:
    def __init__(self, loot_dirs):
        self.loot_dirs = loot_dirs

    def scan_for_secrets(self, file_content):
        # Simulation: Scan content for regex patterns
        patterns = {
            "AWS Key": "AKIA[0-9A-Z]{16}",
            "Private Key": "-----BEGIN OPENSSH PRIVATE KEY-----"
        }
        findings = []
        for name, pattern in patterns.items():
            if re.search(pattern, file_content):
                findings.append(f"Found {name}")
        return findings

    def generate_archive_cmd(self):
        # Generate command to zip sensitive files
        paths = " ".join(self.loot_dirs)
        return f"tar -czvf loot.tar.gz {paths}"
