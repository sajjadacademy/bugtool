#!/usr/bin/env python3
"""
EPTool-GodMode v5.0 - Environment Bootstrap & Tool Validator
Run once before main_realpower.py to ensure all dependencies are met.
Usage: python setup_real_tools.py [--full-install] [--docker-labs] [--verify-only]
"""
import os
import sys
import json
import shutil
import subprocess
import argparse
from datetime import datetime

# ── ANSI Colors ──────────────────────────────────────────────────────
R = "\033[91m"; G = "\033[92m"; Y = "\033[93m"; C = "\033[96m"; W = "\033[0m"; B = "\033[1m"

def banner():
    print(f"""{R}
    ╔══════════════════════════════════════════════════════════════╗
    ║  {B}EPTool-GodMode v5.0 — ENVIRONMENT BOOTSTRAP{W}{R}              ║
    ║  {Y}Full Killchain Setup & Tool Validator{W}{R}                     ║
    ╚══════════════════════════════════════════════════════════════╝{W}
    """)

# ── Directory Structure ──────────────────────────────────────────────
REQUIRED_DIRS = [
    "reports", "proofs", "proofs/screenshots", "proofs/videos",
    "proofs/har", "proofs/transcripts", "target_lab",
    "target_lab/docker", "wordlists", "data", "loot",
    "logs", "artifacts"
]

# ── Python Dependencies ─────────────────────────────────────────────
PYTHON_DEPS = [
    "requests", "colorama", "jinja2", "pyyaml>=6.0.1",
    "aiohttp", "asyncio", "beautifulsoup4", "lxml",
    "playwright", "scapy", "paramiko", "docker",
    "web3", "pycryptodome", "dnspython", "python-whois",
    "selenium", "webdriver-manager", "Pillow",
]

# ── External Tools (CLI) ────────────────────────────────────────────
EXTERNAL_TOOLS = {
    "nmap":       {"check": "nmap --version",       "category": "recon",    "required": True},
    "ffuf":       {"check": "ffuf -V",              "category": "fuzzing",  "required": True},
    "nuclei":     {"check": "nuclei -version",      "category": "scanning", "required": True},
    "sqlmap":     {"check": "sqlmap --version",     "category": "exploit",  "required": True},
    "hydra":      {"check": "hydra -h",             "category": "brute",    "required": False},
    "nikto":      {"check": "nikto -Version",       "category": "scanning", "required": False},
    "wpscan":     {"check": "wpscan --version",     "category": "cms",      "required": False},
    "subfinder":  {"check": "subfinder -version",   "category": "recon",    "required": False},
    "amass":      {"check": "amass -version",       "category": "recon",    "required": False},
    "masscan":    {"check": "masscan --version",    "category": "recon",    "required": False},
    "whatweb":    {"check": "whatweb --version",     "category": "recon",    "required": False},
    "hashcat":    {"check": "hashcat --version",    "category": "cracking", "required": False},
    "john":       {"check": "john --help",          "category": "cracking", "required": False},
    "docker":     {"check": "docker --version",     "category": "lab",      "required": True},
    "ngrok":      {"check": "ngrok version",        "category": "tunnel",   "required": False},
}

# ── Docker Lab Images ────────────────────────────────────────────────
DOCKER_LABS = {
    "dvwa":         "vulnerables/web-dvwa:latest",
    "juiceshop":    "bkimminich/juice-shop:latest",
    "webgoat":      "webgoat/goatandwolf:latest",
    "metasploitable": "tleemcjr/metasploitable2:latest",
}


def create_directories():
    """Create all required project directories."""
    print(f"\n{C}[1/5] Creating Directory Structure...{W}")
    created = 0
    for d in REQUIRED_DIRS:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), d)
        if not os.path.exists(path):
            os.makedirs(path, exist_ok=True)
            print(f"  {G}[+]{W} Created: {d}/")
            created += 1
        else:
            print(f"  {Y}[~]{W} Exists:  {d}/")
    print(f"  {G}► {created} directories created.{W}")


def install_python_deps(full_install=False):
    """Install Python dependencies via pip."""
    print(f"\n{C}[2/5] Installing Python Dependencies...{W}")
    
    # Install from requirements.txt first if it exists
    req_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "requirements.txt")
    if os.path.exists(req_file) and full_install:
        print(f"  {Y}[~]{W} Installing from requirements.txt...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", req_file, "-q"], 
                      capture_output=True)
    
    # Install core deps
    installed = 0
    for dep in PYTHON_DEPS:
        pkg_name = dep.split(">=")[0].split("==")[0]
        try:
            __import__(pkg_name.replace("-", "_"))
            print(f"  {G}[✓]{W} {pkg_name}")
        except ImportError:
            if full_install:
                print(f"  {Y}[↓]{W} Installing {dep}...")
                result = subprocess.run(
                    [sys.executable, "-m", "pip", "install", dep, "-q"],
                    capture_output=True, text=True
                )
                if result.returncode == 0:
                    print(f"  {G}[✓]{W} {pkg_name} installed")
                    installed += 1
                else:
                    print(f"  {R}[✗]{W} {pkg_name} FAILED: {result.stderr[:80]}")
            else:
                print(f"  {R}[✗]{W} {pkg_name} — missing (run with --full-install)")
    
    # Playwright browsers
    if full_install:
        print(f"  {Y}[↓]{W} Installing Playwright browsers...")
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], 
                      capture_output=True)
    
    print(f"  {G}► {installed} packages installed.{W}")


