"""restore_due.py - systems without a recent restore test."""
def due(last_restore_days, limit=90):
    return sorted(k for k, d in last_restore_days.items() if d is None or d > limit)

if __name__ == "__main__":
    print(due({"erp": 30, "files": 200, "print": None}))
