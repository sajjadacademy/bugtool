from utils.logger import log_info, log_error, log_warning

class IAMAbuser:
    def __init__(self, policies):
        self.policies = policies

    def analyze_privesc_paths(self):
        log_info("Analyzing IAM policies for privilege escalation paths")
        findings = []
        for policy in self.policies:
            if "iam:*" in str(policy) or "iam:PassRole" in str(policy):
                findings.append(f"Critical: {policy.get('PolicyName')} allows IAM manipulation/PassRole")
            if "s3:*" in str(policy) and "*" in str(policy.get('Resource')):
                findings.append(f"High: {policy.get('PolicyName')} allows wildcard S3 access")
        return findings

    def generate_escalation_poc(self):
        return {
            "technique": "iam:CreateAccessKey",
            "poc": "aws iam create-access-key --user-name target-user"
        }
