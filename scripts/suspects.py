"""suspects.py - first guesses from a few facts."""
def suspects(f):
    out = []
    if f.get("disk_bus") in {"ide", "sata"}: out.append("emulated disk controller")
    if f.get("nic") == "e1000": out.append("emulated network card")
    if f.get("rebuild_running"): out.append("storage rebuild")
    if f.get("balloon_gb", 0) > 0: out.append("memory reclaimed from guest")
    return out or ["measure further"]

if __name__ == "__main__":
    print(suspects({"disk_bus": "sata", "nic": "virtio", "balloon_gb": 3}))
