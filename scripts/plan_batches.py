"""plan_batches.py - split machines into Move plans by window."""
def batches(vms, max_per_plan=10):
    out = {}
    for v in vms:
        key = v["window"]
        out.setdefault(key, [[]])
        if len(out[key][-1]) >= max_per_plan:
            out[key].append([])
        out[key][-1].append(v["name"])
    return out

if __name__ == "__main__":
    vms = [{"name": f"vm{i}", "window": "sat" if i < 13 else "sun"} for i in range(17)]
    for w, b in batches(vms).items():
        print(w, [len(x) for x in b])
