"""compare_io.py - flag a result that is worse than the baseline."""
def worse(base, new, tolerance=0.10):
    out = []
    if new["iops"] < base["iops"] * (1 - tolerance):
        out.append("iops")
    if new["p99_ms"] > base["p99_ms"] * (1 + tolerance):
        out.append("latency")
    return out

if __name__ == "__main__":
    print(worse({"iops": 42000, "p99_ms": 4.1}, {"iops": 45500, "p99_ms": 7.8}))
