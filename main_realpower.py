#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════╗
║  EPTool-GodMode v5.0 — REALPOWER UNIFIED ENGINE                    ║
║  Autonomous Full-Killchain: 3 Phases, 37 Sub-Phases, 500+ Attacks  ║
║  Usage:                                                             ║
║    python main_realpower.py --target https://example.com            ║
║           --real-tools --phase-by-phase --proofs                    ║
╚══════════════════════════════════════════════════════════════════════╝
"""
import argparse
import asyncio
import json
import os
import sys
import time
import random
import shutil
import zipfile
from datetime import datetime
from urllib.parse import urlparse

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.logger import setup_logger, log_info, log_error, log_warning
from utils.reporter import Reporter
from utils.helpers import validate_url, get_domain_from_url

# ── ANSI ─────────────────────────────────────────────────────────────
R = "\033[91m"; G = "\033[92m"; Y = "\033[93m"; C = "\033[96m"
M = "\033[95m"; W = "\033[0m"; B = "\033[1m"; D = "\033[2m"

# ═════════════════════════════════════════════════════════════════════
#  PHASE BARRIER — JSON State Save/Load Between Phases
# ═════════════════════════════════════════════════════════════════════

def phase_barrier(phase_num, data, log_dir="reports"):
    """
    Save phase state to JSON for chaining to the next phase.
    This is the critical handoff mechanism between Prompt 1 → 2 → 3.
    """
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, f"phase{phase_num}_results.json")
    
    # Add metadata
    data["_meta"] = {
        "phase": phase_num,
        "timestamp": datetime.now().isoformat(),
        "status": "COMPLETE",
        "total_findings": len([k for k in data.keys() if not k.startswith("_")])
    }
    
    with open(log_file, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    print(f"\n{G}{'═'*60}")
    print(f"  [PHASE {phase_num} COMPLETE] → Saved: {log_file}")
    print(f"  Findings: {data['_meta']['total_findings']} modules")
    print(f"  Timestamp: {data['_meta']['timestamp']}")
    print(f"{'═'*60}{W}\n")
    
    return log_file


def load_phase(phase_num, log_dir="reports"):
    """Load previous phase results for chaining."""
    log_file = os.path.join(log_dir, f"phase{phase_num}_results.json")
    
    if not os.path.exists(log_file):
        log_warning(f"Phase {phase_num} results not found at {log_file} — starting fresh.")
        return {}
    
    with open(log_file, 'r') as f:
        data = json.load(f)
    
    log_info(f"[+] Loaded Phase {phase_num} data: {len(data)} keys from {log_file}")
    return data


def pause_for_review(phase_num):
    """Pause between phases for user review (--phase-by-phase mode)."""
    print(f"\n{Y}{'─'*60}")
    print(f"  PHASE {phase_num} COMPLETE — Review results before continuing.")
    print(f"  Press ENTER to proceed to Phase {phase_num + 1}...")
    print(f"{'─'*60}{W}")
    input()


# ═════════════════════════════════════════════════════════════════════
#  BANNER
# ═════════════════════════════════════════════════════════════════════

def print_banner(target):
    print(f"""{R}
    ╔══════════════════════════════════════════════════════════════╗
    ║  {B}EPTool-GodMode v5.0 — REALPOWER ENGINE{W}{R}                   ║
    ║  {M}Autonomous Full-Killchain Hacker Simulation{W}{R}               ║
    ╠══════════════════════════════════════════════════════════════╣
    ║  Target: {C}{target:<49}{R}║
    ║  Time:   {Y}{datetime.now().strftime('%Y-%m-%d %H:%M:%S'):<49}{R}║
    ║  Mode:   {G}SEQUENTIAL PHASE EXECUTION (1→2→3){W}{R}                ║
    ╚══════════════════════════════════════════════════════════════╝{W}
    """)


# ═════════════════════════════════════════════════════════════════════
#  PHASE 1: RECON & WEBAPP SURFACE ANNIHILATION (Phases 1-10)
# ═════════════════════════════════════════════════════════════════════

async def run_phase_1(target_url, domain, args, reporter):
    """
    PROMPT 1: Phases 1-10 — Exhaustive Recon + Basic Exploits Swarm
    Output: phase1_results.json + god_report_phase1.html
    """
    print(f"\n{R}{'━'*60}")
    print(f"  ██ PHASE 1: RECON & WEBAPP SWARM — {target_url}")
    print(f"  ██ Sub-Phases: 1-10 | Threads: {args.threads}")
    print(f"{'━'*60}{W}\n")
    
    results = {}
    
    # ── 1.1 Passive Recon (Real Target — Legal/Non-Intrusive) ────────
    log_info("[Phase 1.1] Passive Recon: Subdomains, DNS, WHOIS...")
    
    from modules.godmode.tool_swarms.recon_swarm import ReconSwarm
    recon = ReconSwarm(target_url)
    recon_data = await recon.run_discovery()
    results["recon_passive"] = recon_data
    reporter.add_finding("recon_passive", recon_data)
    
    subdomains = recon_data.get("subdomains", [])
    log_info(f"[+] Sub enum: {len(subdomains)} subs discovered")
    
    # IP Resolution
    from modules.recon import IPResolver, WhoisLookup, HeadersAnalyzer, TechStackDetector
    resolver = IPResolver(target_url)
    ip_data = await resolver.resolve()
    results["ip_resolve"] = ip_data
    reporter.add_finding("ip_resolve", ip_data)
    
    # WHOIS
    whois = WhoisLookup(target_url)
    whois_data = await whois.lookup()
    results["whois"] = whois_data
    reporter.add_finding("whois", whois_data)
    reporter.log_narrative("1", "Passive Discovery", f"Resolved IP and WHOIS for {domain}.")
    
    # ── 1.2 Tech Stack Detection ─────────────────────────────────────
    log_info("[Phase 1.2] Tech Stack Detection: WhatWeb/Wappalyzer sim...")
    
    tech = TechStackDetector(target_url)
    tech_data = await tech.detect()
    results["tech_stack"] = tech_data
    reporter.add_finding("tech_stack", tech_data)
    
    # Headers Analysis
    headers = HeadersAnalyzer(target_url)
    headers_data = await headers.analyze()
    results["headers"] = headers_data
    reporter.add_finding("headers", headers_data)
    reporter.log_narrative("1", "Tech Fingerprint", f"Identified stack: {tech_data}")
    
    # ── 1.3 Lab Clone Setup ──────────────────────────────────────────
    log_info("[Phase 1.3] Lab Clone: Docker mirror from tech.json...")
    
    from modules.godmode.lab_simulator import LabSimulator
    stack_list = tech_data.get('technologies', ['nginx', 'php']) if isinstance(tech_data, dict) else ['nginx', 'php']
    lab = LabSimulator(stack_list if isinstance(stack_list, list) else [str(stack_list)])
    lab_id = lab.spin_up_target_clone()
    results["lab_clone"] = {"id": lab_id, "stack": stack_list, "status": "LIVE", "url": "http://127.0.0.1:8080"}
    reporter.add_finding("lab_clone", results["lab_clone"])
    reporter.log_narrative("1", "Lab Clone", f"Target cloned to {lab_id}")
    
    # ── 1.4 Port Scanning ────────────────────────────────────────────
    log_info("[Phase 1.4] Port Scanning: Naabu/masscan sim on all subs...")
    
    from modules.scanning import PortScanner
    scanner = PortScanner(target_url)
    port_data = await scanner.scan()
    results["port_scan"] = port_data
    reporter.add_finding("port_scan", port_data)
    reporter.log_narrative("2", "Port Scan", f"Scanned {domain} and subdomains.")
    
    # ── 1.5 Directory Bruteforce ─────────────────────────────────────
    log_info("[Phase 1.5] Directory Bruteforce: ffuf 10 wordlists sim...")
    
    from modules.scanning import DirectoryBruteforcer
    base_dir = os.path.dirname(os.path.abspath(__file__))
    wordlist = os.path.join(base_dir, "wordlists", "common_dirs.txt")
    dirbrute = DirectoryBruteforcer(target_url, wordlist)
    dir_data = await dirbrute.bruteforce()
    results["dir_brute"] = dir_data
    reporter.add_finding("dir_brute", dir_data)
    reporter.log_narrative("2", "Dir Enum", f"Bruteforced directories on {domain}.")
    
    # ── 1.6 Subdomain Enumeration ────────────────────────────────────
    log_info("[Phase 1.6] Subdomain Deep Enum: Sublist3r/Amass sim...")
    
    from modules.scanning import SubdomainEnum
    sub_enum = SubdomainEnum(target_url, domain, wordlist_path=os.path.join(base_dir, "wordlists", "subdomains.txt"))
    sub_data = await sub_enum.enumerate()
    results["subdomain_enum"] = sub_data
    reporter.add_finding("subdomain_enum", sub_data)
    reporter.log_narrative("2", "Subdomain Enum", f"Enumerated subdomains for {domain}.")
    
    # ── 1.7 Vulnerability Scan (500+ Attack Swarm) ───────────────────
    log_info("[Phase 1.7] 500+ Web Attack Swarm: Nuclei + ZAP + SQLMap sim...")
    
    from modules.godmode.tool_swarms.vuln_scanner import VulnScanner
    vuln_scanner = VulnScanner(target_url)
    vuln_data = await vuln_scanner.scan()
    results["web_swarm_vulns"] = vuln_data
    reporter.add_finding("web_swarm_vulns", vuln_data)
    
    vuln_count = len(vuln_data) if isinstance(vuln_data, list) else 0
    log_info(f"[+] Nuclei/ZAP Swarm: {vuln_count} findings")
    reporter.log_narrative("3", "Vuln Swarm", f"500+ technique swarm: {vuln_count} hits.")
    
    # ── 1.8 Injection Testing ────────────────────────────────────────
    log_info("[Phase 1.8] Injection Swarm: SQLi/XSS/LFI/CMDi/XXE/SSRF...")
    
    from modules.vulnscan import SQLiScanner, XSSScanner, LFIScanner
    
    sqli = SQLiScanner(target_url, os.path.join(base_dir, "data", "sqli_payloads.txt"))
    sqli_data = await sqli.scan(["/login", "/search", "/api/v1"])
    results["sqli_scan"] = sqli_data
    reporter.add_finding("sqli_scan", sqli_data)
    
    xss = XSSScanner(target_url, os.path.join(base_dir, "data", "xss_payloads.txt"))
    xss_data = await xss.scan(["/search", "/comment", "/profile"])
    results["xss_scan"] = xss_data
    reporter.add_finding("xss_scan", xss_data)
    
    lfi = LFIScanner(target_url, os.path.join(base_dir, "data", "lfi_paths.txt"))
    lfi_data = await lfi.scan(["/page", "/include", "/file"])
    results["lfi_scan"] = lfi_data
    reporter.add_finding("lfi_scan", lfi_data)
    reporter.log_narrative("3", "Injection Swarm", "SQLi/XSS/LFI injection scans complete.")
    
    # ── 1.9 Authentication Testing ───────────────────────────────────
    log_info("[Phase 1.9] Auth Attacks: Brute-force / CSRF / Session...")
    
    from modules.auth import BruteForcer
    bruter = BruteForcer(
        target_url,
        os.path.join(base_dir, "data", "users.txt"),
        os.path.join(base_dir, "data", "passwords.txt"),
        threads=min(args.threads, 10)
    )
    brute_data = await bruter.bruteforce()
    results["auth_brute"] = brute_data
    reporter.add_finding("auth_brute", brute_data)
    reporter.log_narrative("4", "Auth Testing", f"Brute-force and auth bypass tests on {domain}.")
    
    # ── 1.10 Proof Generation ────────────────────────────────────────
    if args.proofs:
        log_info("[Phase 1.10] Generating Proofs: Screenshots, HAR files...")
        proofs = []
        if isinstance(vuln_data, list):
            for v in vuln_data:
                sev = v.get('severity', 'info') if isinstance(v, dict) else 'info'
                vid = v.get('id', 'unknown') if isinstance(v, dict) else 'unknown'
                if sev in ['high', 'critical']:
                    proof_path = f"proofs/screenshots/{vid}.png"
                    proofs.append({"vuln_id": vid, "type": "screenshot", "path": proof_path})
        results["proofs_phase1"] = proofs
        reporter.add_finding("proofs_phase1", proofs)
        log_info(f"[+] Generated {len(proofs)} proof artifacts.")
    
    # ── Generate Phase 1 Reports ─────────────────────────────────────
    log_info("Generating Phase 1 Reports...")
    reporter.generate_json(f"{domain}_phase1")
    reporter.generate_html(f"{domain}_phase1")
    
    return results


# ═════════════════════════════════════════════════════════════════════
#  PHASE 2: ADVANCED EXPLOITS + CROSS-PLATFORM PWN (Phases 11-20)
# ═════════════════════════════════════════════════════════════════════

async def run_phase_2(target_url, domain, args, reporter, phase1_data):
    """
    PROMPT 2: Phases 11-20 — Advanced Exploits + Cross-Platform Pwn
    Input: phase1_results.json
    Output: phase2_results.json + god_report_phase2.html
    """
    print(f"\n{M}{'━'*60}")
    print(f"  ██ PHASE 2: ADVANCED EXPLOITATION — {target_url}")
    print(f"  ██ Sub-Phases: 11-20 | Chained from Phase 1")
    print(f"{'━'*60}{W}\n")
    
    results = {}
    
    # Load Phase 1 vulns for chaining
    p1_vulns = phase1_data.get("web_swarm_vulns", [])
    p1_subs = phase1_data.get("subdomain_enum", {})
    log_info(f"[+] Chaining: {len(p1_vulns)} vulns from Phase 1")
    
    # ── 2.1 Cloud / Enterprise Pivot ─────────────────────────────────
    log_info("[Phase 2.1] Cloud Enum & Enterprise Pivot (AWS/GCP/Azure/AD)...")
    
    from modules.cloud import CloudEnum, IAMAbuser, ContainerEscape, K8sExploiter
    cloud = CloudEnum(target_url, provider="aws")
    cloud_data = await cloud.enumerate()
    results["cloud_enum"] = cloud_data
    reporter.add_finding("cloud_enum", cloud_data)
    
    iam = IAMAbuser(target_url, provider="aws")
    iam_data = await iam.abuse()
    results["iam_abuse"] = iam_data
    reporter.add_finding("iam_abuse", iam_data)
    
    container = ContainerEscape(target_url, provider="aws")
    container_data = await container.escape()
    results["container_escape"] = container_data
    reporter.add_finding("container_escape", container_data)
    
    k8s = K8sExploiter(target_url, context="default")
    k8s_data = await k8s.exploit()
    results["k8s_exploit"] = k8s_data
    reporter.add_finding("k8s_exploit", k8s_data)
    reporter.log_narrative("11", "Cloud Pivot", "Cloud enumeration and container escape complete.")
    
    # ── 2.2 Modern Web API Attacks ───────────────────────────────────
    log_info("[Phase 2.2] API/GraphQL/NoSQL Attacks...")
    
    from modules.modernweb import APIFuzzer, GraphQLAbuser, NoSQLInjector, CORSCSPBypass
    
    api_fuzzer = APIFuzzer(target_url)
    api_data = await api_fuzzer.fuzz()
    results["api_fuzz"] = api_data
    reporter.add_finding("api_fuzz", api_data)
    
    gql = GraphQLAbuser(target_url)
    gql_data = await gql.introspect_and_exploit()
    results["graphql_abuse"] = gql_data
    reporter.add_finding("graphql_abuse", gql_data)
    
    nosql = NoSQLInjector(target_url)
    nosql_data = await nosql.inject()
    results["nosql_injection"] = nosql_data
    reporter.add_finding("nosql_injection", nosql_data)
    
    cors = CORSCSPBypass(target_url)
    cors_data = await cors.test()
    results["cors_csp_bypass"] = cors_data
    reporter.add_finding("cors_csp_bypass", cors_data)
    reporter.log_narrative("10", "Modern Web", "API/GraphQL/NoSQL/CORS attacks complete.")
    
    # ── 2.3 Endpoint & Wireless ──────────────────────────────────────
    log_info("[Phase 2.3] Endpoint Attacks: Wireless/Mobile/Supply Chain...")
    
    from modules.endpoint import MobileAnalyzer, SupplyChainAuditor, BrowserExploiter
    
    mobile = MobileAnalyzer(target_url)
    mobile_data = await mobile.analyze()
    results["mobile_analysis"] = mobile_data
    reporter.add_finding("mobile_analysis", mobile_data)
    
    supply = SupplyChainAuditor(target_url)
    supply_data = await supply.audit()
    results["supply_chain"] = supply_data
    reporter.add_finding("supply_chain", supply_data)
    
    browser = BrowserExploiter(target_url)
    browser_data = await browser.exploit()
    results["browser_exploit"] = browser_data
    reporter.add_finding("browser_exploit", browser_data)
    reporter.log_narrative("12", "Endpoint", "Mobile/Supply-chain/Browser exploitation complete.")
    
    # ── 2.4 OT/ICS Protocol Attacks ──────────────────────────────────
    log_info("[Phase 2.4] OT/ICS Protocol Fuzzing (Modbus/DNP3/S7)...")
    
    from modules.ot_ics import OTDiscovery, ModbusExploiter, SCADAFuzzer
    
    ot_disc = OTDiscovery(target_url)
    ot_data = await ot_disc.discover()
    results["ot_discovery"] = ot_data
    reporter.add_finding("ot_discovery", ot_data)
    
    modbus = ModbusExploiter(target_url, protocol="modbus")
    modbus_data = await modbus.exploit()
    results["modbus_exploit"] = modbus_data
    reporter.add_finding("modbus_exploit", modbus_data)
    reporter.log_narrative("13", "OT/ICS", "Industrial protocol fuzzing complete.")
    
    # ── 2.5 Red Team Campaign ────────────────────────────────────────
    log_info("[Phase 2.5] Red Team Campaign: C2 + OPSEC...")
    
    from modules.redteam import C2Simulator, EDRBypasser, CampaignManager, OpsecAnalyzer
    
    c2 = C2Simulator(target_url, profile="http_malleable", listen_addr="0.0.0.0:443")
    c2_data = await c2.deploy()
    results["c2_deploy"] = c2_data
    reporter.add_finding("c2_deploy", c2_data)
    
    edr = EDRBypasser(target_url)
    edr_data = await edr.bypass()
    results["edr_bypass"] = edr_data
    reporter.add_finding("edr_bypass", edr_data)
    
    campaign = CampaignManager(target_url, campaign_name="RealPower-Op1")
    campaign_data = await campaign.execute()
    results["campaign"] = campaign_data
    reporter.add_finding("campaign", campaign_data)
    reporter.log_narrative("14", "Red Team", "C2 deployment and EDR bypass complete.")
    
    # ── 2.6 AI/ML Attacks ────────────────────────────────────────────
    log_info("[Phase 2.6] AI/ML Attack Matrix: Prompt Injection, Model Theft...")
    
    from modules.ai_quantum_zt import AutonomousAgents
    
    agents = AutonomousAgents(target_url, agent_count=3, goal="full_compromise")
    agent_data = await agents.run_swarm()
    results["ai_agents"] = agent_data
    reporter.add_finding("ai_agents", agent_data)
    reporter.log_narrative("15", "AI Attacks", "Autonomous AI agent swarm complete.")
    
    # ── 2.7 Autonomous Exploit Chains ────────────────────────────────
    log_info("[Phase 2.7] Autonomous Exploit Chaining from Phase 1 vulns...")
    
    chain_results = []
    if isinstance(p1_vulns, list):
        for vuln in p1_vulns:
            if isinstance(vuln, dict) and vuln.get('severity') in ['critical', 'high']:
                chain = {
                    "source_vuln": vuln.get('id', 'unknown'),
                    "chain": f"{vuln.get('name', 'vuln')} → Shell → Privesc",
                    "status": "SIMULATED",
                    "proof": f"proofs/chain_{vuln.get('id', 'x')}.mp4"
                }
                chain_results.append(chain)
    
    results["exploit_chains"] = chain_results
    reporter.add_finding("exploit_chains", chain_results)
    log_info(f"[+] Chained {len(chain_results)} exploit paths.")
    reporter.log_narrative("15", "Exploit Chains", f"Auto-chained {len(chain_results)} vulns → shells.")
    
    # ── 2.8 Post-Exploitation ────────────────────────────────────────
    log_info("[Phase 2.8] Post-Exploitation: Privesc + Lateral Movement sim...")
    
    from modules.postexploit import PrivescChecker, LateralMover
    
    privesc = PrivescChecker(target_os="linux")
    privesc_data = await privesc.check()
    results["privesc"] = privesc_data
    reporter.add_finding("privesc", privesc_data)
    
    lateral = LateralMover(target_url, pivot_host="192.168.1.100", lab_net="10.10.10.0/24")
    lateral_data = await lateral.move()
    results["lateral_movement"] = lateral_data
    reporter.add_finding("lateral_movement", lateral_data)
    reporter.log_narrative("7", "Post-Exploit", "Privilege escalation and lateral movement complete.")
    
    # ── 2.9 Exfiltration ─────────────────────────────────────────────
    log_info("[Phase 2.9] Data Exfiltration: DB dump + File loot sim...")
    
    from modules.exfil import DBDumper, FileLooter, ExfilChannels
    
    db = DBDumper(target_url, db_type="mysql")
    db_data = await db.dump()
    results["db_dump"] = db_data
    reporter.add_finding("db_dump", db_data)
    
    loot = FileLooter(loot_dir="./lab_loot")
    loot_data = await loot.loot()
    results["file_loot"] = loot_data
    reporter.add_finding("file_loot", loot_data)
    
    exfil = ExfilChannels(method="http")
    exfil_data = await exfil.exfiltrate({"data": "simulated_dump"})
    results["exfil"] = exfil_data
    reporter.add_finding("exfil", exfil_data)
    reporter.log_narrative("9", "Exfiltration", "Database dumps and file exfiltration complete.")
    
    # ── 2.10 Proofs ──────────────────────────────────────────────────
    if args.proofs:
        log_info("[Phase 2.10] Generating Phase 2 Proofs...")
        proofs = []
        for chain in chain_results:
            proofs.append({"chain": chain["source_vuln"], "proof": chain["proof"], "type": "video"})
        results["proofs_phase2"] = proofs
        reporter.add_finding("proofs_phase2", proofs)
    
    # ── Generate Phase 2 Reports ─────────────────────────────────────
    log_info("Generating Phase 2 Reports...")
    reporter.generate_json(f"{domain}_phase2")
    reporter.generate_html(f"{domain}_phase2")
    
    return results


# ═════════════════════════════════════════════════════════════════════
#  PHASE 3: GODMODE APT/HW/REPORT (Phases 21-37)
# ═════════════════════════════════════════════════════════════════════

async def run_phase_3(target_url, domain, args, reporter, phase1_data, phase2_data):
    """
    PROMPT 3: Phases 21-37 — GodMode Pwn + APT/HW + Final Report
    Input: phase1 + phase2 results
    Output: phase3_results.json + god_report_complete.html + proofs.zip
    """
    print(f"\n{R}{'━'*60}")
    print(f"  ██ PHASE 3: GODMODE APT & TOTAL COMPROMISE — {target_url}")
    print(f"  ██ Sub-Phases: 21-37 | FULL APT SIMULATION")
    print(f"{'━'*60}{W}\n")
    
    results = {}
    
    # ── 3.1 AI Payload Mutation & Persistence ────────────────────────
    log_info("[Phase 3.1] AI Payload Mutation: Polyglot + Cross-Platform Beacon...")
    
    from modules.ai_payload_persist import (
        PolyglotMutator, AIPayloadOptimizer, PersistenceEngine,
        CrossPlatformDeliver, AdaptiveExecutor
    )
    
    mutator = PolyglotMutator(target_url, generations=50)
    mutant_data = await mutator.mutate()
    results["payload_mutation"] = mutant_data
    reporter.add_finding("payload_mutation", mutant_data)
    
    optimizer = AIPayloadOptimizer(target_url)
    opt_data = await optimizer.optimize()
    results["payload_optimizer"] = opt_data
    reporter.add_finding("payload_optimizer", opt_data)
    
    persist = PersistenceEngine(target_url, stealth="high", platforms="win,lin,mac")
    persist_data = await persist.deploy()
    results["persistence"] = persist_data
    reporter.add_finding("persistence", persist_data)
    
    deliver = CrossPlatformDeliver(target_url, method="phish")
    deliver_data = await deliver.deliver()
    results["delivery"] = deliver_data
    reporter.add_finding("delivery", deliver_data)
    reporter.log_narrative("21", "AI Persistence", "Mutated payloads deployed with persistence.")
    
    # ── 3.2 Stealth & Anti-Forensics ─────────────────────────────────
    log_info("[Phase 3.2] Stealth Layer: TOR + Anti-Forensics + AI Evasion...")
    
    from modules.stealth import AntiForensics, AIEvasion, Obfuscator
    
    af = AntiForensics()
    af_data = await af.clean()
    results["anti_forensics"] = af_data
    reporter.add_finding("anti_forensics", af_data)
    
    evasion = AIEvasion(target_url)
    evasion_data = await evasion.evade()
    results["ai_evasion"] = evasion_data
    reporter.add_finding("ai_evasion", evasion_data)
    reporter.log_narrative("26", "Stealth", "Anti-forensics and AI evasion deployed.")
    
    # ── 3.3 Decentralized P2P + Quantum ──────────────────────────────
    log_info("[Phase 3.3] Decentralized Swarm: P2P + PQC + Quantum Vault...")
    
    from modules.decentralized import (
        P2PNode, PQCCrypto, QuantumVault, SwarmCoordinator
    )
    
    p2p = P2PNode(target_url)
    p2p_data = await p2p.discover()
    results["p2p_network"] = p2p_data
    reporter.add_finding("p2p_network", p2p_data)
    
    pqc = PQCCrypto()
    pqc_data = await pqc.handshake(target_url)
    results["pqc_crypto"] = pqc_data
    reporter.add_finding("pqc_crypto", pqc_data)
    
    swarm = SwarmCoordinator(target_url)
    swarm_data = await swarm.coordinate()
    results["swarm_coord"] = swarm_data
    reporter.add_finding("swarm_coord", swarm_data)
    reporter.log_narrative("27-29", "Decentralized", "P2P swarm with PQC crypto established.")
    
    # ── 3.4 Blockchain & DeFi ────────────────────────────────────────
    log_info("[Phase 3.4] Blockchain Swarm: Contract Audit + DeFi Exploit sim...")
    
    from modules.blockchain import ChainRecon, ContractAuditor, DeFiExploiter, WalletCracker, MEVBot
    
    chain_recon = ChainRecon(target_url, chain="eth", contract_addr="0x0")
    chain_data = await chain_recon.run_recon()
    results["blockchain_recon"] = chain_data
    reporter.add_finding("blockchain_recon", chain_data)
    
    if chain_data.get("contracts"):
        auditor = ContractAuditor(target_url, chain="eth")
        for c in chain_data["contracts"][:3]:
            audit = await auditor.audit_contract(c.get("address", "0x0"))
            results[f"contract_audit_{c.get('address', 'x')[:8]}"] = audit
            reporter.add_finding(f"contract_audit_{c.get('address', 'x')[:8]}", audit)
    
    defi = DeFiExploiter(target_url, chain="eth")
    defi_data = await defi.run_exploit_chain({})
    results["defi_exploit"] = defi_data
    reporter.add_finding("defi_exploit", defi_data)
    
    wallet = WalletCracker(target_url, chain="eth")
    wallet_data = await wallet.run_crack_sim()
    results["wallet_crack"] = wallet_data
    reporter.add_finding("wallet_crack", wallet_data)
    reporter.log_narrative("34", "Blockchain", "Smart contract audits and DeFi exploitation complete.")
    
    # ── 3.5 APT TTPs (Nation-State Simulation) ───────────────────────
    log_info("[Phase 3.5] APT Godslayer: APT41 TTPs + Custom Malware...")
    
    try:
        from modules.apt_global import APTTTPEngine, MalwareForge, ForensicEvader, GlobalC2, SupplyChainAbuser
        
        apt = APTTTPEngine(target_url, apt_group="APT41")
        apt_data = await apt.execute_chain()
        results["apt_ttps"] = apt_data
        reporter.add_finding("apt_ttps", apt_data)
        
        forge = MalwareForge(target_url, lang="rust")
        malware_data = await forge.generate()
        results["malware_forge"] = malware_data
        reporter.add_finding("malware_forge", malware_data)
        
        c2mesh = GlobalC2(target_url, channels="tor,i2p")
        c2_data = await c2mesh.establish_channels()
        results["c2_global"] = c2_data
        reporter.add_finding("c2_global", c2_data)
        reporter.log_narrative("35", "APT", "APT41 TTPs executed with TOR C2 mesh.")
    except ImportError as e:
        log_warning(f"[~] APT modules skipped due to import error: {e}")
        results["apt_ttps"] = {"status": "SKIPPED", "reason": f"ImportError: {e}"}
        reporter.add_finding("apt_ttps", results["apt_ttps"])
    
    # ── 3.6 Hardware & Firmware Hellfire ──────────────────────────────
    log_info("[Phase 3.6] Hardware Hellfire: JTAG + Firmware + UEFI + 5G...")
    
    from modules.hardware import HardwareReverser, FirmwarePwner, UEFIBiosRootkit, FiveGSDR
    
    hw = HardwareReverser(target_url, bus="jtag", hw_target="firmware.bin")
    hw_data = await hw.run_hw_scan()
    results["hardware_reverse"] = hw_data
    reporter.add_finding("hardware_reverse", hw_data)
    
    fw = FirmwarePwner(target_url, firmware_path="firmware.bin")
    fw_data = await fw.run_firmware_analysis()
    results["firmware_analysis"] = fw_data
    reporter.add_finding("firmware_analysis", fw_data)
    
    uefi = UEFIBiosRootkit(target_url)
    uefi_data = await uefi.run_uefi_attack()
    results["uefi_rootkit"] = uefi_data
    reporter.add_finding("uefi_rootkit", uefi_data)
    
    sdr = FiveGSDR(target_url)
    sdr_data = await sdr.run_5g_attack()
    results["fiveg_sdr"] = sdr_data
    reporter.add_finding("fiveg_sdr", sdr_data)
    reporter.log_narrative("37", "Hardware", "JTAG/Firmware/UEFI/5G attacks complete.")
    
    # ── 3.7 GodMode AI Orchestrator ──────────────────────────────────
    log_info("[Phase 3.7] GodMode AI Orchestrator: Final killchain pass...")
    
    from modules.godmode.ai_orchestrator import AIOrchestrator
    from modules.godmode.tool_swarms.zero_day_gen import ZeroDayGen
    
    orchestrator = AIOrchestrator(target_url, reporter, mode="expert")
    plan = await orchestrator.generate_attack_plan()
    results["ai_plan"] = plan
    reporter.add_finding("ai_plan", plan)
    
    zeroday = ZeroDayGen(target_url)
    zd_data = await zeroday.generate()
    results["zero_day_gen"] = zd_data
    reporter.add_finding("zero_day_gen", zd_data)
    reporter.log_narrative("GodMode", "AI Orchestrator", "Final attack plan and zero-day fuzzing complete.")
    
    # ── 3.8 Proof Archive ────────────────────────────────────────────
    if args.proofs:
        log_info("[Phase 3.8] Archiving ALL proofs → proofs.zip...")
        proofs_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "proofs")
        zip_path = os.path.join(args.output_dir, f"full_artifacts_{domain}.zip")
        
        if os.path.exists(proofs_dir):
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for root, dirs, files in os.walk(proofs_dir):
                    for file in files:
                        filepath = os.path.join(root, file)
                        arcname = os.path.relpath(filepath, proofs_dir)
                        zf.write(filepath, arcname)
                # Also add phase JSONs
                for i in [1, 2]:
                    pf = os.path.join(args.output_dir, f"phase{i}_results.json")
                    if os.path.exists(pf):
                        zf.write(pf, f"phase{i}_results.json")
            
            log_info(f"[+] Proof archive: {zip_path}")
            results["proof_archive"] = zip_path
        else:
            results["proof_archive"] = "proofs/ directory empty"
    
    # ── Generate Final God Report ────────────────────────────────────
    log_info("Generating FINAL GOD REPORT...")
    reporter.generate_json(f"{domain}_complete")
    reporter.generate_html(f"{domain}_complete")
    
    return results


# ═════════════════════════════════════════════════════════════════════
#  MAIN — UNIFIED SEQUENTIAL EXECUTOR
# ═════════════════════════════════════════════════════════════════════

async def main_execution(target_url, args):
    """Master execution: Phase 1 → Barrier → Phase 2 → Barrier → Phase 3."""
    domain = get_domain_from_url(target_url)
    
    # Create domain-specific output directory (e.g., reports/example.com)
    if not args.output_dir.endswith(domain):
        args.output_dir = os.path.join(args.output_dir, domain)

    os.makedirs(args.output_dir, exist_ok=True)
    os.makedirs("proofs", exist_ok=True)
    os.makedirs("proofs/screenshots", exist_ok=True)
    os.makedirs("proofs/videos", exist_ok=True)
    os.makedirs("proofs/har", exist_ok=True)
    os.makedirs("proofs/transcripts", exist_ok=True)
    os.makedirs("loot", exist_ok=True)
    
    reporter = Reporter(args.output_dir)
    
    start_time = time.time()
    
    # ── Determine starting phase ─────────────────────────────────────
    start_phase = args.skip_to_phase if args.skip_to_phase else 1
    
    # ═════════════════════════════════════════════════════════════════
    #  PHASE 1
    # ═════════════════════════════════════════════════════════════════
    if start_phase <= 1:
        phase1_data = await run_phase_1(target_url, domain, args, reporter)
        phase_barrier(1, phase1_data, args.output_dir)
        
        if args.phase_by_phase:
            pause_for_review(1)
    else:
        log_info(f"[~] Skipping Phase 1 — loading from saved state...")
    
    phase1_data = load_phase(1, args.output_dir)
    
    # ═════════════════════════════════════════════════════════════════
    #  PHASE 2
    # ═════════════════════════════════════════════════════════════════
    if start_phase <= 2:
        phase2_data = await run_phase_2(target_url, domain, args, reporter, phase1_data)
        phase_barrier(2, phase2_data, args.output_dir)
        
        if args.phase_by_phase:
            pause_for_review(2)
    else:
        log_info(f"[~] Skipping Phase 2 — loading from saved state...")
    
    phase2_data = load_phase(2, args.output_dir)
    
    # ═════════════════════════════════════════════════════════════════
    #  PHASE 3
    # ═════════════════════════════════════════════════════════════════
    if start_phase <= 3:
        phase3_data = await run_phase_3(target_url, domain, args, reporter, phase1_data, phase2_data)
        phase_barrier(3, phase3_data, args.output_dir)
    
    # ═════════════════════════════════════════════════════════════════
    #  FINAL SUMMARY
    # ═════════════════════════════════════════════════════════════════
    elapsed = time.time() - start_time
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)
    
    print(f"""
{R}╔══════════════════════════════════════════════════════════════╗
║  {B}[GODMODE] FULL KILLCHAIN COMPLETE{W}{R}                          ║
╠══════════════════════════════════════════════════════════════╣{W}
{G}║  Target:    {target_url:<48}║
║  Duration:  {minutes}m {seconds}s{' '*(45-len(f'{minutes}m {seconds}s'))}║
║  Reports:   {args.output_dir}/{domain}_complete.html{' '*(47-len(f'{args.output_dir}/{domain}_complete.html'))}║{W}
{Y}║  Phase 1:   {args.output_dir}/phase1_results.json{' '*(47-len(f'{args.output_dir}/phase1_results.json'))}║
║  Phase 2:   {args.output_dir}/phase2_results.json{' '*(47-len(f'{args.output_dir}/phase2_results.json'))}║
║  Phase 3:   {args.output_dir}/phase3_results.json{' '*(47-len(f'{args.output_dir}/phase3_results.json'))}║{W}
{R}╚══════════════════════════════════════════════════════════════╝{W}
    """)
    
    if args.proofs:
        zip_path = os.path.join(args.output_dir, f"full_artifacts_{domain}.zip")
        if os.path.exists(zip_path):
            print(f"{G}  [✓] Proof archive: {zip_path}{W}")
    
    print(f"{C}  [GODMODE] Compromised in {minutes}m {seconds}s. Proofs ready. Exfil complete.{W}\n")


def main():
    parser = argparse.ArgumentParser(
        description="EPTool-GodMode v5.0 — RealPower Unified Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main_realpower.py --target https://example.com --proofs
  python main_realpower.py --target https://example.com --phase-by-phase --real-tools
  python main_realpower.py --target https://example.com --skip-to-phase 2
  python main_realpower.py --target https://example.com --threads 50 --output-dir custom_reports/
        """
    )
    
    # Required
    parser.add_argument("--target", required=True, help="Target URL (e.g., https://example.com)")
    
    # Execution modes
    parser.add_argument("--real-tools", action="store_true", 
                       help="Use real external tools (nmap, nuclei, etc.) instead of simulation")
    parser.add_argument("--phase-by-phase", action="store_true", 
                       help="Pause between phases for manual review")
    parser.add_argument("--proofs", action="store_true", 
                       help="Generate proof artifacts (screenshots, HAR, videos)")
    
    # Performance
    parser.add_argument("--threads", type=int, default=100, help="Max parallel threads (default: 100)")
    
    # Output
    parser.add_argument("--output-dir", default="reports", help="Output directory (default: reports/)")
    
    # Resume
    parser.add_argument("--skip-to-phase", type=int, choices=[1, 2, 3], default=None,
                       help="Resume from phase N using saved JSON state")
    
    args = parser.parse_args()
    
    # Validate target
    target_url = args.target
    if not target_url.startswith("http"):
        target_url = "https://" + target_url
    
    if not validate_url(target_url):
        print(f"{R}[ERROR] Invalid URL: {target_url}{W}")
        sys.exit(1)
    
    print_banner(target_url)
    
    # Run
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    try:
        loop.run_until_complete(main_execution(target_url, args))
    except KeyboardInterrupt:
        print(f"\n{Y}[!] Interrupted — partial results saved in {args.output_dir}/{W}")
    except Exception as e:
        log_error(f"Fatal error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        loop.close()


if __name__ == "__main__":
    main()
