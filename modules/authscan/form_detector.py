from urllib.parse import urljoin

class FormDetector:
    def __init__(self, crawled_forms):
        self.crawled_forms = crawled_forms
        self.login_forms = []
        self.register_forms = []

    def detect(self):
        for form in self.crawled_forms:
            action = form.get('action', '').lower()
            inputs = form.get('inputs', [])
            input_names = [inp.get('name', '').lower() for inp in inputs]
            
            # Heuristics for Login Forms
            if any(keyword in action for keyword in ['login', 'signin', 'auth']):
                self.login_forms.append(form)
                continue
            
            if 'password' in input_names and any(name in input_names for name in ['user', 'username', 'email', 'login']):
                 # It probably is a login form if it has user + pass fields
                 # But exclude registration if possible
                 if not any(keyword in action for keyword in ['register', 'signup']):
                     self.login_forms.append(form)

        return self.login_forms
