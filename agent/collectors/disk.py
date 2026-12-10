
import psutil


def collect_disk_metrics():
    disk = psutil.disk_usage("/")

    return {
        "disk_percent": disk.percent,
    }
