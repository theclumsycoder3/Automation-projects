import os

import pytest

from wifi.metrics import longest_outage, measure, parse_ping

HOST = os.getenv("TARGET_HOST", "8.8.8.8")


def test_parse_linux():
    m = parse_ping("time=10.0 ms\ntime=20.0 ms\n", 4)
    assert (m["loss_pct"], m["avg_ms"], m["jitter_ms"]) == (50.0, 15.0, 10.0)


def test_parse_windows():
    assert parse_ping("time<1ms TTL=64\ntime=3ms TTL=64", 2)["loss_pct"] == 0


def test_total_loss():
    m = parse_ping("Request timed out.", 3)
    assert m["loss_pct"] == 100 and m["avg_ms"] is None


def test_outage():
    assert longest_outage([True, False, False, True, False], 1) == 2


@pytest.fixture(scope="module")
def live():
    return measure(HOST, 20)


@pytest.mark.live
def test_connectivity(live):
    assert live["received"] > 0


@pytest.mark.live
def test_packet_loss(live):
    assert live["loss_pct"] <= 5


@pytest.mark.live
def test_latency(live):
    assert live["avg_ms"] is not None and live["avg_ms"] <= 150
