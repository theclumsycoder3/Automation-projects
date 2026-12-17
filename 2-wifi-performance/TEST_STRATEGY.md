# Wi-Fi test strategy

| Scenario | How | Pass criteria |
|---|---|---|
| Connectivity | pytest | at least one reply |
| Packet loss | pytest, 20 pings | 5% or less |
| Latency | pytest, 20 pings | average 150 ms or less |
| Interruption and recovery | monitor.py, toggle Wi-Fi | replies resume after reconnect |
| Distance / band | monitor.py near, far, 2.4 and 5 GHz | compare and record |

Thresholds are starting assumptions; adjust for your network.

## Observations (fill in from your own runs)
| Date | Condition | Loss % | Avg ms | Notes |
|---|---|---|---|---|
