
import psutil


def collect_network_metrics():
    network = psutil.net_io_counters()

    return {
        "network_sent_bytes": network.bytes_sent,
        "network_received_bytes": network.bytes_recv,
    }
