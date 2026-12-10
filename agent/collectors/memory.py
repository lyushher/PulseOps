
import psutil


def collect_memory_metrics():
    memory = psutil.virtual_memory()

    return {
        "memory_percent": memory.percent,
    }
