"""reuse.py - which existing hosts could be kept."""
def reuse(hosts, supported_models):
    keep = [h["name"] for h in hosts if h["model"] in supported_models]
    return keep, [h["name"] for h in hosts if h["name"] not in keep]

if __name__ == "__main__":
    hs = [{"name": "esx01", "model": "R750"}, {"name": "esx09", "model": "R630"}]
    print(reuse(hs, {"R750", "R760"}))
