from agent.main import collect_all_metrics
from agent.collectors.cpu import collect_cpu_metrics
from agent.collectors.memory import collect_memory_metrics
from agent.collectors.disk import collect_disk_metrics
from agent.collectors.network import collect_network_metrics


def test_cpu_metrics():
    metrics = collect_cpu_metrics()

    assert "cpu_percent" in metrics
    assert 0 <= metrics["cpu_percent"] <= 100


def test_memory_metrics():
    metrics = collect_memory_metrics()

    assert "memory_percent" in metrics
    assert 0 <= metrics["memory_percent"] <= 100


def test_disk_metrics():
    metrics = collect_disk_metrics()

    assert "disk_percent" in metrics
    assert 0 <= metrics["disk_percent"] <= 100


def test_network_metrics():
    metrics = collect_network_metrics()

    assert "network_sent_bytes" in metrics
    assert "network_received_bytes" in metrics

    assert metrics["network_sent_bytes"] >= 0
    assert metrics["network_received_bytes"] >= 0


def test_collect_all_metrics():
    metrics = collect_all_metrics()

    expected_fields = {
        "hostname",
        "collected_at",
        "cpu_percent",
        "memory_percent",
        "disk_percent",
        "network_sent_bytes",
        "network_received_bytes",
    }

    assert expected_fields.issubset(metrics.keys())
    assert metrics["hostname"]
    assert metrics["collected_at"]
