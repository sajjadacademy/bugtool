from utils.logger import log_info, log_error, log_warning
import os

class CloudEnum:
    def __init__(self, provider, creds_file=None):
        self.provider = provider
        self.creds_file = creds_file

    def enumerate_aws(self):
        log_info("Simulating AWS enumeration (S3, EC2, IAM)")
        return {
            "s3_buckets": ["lab-assets-internal", "backup-logs-2023", "public-website-assets"],
            "ec2_instances": [
                {"id": "i-0abcdef1234567890", "type": "t2.micro", "state": "running"},
                {"id": "i-0fedcba0987654321", "type": "m5.large", "state": "stopped"}
            ],
            "iam_users": ["admin", "developer", "backup-svc"]
        }

    def enumerate_k8s(self, context="minikube"):
        log_info(f"Simulating Kubernetes enumeration for context: {context}")
        return {
            "namespaces": ["default", "kube-system", "dev-app"],
            "pods": [
                {"name": "nginx-pod", "status": "Running"},
                {"name": "privileged-app", "status": "Running", "privileged": True}
            ],
            "secrets": ["db-creds", "api-token", "default-token"]
        }

    def run(self):
        if self.provider == "aws":
            return self.enumerate_aws()
        elif self.provider == "k8s":
            return self.enumerate_k8s()
        return {}
