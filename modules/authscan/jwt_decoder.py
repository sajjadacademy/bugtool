import json
import base64

class JWTDecoder:
    def __init__(self, token):
        self.token = token
        self.header = {}
        self.payload = {}
        self.signature = ""
        self.issues = []

    def decode(self):
        try:
            parts = self.token.split('.')
            if len(parts) != 3:
                return None
            
            # Add padding if needed
            def decode_part(part):
                padding = '=' * (4 - len(part) % 4)
                return json.loads(base64.urlsafe_b64decode(part + padding))

            self.header = decode_part(parts[0])
            self.payload = decode_part(parts[1])
            self.signature = parts[2]

            # Analysis
            if self.header.get('alg') == 'none':
                self.issues.append("Weak Algorithm: 'none' used!")
            elif self.header.get('alg') == 'HS256':
                self.issues.append("Symmetric Algorithm (HS256) - susceptible to brute force if secret is weak.")

            return {
                'header': self.header,
                'payload': self.payload,
                'issues': self.issues
            }
        except Exception as e:
            return {'error': str(e)}
