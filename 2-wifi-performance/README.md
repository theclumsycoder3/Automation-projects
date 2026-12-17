# Wi-Fi Performance and Reliability Testing

Measures packet loss, latency and jitter with repeated pings, and records outages.

## Run
Needs Python 3.9+.

```bash
pip install -r requirements.txt
pytest -m "not live"                               # offline tests
pytest --html=report.html --self-contained-html    # all tests, with report
python monitor.py --seconds 60                     # turn Wi-Fi off and on during the run
```

Pytest uses `8.8.8.8` by default; set the `TARGET_HOST` environment variable to change it. For the monitor, use `--host`.

## Pass criteria
Packet loss of 5% or less and average latency of 150 ms or less. These are starting assumptions. See [TEST_STRATEGY.md](TEST_STRATEGY.md).

## Layout
- `wifi/metrics.py`: ping parsing and calculations
- `monitor.py`: interruption monitor that writes `results.csv`
- `tests/test_wifi.py`: test cases

## Limitations
Ping parsing expects English output. Throughput and signal strength are not measured.
