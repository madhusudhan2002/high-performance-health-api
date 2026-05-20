import time
from collections import deque

class Metrics:
    def __init__(self):
        self.request_count = 0
        self.error_count = 0
        self.latencies = deque(maxlen=1000)
        self.start_time = time.time()

    def record_request(self, latency, error=False):
        self.request_count += 1
        self.latencies.append(latency)
        if error:
            self.error_count += 1

    def get_metrics(self):
        total_time = time.time() - self.start_time
        rps = self.request_count / total_time if total_time > 0 else 0

        latencies = list(self.latencies)
        avg_latency = sum(latencies)/len(latencies) if latencies else 0

        return {
            "requests_per_second": round(rps, 2),
            "average_latency_ms": round(avg_latency * 1000, 2),
            "total_requests": self.request_count,
            "errors": self.error_count,
            "success_rate": round(
                ((self.request_count - self.error_count) / self.request_count) * 100, 2
            ) if self.request_count > 0 else 100
        }

metrics = Metrics()