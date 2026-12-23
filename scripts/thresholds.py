"""thresholds.py - alerts from a metrics sample."""
RULES = {"datastore_used_pct": 80, "disk_p99_ms": 20, "backup_age_h": 26, "cert_days_left_min": 30}

def alerts(m):
    out = []
    for k in ("datastore_used_pct", "disk_p99_ms", "backup_age_h"):
        if m.get(k, float("inf")) > RULES[k]:
            out.append(k)
    if m.get("cert_days_left", 0) < RULES["cert_days_left_min"]:
        out.append("certificate")
    return out

if __name__ == "__main__":
    print(alerts({"datastore_used_pct": 83, "disk_p99_ms": 6, "cert_days_left": 200}))
