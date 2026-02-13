import json
import os
import re
from datetime import datetime
from jinja2 import Environment, FileSystemLoader
from .logger import log_info, log_error

class Reporter:
    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        self.findings = {}
        self.narrative = []
        self.control_commands = []

    def add_finding(self, module_name, data):
        self.findings[module_name] = data

    def load_previous_findings(self, json_path):
        """
        Loads findings from a previous phase (JSON).
        """
        try:
            if os.path.exists(json_path):
                with open(json_path, 'r') as f:
                    data = json.load(f)
                    self.findings.update(data)
                log_info(f"Reporter: Loaded {len(data)} findings from {json_path}")
                return True
            else:
                log_error(f"Reporter: Previous report not found at {json_path}")
                return False
        except Exception as e:
            log_error(f"Reporter: Failed to load previous findings: {e}")
            return False

    def log_narrative(self, phase, action, outcome):
        entry = {
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "phase": phase,
            "action": action,
            "outcome": outcome
        }
        self.narrative.append(entry)

    def add_control_command(self, label, command, description):
        self.control_commands.append({
            "label": label,
            "command": command,
            "description": description
        })

    def generate_json(self, target):
        """
        Generates a JSON report.
        """
        filename = f"{self.output_dir}/{target}.json"
        try:
            with open(filename, 'w') as f:
                json.dump(self.findings, f, indent=4)
            log_info(f"JSON report generated: {filename}")
        except Exception as e:
            log_error(f"Failed to generate JSON report: {e}")

    def generate_html(self, target):
        """
        Generates an HTML report using Jinja2.
        """
        template_dir = os.path.join(os.path.dirname(__file__), '../reports')
        env = Environment(loader=FileSystemLoader(template_dir))
        env.tests['match'] = lambda s, p: re.search(p, s) is not None
        
        try:
            # Check if god_report should be used (Phase 36)
            # Check if god_report should be used (Phases 29-37)
            god_keys = ('swarm_', 'apt_', 'hardware_', 'firmware_', 'uefi_', 'fiveg_', 'blockchain_', 'contract_', 'defi_')
            use_god_report = any(k.startswith(god_keys) for k in self.findings.keys())
            template_name = 'god_report.html' if use_god_report else 'template.html'
            
            template = env.get_template(template_name)
            html_content = template.render(
                title=f"EPTool Scan Report - {target}",
                target=target,
                date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                findings=self.findings,
                narrative=self.narrative,
                control_commands=self.control_commands
            )
            
            filename = f"{self.output_dir}/{target}.html"
            if use_god_report:
                filename = f"{self.output_dir}/{target}_god.html"
                
            with open(filename, 'w') as f:
                f.write(html_content)
            log_info(f"HTML report generated: {filename}")
        except Exception as e:
            log_error(f"Failed to generate HTML report: {e}")
