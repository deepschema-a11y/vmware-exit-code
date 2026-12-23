"""failtests.py - record each test with what was observed."""
def summary(tests):
    return {t["name"]: ("ok" if t["seconds"] <= t["limit"] and t["data_intact"] else "investigate")
            for t in tests}

if __name__ == "__main__":
    print(summary([{"name": "host power", "seconds": 190, "limit": 300, "data_intact": True},
                   {"name": "disk pull", "seconds": 0, "limit": 60, "data_intact": True},
                   {"name": "switch loss", "seconds": 640, "limit": 120, "data_intact": True}]))
