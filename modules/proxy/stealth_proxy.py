import http.server
import socketserver
import requests
import threading
from utils.logger import log_info, log_error, log_warning

class StealthProxyHandler(http.server.BaseHTTPRequestHandler):
    target_url = None
    reporter = None

    def do_GET(self):
        log_info(f"Proxy: Intercepted GET request for {self.path}")
        self._proxy_request("GET")

    def do_POST(self):
        log_info(f"Proxy: Intercepted POST request for {self.path}")
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        log_info(f"Proxy: POST data: {post_data[:100]}...")
        self._proxy_request("POST", post_data)

    def _proxy_request(self, method, data=None):
        if not self.target_url:
            self.send_error(500, "Proxy target not set")
            return

        url = f"{self.target_url}{self.path}"
        headers = {k: v for k, v in self.headers.items() if k.lower() != 'host'}
        
        try:
            if method == "GET":
                resp = requests.get(url, headers=headers, verify=False)
            else:
                resp = requests.post(url, headers=headers, data=data, verify=False)

            self.send_response(resp.status_code)
            for k, v in resp.headers.items():
                if k.lower() not in ['content-encoding', 'transfer-encoding', 'content-length']:
                    self.send_header(k, v)
            self.end_headers()
            self.wfile.write(resp.content)
            
            if self.reporter:
                self.reporter.add_finding("proxy_log", {
                    "method": method,
                    "path": self.path,
                    "status": resp.status_code,
                    "timestamp": self.date_time_string()
                })

        except Exception as e:
            log_error(f"Proxy: Request forwarding failed: {e}")
            self.send_error(502, f"Bad Gateway: {e}")

class StealthProxy:
    def __init__(self, target_url, port=8080, reporter=None):
        self.target_url = target_url
        self.port = port
        self.reporter = reporter
        self.server = None

    def start(self):
        StealthProxyHandler.target_url = self.target_url
        StealthProxyHandler.reporter = self.reporter
        
        def run_server():
            with socketserver.TCPServer(("", self.port), StealthProxyHandler) as httpd:
                self.server = httpd
                log_info(f"Proxy: Stealthy Reverse Proxy started on port {self.port}")
                httpd.serve_forever()

        self.thread = threading.Thread(target=run_server, daemon=True)
        self.thread.start()

    def stop(self):
        if self.server:
            self.server.shutdown()
            log_info("Proxy: Stealthy Reverse Proxy stopped")
