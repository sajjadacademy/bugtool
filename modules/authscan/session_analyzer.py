from http.cookies import SimpleCookie

class SessionAnalyzer:
    def __init__(self, cookies):
        self.cookies = cookies
        self.issues = []

    def analyze(self):
        for cookie in self.cookies:
            name = cookie.name
            
            # Check for Secure flag
            if not cookie.secure:
                self.issues.append({
                    'type': 'Insecure Cookie',
                    'cookie': name,
                    'issue': 'Missing Secure flag (cookie sent over HTTP)'
                })
            
            # Check for HttpOnly flag
            if not cookie.has_nonstandard_attr('HttpOnly') and not cookie.has_nonstandard_attr('httponly'):
                 # Note: standard library cookie handling of HttpOnly can be tricky depending on version
                 # Often it's an attribute
                 if 'httponly' not in cookie._rest and 'HttpOnly' not in cookie._rest:
                    self.issues.append({
                            'type': 'Insecure Cookie',
                            'cookie': name,
                            'issue': 'Missing HttpOnly flag (accessible via JS)'
                    })

            # Check for SameSite
            if not cookie.get('samesite'):
                self.issues.append({
                    'type': 'Insecure Cookie',
                    'cookie': name,
                    'issue': 'Missing SameSite attribute'
                })

        return self.issues
