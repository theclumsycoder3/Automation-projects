import ipaddress
import platform
import socket
import subprocess


def ping(host, timeout=3):
    """True if one ICMP echo gets a reply."""
    system = platform.system()
    if system == "Windows":
        cmd = ["ping", "-n", "1", "-w", str(timeout * 1000), host]
    else:
        wait = timeout * 1000 if system == "Darwin" else timeout
        cmd = ["ping", "-c", "1", "-W", str(wait), host]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 2)
    except subprocess.TimeoutExpired:
        return False
    # Windows can exit 0 on "unreachable", so also require a TTL in the reply
    return r.returncode == 0 and "ttl=" in r.stdout.lower()


def tcp_check(host, port, timeout=3):
    """Return 'open', 'refused', 'timeout' or 'error'."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "open"
    except ConnectionRefusedError:
        return "refused"
    except socket.timeout:
        return "timeout"
    except OSError:
        return "error"


def resolve(hostname):
    """Return the IP addresses for a name, or [] if it does not resolve."""
    try:
        return sorted({info[4][0] for info in socket.getaddrinfo(hostname, None)})
    except socket.gaierror:
        return []


def local_ip():
    """IP of the interface used for outbound traffic (no packet is sent)."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]


def has_usable_address(ip):
    """False for APIPA (169.254.x.x, typical DHCP failure), loopback or 0.0.0.0."""
    a = ipaddress.ip_address(ip)
    return not (a.is_link_local or a.is_loopback or a.is_unspecified)
