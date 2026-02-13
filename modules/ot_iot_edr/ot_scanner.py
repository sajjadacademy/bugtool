from utils.logger import log_info, log_error, log_warning

class OTScanner:
    def __init__(self, target_ip, protocol="modbus"):
        self.target_ip = target_ip
        self.protocol = protocol

    def scan_modbus(self):
        log_info(f"Simulating Modbus TCP scan on {self.target_ip}:502")
        # Simulation: Return mock PLC coils and registers
        return {
            "device": "Siemens S7-1200",
            "coils": [
                {"address": 0, "status": "ON", "description": "Conveyor Belt Motor"},
                {"address": 1, "status": "OFF", "description": "Emergency Stop"}
            ],
            "holding_registers": [
                {"address": 100, "value": 450, "description": "Temperature Sensor (C)"}
            ]
        }

    def scan_dnp3(self):
        log_info(f"Simulating DNP3 scan on {self.target_ip}:20000")
        return {
            "device": "ABB RTU 560",
            "objects": ["Binary Input 0", "Analog Output 5"]
        }

    def generate_write_payload(self, address, value):
        log_info(f"Generating OT Write Payload for {self.protocol}")
        if self.protocol == "modbus":
            return f"modbus_write --address {address} --value {value} --ip {self.target_ip}"
        return f"dnp3_inject --object {address} --state {value}"
