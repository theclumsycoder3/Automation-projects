"""Repeated probes to a CSV. Turn Wi-Fi off and on during a run to measure recovery."""
import argparse
import csv
import time
from datetime import datetime

from wifi.metrics import longest_outage, measure

p = argparse.ArgumentParser()
p.add_argument("--host", default="8.8.8.8")
p.add_argument("--seconds", type=int, default=60)
p.add_argument("--out", default="results.csv")
a = p.parse_args()

samples, start = [], time.time()
with open(a.out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["timestamp", "ok", "latency_ms"])
    while time.time() - start < a.seconds:
        t = time.time()
        try:
            m = measure(a.host, 1)
        except Exception:
            m = {"received": 0, "avg_ms": None}
        ok = m["received"] == 1
        samples.append(ok)
        w.writerow([datetime.now().isoformat(timespec="seconds"), ok, m["avg_ms"]])
        f.flush()
        print("OK " if ok else "LOST", m["avg_ms"])
        time.sleep(max(0, 1 - (time.time() - t)))

interval = (time.time() - start) / len(samples)
print(f"Probes: {len(samples)}, lost: {samples.count(False)}, "
      f"longest outage: about {longest_outage(samples, interval):.1f}s")
