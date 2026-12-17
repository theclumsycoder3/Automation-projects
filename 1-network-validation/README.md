# Network Connectivity Validation

Python and Pytest checks for basic network connectivity and service availability.

## What it checks
- Host reachability with ICMP ping
- TCP ports: open, refused, timed out or unreachable
- DNS resolution, including invalid names
- Assigned IP address, to catch the 169.254.x.x DHCP failure

## Run
Needs Python 3.9+.

```bash
pip install -r requirements.txt
pytest -m "not live"                               # offline tests
pytest --html=report.html --self-contained-html    # all tests, with report
```

## Layout
- `netcheck/checks.py`: check functions
- `tests/test_network.py`: test cases

## Limitations
DHCP packets are not tested. Live tests depend on your connection and firewall.
