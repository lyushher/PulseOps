
import psutil


def collect_cpu_metrics():
    return {
        "cpu_percent": psutil.cpu_percent(interval=1)
    }
