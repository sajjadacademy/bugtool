import random
import time
from utils.logger import log_info, log_error, log_warning

class LabSimulator:
    def __init__(self, tech_stack):
        self.tech_stack = tech_stack

    def spin_up_target_clone(self):
        log_info(f"Lab Simulator: Analyzing tech stack for clone generation: {', '.join(self.tech_stack)}")
        
        # Simulate generating a docker-compose.yaml
        services = []
        if any("ph" in s.lower() for s in self.tech_stack): services.append("php-fpm")
        if any("inx" in s.lower() for s in self.tech_stack): services.append("nginx")
        if any("sql" in s.lower() for s in self.tech_stack): services.append("mysql:5.7")
        if not services: services = ["apache2", "sqlite"]
        
        lab_id = f"lab_clone_{services[0]}_{random.randint(1000,9999)}"
        log_info(f"Lab Simulator: Generated docker-compose.yaml with services: {services}")
        log_info(f"Lab Simulator: Spinning up container ecosystem (Network: 172.18.0.0/16)...")
        
        # Simulating startup delay
        time.sleep(1)
        
        log_info(f"[+] Target Clone {lab_id} is LIVE at http://127.0.0.1:8080 (Mapped from target)")
        return lab_id

    def teardown_lab(self):
        log_info("Lab Simulator: Tearing down simulation environment")
        return True
