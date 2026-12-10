import socket
from datetime import datetime, timezone

from agent.collectors.cpu import collect_cpu_metrics
from agent.collectors.memory import collect_memory_metrics
from agent.collectors.disk import collect_disk_metrics
from agent.collectors.network import collect_network_metrics


def collect_all_metrics():
    """Collect and aggregate system metrics."""

    metrics = {
        "hostname": socket.gethostname(),
        "collected_at": datetime.now(timezone.utc).isoformat(),
    }

    metrics.update(collect_cpu_metrics())
    metrics.update(collect_memory_metrics())
    metrics.update(collect_disk_metrics())
    metrics.update(collect_network_metrics())

    return metrics


if __name__ == "__main__":
    print(collect_all_metrics())
