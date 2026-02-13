from utils.logger import log_info, log_error
import smtplib
from email.mime.text import MIMEText

class PhishingEmailSender:
    def __init__(self, smtp_server=None, smtp_port=587, user=None, password=None):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.user = user
        self.password = password

    def send_phishing_email(self, target_email, phishing_url, sender="admin@internal-security.com"):
        log_info(f"Phishing: Preparing email for {target_email}...")
        
        body = f"""
        Dear User,

        An unusual login attempt was detected from a new device.
        Please verify your account immediately at: {phishing_url}

        Security Team
        """
        
        msg = MIMEText(body)
        msg['Subject'] = "Security Alert: Verify Your Account"
        msg['From'] = sender
        msg['To'] = target_email

        if not self.smtp_server:
            log_info(f"Phishing: [SIMULATION] Email would be sent to {target_email} from {sender}")
            log_info(f"Phishing: [SIMULATION] Content: {body}")
            return True

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.user, self.password)
                server.send_message(msg)
            log_info(f"Phishing: Email sent successfully to {target_email}")
            return True
        except Exception as e:
            log_error(f"Phishing: Failed to send email: {e}")
            return False
