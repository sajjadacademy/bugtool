import asyncio
import random
from utils.logger import log_info, log_error, log_warning

class SupplyChainAbuser:
    def __init__(self, target_url, vector="npm"):
        self.target_url = target_url
        self.vector = vector
        self.compromised_deps = []
        
    async def simulate_attack(self):
        log_info(f"[*] Starting Supply Chain Simulation: {self.vector.upper()}...")
        
        # 1. Dependency Enumeration
        await self.enumerate_deps()
        
        # 2. Typosquatting / Confusion
        await self.launch_typosquat()
        
        # 3. Pipeline Interception
        if self.vector == "solarwinds" or self.vector == "pipeline":
            await self.compromise_build_pipeline()
            
        return {
            "compromised_packages": self.compromised_deps,
            "impact_score": random.randint(80, 100)
        }

    async def enumerate_deps(self):
        log_info("[-] Scanning target manifest (package.json / requirements.txt)...")
        await asyncio.sleep(1)
        self.compromised_deps.append("react-dom-server-mock") # Sim

    async def launch_typosquat(self):
        log_info(f"[-] Registering typosquat packages on {self.vector} registry...")
        pkg_name = f"express-security-{random.randint(100,999)}"
        await asyncio.sleep(2)
        self.compromised_deps.append({"pkg": pkg_name, "vector": "Typosquat", "status": "Published"})
        log_warning(f"[!] SUPPLY CHAIN: Malicious package {pkg_name} simulated publish.")

    async def compromise_build_pipeline(self):
        log_info("[-] Attempting CI/CD runner hijack (GitHub Actions / Jenkins)...")
        await asyncio.sleep(2)
        self.compromised_deps.append({"vector": "Pipeline Injection", "status": "Success", "artifact": "build_artifact.zip"})
        log_warning("[!!!] CRITICAL: Build pipeline intercepted. Artifacts backdoored.")
