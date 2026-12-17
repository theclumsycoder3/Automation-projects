import socket
from unittest.mock import patch

import pytest

from netcheck import checks


@pytest.fixture
def server():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        s.listen()
        yield s.getsockname()[1]


def test_open_port(server):
    assert checks.tcp_check("127.0.0.1", server) == "open"


def test_service_down():
    with socket.socket() as s:  # bound but not listening
        s.bind(("127.0.0.1", 0))
        assert checks.tcp_check("127.0.0.1", s.getsockname()[1], 1) in ("refused", "timeout")


@pytest.mark.parametrize("error, expected", [(socket.timeout, "timeout"), (OSError, "error")])
def test_timeout_and_unreachable(error, expected):
    with patch("socket.create_connection", side_effect=error):
        assert checks.tcp_check("10.0.0.1", 80) == expected


def test_dns_resolves_localhost():
    assert "127.0.0.1" in checks.resolve("localhost")


def test_dns_invalid_name():
    assert checks.resolve("no-such-host.invalid") == []


@pytest.mark.parametrize("ip, ok", [("192.168.1.10", True), ("169.254.3.4", False),
                                    ("127.0.0.1", False), ("0.0.0.0", False)])
def test_address_classification(ip, ok):
    assert checks.has_usable_address(ip) is ok


@pytest.mark.live
def test_live_dhcp_address():
    assert checks.has_usable_address(checks.local_ip())


@pytest.mark.live
def test_live_ping():
    assert checks.ping("8.8.8.8")


@pytest.mark.live
def test_live_dns_and_https():
    assert checks.resolve("google.com")
    assert checks.tcp_check("google.com", 443) == "open"
