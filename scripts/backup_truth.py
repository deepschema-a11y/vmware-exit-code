"""backup_truth.py - success with nothing protected is failure."""
def suspicious(jobs):
    return [j["name"] for j in jobs if j["status"] == "ok" and (j["vms"] == 0 or j["bytes"] == 0)]

if __name__ == "__main__":
    print(suspicious([{"name": "nightly", "status": "ok", "vms": 0, "bytes": 0},
                      {"name": "weekly", "status": "ok", "vms": 40, "bytes": 9e11}]))
