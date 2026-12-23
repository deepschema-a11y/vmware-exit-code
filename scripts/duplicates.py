"""duplicates.py - the same name powered on in two places."""
def live_twice(old, new):
    strip = lambda n: n.replace("-MIGRATED", "")
    return sorted({strip(v) for v in old} & {strip(v) for v in new})

if __name__ == "__main__":
    print(live_twice(["erp-app1-MIGRATED", "web1-MIGRATED"], ["web1", "files1"]))
