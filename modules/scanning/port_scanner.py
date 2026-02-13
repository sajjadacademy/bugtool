import asyncio
import socket
import nmap
from utils.logger import log_info, log_error, log_warning

class PortScanner:
    def __init__(self, target, ports="top100", threads=50):
        self.target = target
        self.ports_arg = ports
        self.threads = threads
        self.open_ports = []
        self.nm = nmap.PortScanner()
        
    async def scan_port(self, port):
        """
        Scans a single port using asyncio.
        """
        try:
            conn = asyncio.open_connection(self.target, port)
            reader, writer = await asyncio.wait_for(conn, timeout=1)
            self.open_ports.append(port)
            writer.close()
            await writer.wait_closed()
            return port
        except:
            return None

    async def run_async_scan(self, ports):
        """
        Runs the async scan on a list of ports.
        """
        log_info(f"Starting async TCP scan on {len(ports)} ports...")
        tasks = []
        # Chunk ports to respect concurrency limits roughly
        semaphore = asyncio.Semaphore(self.threads)

        async def sem_scan(port):
            async with semaphore:
                return await self.scan_port(port)

        for port in ports:
            tasks.append(sem_scan(port))
        
        await asyncio.gather(*tasks)
        log_info(f"Async scan finished. Found {len(self.open_ports)} open ports.")

    def run(self):
        """
        Main entry point for port scanning.
        """
        # Define port range
        if self.ports_arg == "top100":
            ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1433, 3306, 3389, 5900, 8080, 8443] # truncated list for demo
            # Expand to real top 100 if needed, or use a generator
            ports = list(range(1, 101)) # valid simple range for top 100 low ports
        elif self.ports_arg == "full":
            ports = list(range(1, 65536))
        else:
            # Default fallback
             ports = list(range(1, 1025))

        # Check for Nmap availability
        try:
            self.nm.nmap_version()
            has_nmap = True
            log_info("Nmap detected. Using Nmap for service detection on found ports.")
        except:
            has_nmap = False
            log_warning("Nmap not found. Falling back to basic async TCP scan.")

        # Run Async Scan first to find open ports quickly
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(self.run_async_scan(ports))
        loop.close()

        results = {
            "open_ports": sorted(self.open_ports),
            "services": {}
        }

        # If Nmap is available, version scan the open ports
        if has_nmap and self.open_ports:
            ports_str = ",".join(map(str, self.open_ports))
            log_info(f"Running Nmap version scan on ports: {ports_str}")
            try:
                self.nm.scan(self.target, ports=ports_str, arguments='-sV -T4')
                if self.target in self.nm.all_hosts():
                    for proto in self.nm[self.target].all_protocols():
                        lport = self.nm[self.target][proto].keys()
                        for port in lport:
                            service = self.nm[self.target][proto][port]
                            results["services"][port] = {
                                "name": service.get('name', 'unknown'),
                                "product": service.get('product', ''),
                                "version": service.get('version', ''),
                                "state": service.get('state', 'unknown')
                            }
            except Exception as e:
                log_error(f"Nmap scan failed: {e}")

        return results
