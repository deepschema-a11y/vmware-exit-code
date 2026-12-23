"""features.py - used features without a tested equivalent."""
def missing(used, tested):
    return sorted(f for f in used if tested.get(f) != "pass")

if __name__ == "__main__":
    print(missing({"vmotion", "drs", "ft"}, {"vmotion": "pass", "drs": "partial"}))
