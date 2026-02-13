import base64
import random
import string
from utils.logger import log_info

class Obfuscator:
    """Provides tools for masking payloads and network traffic patterns."""
    
    def __init__(self):
        pass

    def xor_encode(self, data, key):
        """Standard XOR encoding for payload masking."""
        return "".join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(data))

    def multi_layer_obfuscate(self, payload):
        """Applies multiple layers of encoding: XOR -> Base64."""
        log_info("Stealth: Applying multi-layer obfuscated (XOR + B64)...")
        key = "ept_key"
        xor_encoded = self.xor_encode(payload, key)
        b64_encoded = base64.b64encode(xor_encoded.encode()).decode()
        return b64_encoded

    def generate_junk_headers(self):
        """Generates random noise headers to confuse deep packet inspection (DPI)."""
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "X-App-ID": "".join(random.choices(string.ascii_letters + string.digits, k=16)),
            "X-Traffic-Signature": "".join(random.choices(string.hexdigits, k=32)),
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive"
        }
        return headers

    def inject_as_cookie(self, payload):
        """Simulates embedding an obfuscated payload into a cookie string."""
        obfuscated = self.multi_layer_obfuscate(payload)
        return f"session_token={obfuscated}; theme=dark; lang=en-US"
