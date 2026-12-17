import platform
import re
import subprocess


def parse_ping(output, sent):
    """Compute loss, latency and jitter from ping output (English Windows/Linux)."""
    times = [float(t) for t in re.findall(r"time[=<]\s*([\d.]+)\s*ms", output)]
    received = min(len(times), sent)
    return {
        "sent": sent,
        "received": received,
        "loss_pct": round(100 * (sent - received) / sent, 1),
        "avg_ms": round(sum(times) / len(times), 1) if times else None,
        "max_ms": max(times) if times else None,
        "jitter_ms": round(sum(abs(a - b) for a, b in zip(times, times[1:])) / (len(times) - 1), 1)
        if len(times) > 1 else 0.0,
    }


def measure(host, count=10):
    flag = "-n" if platform.system() == "Windows" else "-c"
    r = subprocess.run(["ping", flag, str(count), host],
                       capture_output=True, text=True, timeout=count * 5 + 5)
    return parse_ping(r.stdout, count)


def longest_outage(samples, interval):
    """Seconds of the longest run of failed probes. samples: list of booleans."""
    worst = run = 0
    for ok in samples:
        run = 0 if ok else run + 1
        worst = max(worst, run)
    return worst * interval
