"""signoff.py - waves waiting for owners."""
def waiting(apps):
    return sorted(a for a, s in apps.items() if not s.get("tested_by"))

if __name__ == "__main__":
    print(waiting({"erp": {"tested_by": "finance"}, "badge system": {}}))
