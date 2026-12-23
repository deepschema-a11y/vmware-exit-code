"""rpo.py - systems whose method cannot meet the target."""
def unmet(systems, method_rpo_minutes):
    return [s["name"] for s in systems if method_rpo_minutes[s["method"]] > s["rpo_minutes"]]

if __name__ == "__main__":
    methods = {"nightly backup": 1440, "storage replica": 15, "db log shipping": 5}
    print(unmet([{"name": "erp", "method": "storage replica", "rpo_minutes": 5},
                 {"name": "files", "method": "nightly backup", "rpo_minutes": 1440}], methods))
