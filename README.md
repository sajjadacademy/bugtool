# Educational Penetration Testing Tool (EPTool)

**DISCLAIMER: FOR EDUCATIONAL AND AUTHORIZED USE ONLY**

This tool is designed for educational purposes, security research, and authorized penetration testing only. The authors promote ethical hacking and are not responsible for any misuse of this tool. 
**Do not use this tool on targets you do not have explicit usage permission for.**

## Overview
EPTool is a modular framework for conducting security assessments. Phase 1 includes basic reconnaissance capabilities.

## Installation

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

```bash
python main.py -u https://example.com --mode safe
```

### Arguments
- `-u`, `--url`: Target URL.
- `--mode`: `safe` (default) or `expert`.
- `--output`: Output directory for reports (default: `reports/`).

## Features (Phase 1)
- IP Resolution
- WHOIS Lookup
- HTTP Header Analysis
- Basic Tech Stack Detection
- HTML and JSON Reporting