def verify_external_tools():
    """Check availability of external CLI tools."""
    print(f"\n{C}[3/5] Verifying External Tools...{W}")
    
    results = {"available": [], "missing_required": [], "missing_optional": []}
    
    for tool, info in EXTERNAL_TOOLS.items():
        cmd = info["check"].split()[0]
        found = shutil.which(cmd) is not None
        
        if found:
            print(f"  {G}[✓]{W} {tool:<15} ({info['category']})")
            results["available"].append(tool)
        elif info["required"]:
            print(f"  {R}[✗]{W} {tool:<15} ({info['category']}) — {B}REQUIRED{W}")
            results["missing_required"].append(tool)
        else:
            print(f"  {Y}[~]{W} {tool:<15} ({info['category']}) — optional")
            results["missing_optional"].append(tool)
    
    print(f"\n  {G}► Available: {len(results['available'])}{W} | "
          f"{R}Missing Required: {len(results['missing_required'])}{W} | "
          f"{Y}Optional Missing: {len(results['missing_optional'])}{W}")
    
    return results


def setup_docker_labs():
    """Pull Docker lab images for safe testing."""
    print(f"\n{C}[4/5] Setting Up Docker Lab Images...{W}")
    
    if not shutil.which("docker"):
        print(f"  {R}[✗]{W} Docker not found — skipping lab setup.")
        print(f"  {Y}    Install Docker Desktop: https://docs.docker.com/desktop/{W}")
        return
    
    for name, image in DOCKER_LABS.items():
        print(f"  {Y}[↓]{W} Pulling {name}: {image}...")
        result = subprocess.run(
            ["docker", "pull", image],
            capture_output=True, text=True, timeout=300
        )
        if result.returncode == 0:
            print(f"  {G}[✓]{W} {name} ready")
        else:
            print(f"  {R}[✗]{W} {name} failed: {result.stderr[:80]}")
    
    # Generate docker-compose for labs
    compose = {
        "version": "3.8",
        "services": {
            "dvwa": {
                "image": "vulnerables/web-dvwa:latest",
                "ports": ["8081:80"],
                "environment": ["MYSQL_PASS=dvwa"]
            },
            "juiceshop": {
                "image": "bkimminich/juice-shop:latest",
                "ports": ["8082:3000"]
            }
        },
        "networks": {
            "eptool_lab": {"driver": "bridge", "ipam": {"config": [{"subnet": "172.18.0.0/16"}]}}
        }
    }
    
    compose_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "target_lab", "docker-compose.yml")
    import yaml
    try:
        with open(compose_path, 'w') as f:
            yaml.dump(compose, f, default_flow_style=False)
        print(f"  {G}[✓]{W} docker-compose.yml generated at target_lab/")
    except Exception as e:
        # Fallback: write as JSON if yaml not available
        with open(compose_path.replace('.yml', '.json'), 'w') as f:
            json.dump(compose, f, indent=2)
        print(f"  {G}[✓]{W} docker-compose.json generated (yaml unavailable)")


def generate_status_report(tool_results):
    """Generate a setup status report."""
    print(f"\n{C}[5/5] Generating Setup Status Report...{W}")
    
    report = {
        "timestamp": datetime.now().isoformat(),
        "python_version": sys.version,
        "platform": sys.platform,
        "tools": tool_results,
        "directories": REQUIRED_DIRS,
        "ready": len(tool_results.get("missing_required", [])) == 0
    }
    
    report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "setup_status.json")
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    if report["ready"]:
        print(f"""
{G}╔══════════════════════════════════════════════════════════════╗
║  {B}ENVIRONMENT READY — ALL REQUIRED TOOLS AVAILABLE{W}{G}          ║
║                                                              ║
║  Run: python main_realpower.py --target https://example.com  ║
║       --real-tools --phase-by-phase --proofs                 ║
╚══════════════════════════════════════════════════════════════╝{W}
        """)
    else:
        print(f"""
{R}╔══════════════════════════════════════════════════════════════╗
║  {B}ENVIRONMENT INCOMPLETE — MISSING REQUIRED TOOLS{W}{R}            ║
║  Install missing tools above, then re-run this script.       ║
║                                                              ║
║  NOTE: main_realpower.py will use SIMULATION MODE for any    ║
║  missing tools (safe defaults).                              ║
╚══════════════════════════════════════════════════════════════╝{W}
        """)
    
    return report


def main():
    banner()
    
    parser = argparse.ArgumentParser(description="EPTool-GodMode Environment Setup")
    parser.add_argument("--full-install", action="store_true", help="Install all Python deps via pip")
    parser.add_argument("--docker-labs", action="store_true", help="Pull Docker lab images")
    parser.add_argument("--verify-only", action="store_true", help="Only check tool availability")
    args = parser.parse_args()
    
    if args.verify_only:
        tool_results = verify_external_tools()
        generate_status_report(tool_results)
        return
    
    create_directories()
    install_python_deps(full_install=args.full_install)
    tool_results = verify_external_tools()
    
    if args.docker_labs:
        setup_docker_labs()
    
    generate_status_report(tool_results)


if __name__ == "__main__":
    main()
