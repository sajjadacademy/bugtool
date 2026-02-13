import os
import json
from utils.logger import log_info

class DataAggregator:
    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir

    def aggregate_logs(self):
        aggregated_data = {}
        if not os.path.exists(self.output_dir):
            return aggregated_data

        for filename in os.listdir(self.output_dir):
            if filename.endswith(".json"):
                path = os.path.join(self.output_dir, filename)
                try:
                    with open(path, 'r') as f:
                        data = json.load(f)
                        aggregated_data.update(data)
                except Exception as e:
                    log_info(f"Aggregator: Failed to read {filename}: {e}")
        
        return aggregated_data
