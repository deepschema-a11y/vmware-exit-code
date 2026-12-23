"""retention_gap.py - backups that would become unreadable."""
import datetime

def at_risk(backups, vmware_off, restorable_elsewhere):
    return [b["vm"] for b in backups
            if b["keep_until"] > vmware_off and b["vm"] not in restorable_elsewhere]

if __name__ == "__main__":
    d = datetime.date
    print(at_risk([{"vm": "erp-db", "keep_until": d(2033, 1, 1)},
                   {"vm": "web1", "keep_until": d(2027, 3, 1)}], d(2027, 9, 1), {"web1"}))
