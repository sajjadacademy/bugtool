from utils.logger import log_info, log_error, log_warning
import time

class C2Infra:
    def __init__(self, profile="malleable", listen_addr="0.0.0.0:443"):
        self.profile = profile
        self.listen_addr = listen_addr
        self.beacons = []

    def start_server_sim(self):
        log_info(f"Starting C2 Server Sim on {self.listen_addr} with profile: {self.profile}")
        # Simulation: Wait for beacon checkins
        return {"status": "Running", "port": self.listen_addr.split(':')[-1], "protocol": "HTTPS"}

    def register_beacon(self, computer_name, ip, stage="Phase 6"):
        beacon_id = f"B-{len(self.beacons) + 1}"
        log_info(f"New Beacon Registered: {beacon_id} from {computer_name} ({ip})")
        self.beacons.append({
            "id": beacon_id,
            "host": computer_name,
            "ip": ip,
            "last_checkin": time.ctime(),
            "status": "Alive",
            "stage": stage
        })
        return beacon_id

    def list_beacons(self):
        return self.beacons

    def generate_malleable_profile(self):
        log_info("Generating Malleable C2 Profile PoC")
        return {
            "http-get": {"uri": "/news/updates", "client": {"header": [{"User-Agent": "Mozilla/5.0"}]}},
            "http-post": {"uri": "/submit", "client": {"id": "session-id"}},
            "jitter": 0.2,
            "sleep": 30
        }
