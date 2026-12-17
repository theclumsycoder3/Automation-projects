# QA Automation Projects

Three small test automation projects covering networking, Wi-Fi reliability and REST APIs.

| Project | What it tests | Tools |
|---|---|---|
| [Network validation](1-network-validation) | Ping, TCP ports, DNS resolution, assigned IP address | Python, Pytest, sockets |
| [Wi-Fi performance](2-wifi-performance) | Packet loss, latency, jitter, interruption and recovery | Python, Pytest |
| [API automation](3-api-automation) | Positive, negative, boundary and schema checks | Java, REST Assured, TestNG, Maven, Postman |

## Getting started

You need Python 3.9+, and for the API project, JDK 17+ and Maven.

```bash
git clone https://github.com/YOUR-USERNAME/qa-automation-projects.git
cd qa-automation-projects
```

### Network validation and Wi-Fi performance

Run these inside `1-network-validation` or `2-wifi-performance`:

```bash
pip install -r requirements.txt
pytest -m "not live"                               # offline tests
pytest --html=report.html --self-contained-html    # all tests, with HTML report
```

To monitor a Wi-Fi interruption, run this in `2-wifi-performance` and turn Wi-Fi off and on while it runs:

```bash
python monitor.py --seconds 60
```

The test strategy is in [TEST_STRATEGY.md](2-wifi-performance/TEST_STRATEGY.md).

### API automation

```bash
cd 3-api-automation
mvn test
```

The Java tests run against a small local mock Users API, so they need no external service. Reports are written to `target/surefire-reports`.

The Postman collection in `3-api-automation/postman` is a separate smoke check against the public JSONPlaceholder API.

## Limitations

- DHCP is checked only through the assigned IP address; DHCP packets are not tested.
- Ping parsing expects English output.
- Live network tests depend on your connection and firewall.

## Author

**Swati Priya**, QA Automation Engineer
