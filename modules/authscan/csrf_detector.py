class CSRFDetector:
    def __init__(self, forms):
        self.forms = forms
        self.vulnerabilities = []

    def detect(self):
        for form in self.forms:
            # Skip GET forms (usually)
            if form.get('method', '').lower() == 'get':
                continue
            
            # Check for common anti-CSRF token names
            inputs = form.get('inputs', [])
            token_found = False
            for inp in inputs:
                name = inp.get('name', '').lower()
                if any(x in name for x in ['csrf', 'token', 'nonce', '__viewstate']):
                    token_found = True
                    break
            
            if not token_found:
                self.vulnerabilities.append({
                    'type': 'Missing CSRF Token',
                    'url': form.get('action'),
                    'form_inputs': [i.get('name') for i in inputs]
                })

        return self.vulnerabilities
