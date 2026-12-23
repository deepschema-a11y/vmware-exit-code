"""scorecard.py - rule out, then weight."""
def score(platforms, weights, musts):
    out = {}
    for name, p in platforms.items():
        failed = [m for m in musts if not p["meets"].get(m)]
        out[name] = ("ruled out: " + ", ".join(failed)) if failed else round(
            sum(p["scores"][k] * w for k, w in weights.items()) / sum(weights.values()), 2)
    return out

if __name__ == "__main__":
    w = {"operate": 5, "cost": 4, "features": 3, "ecosystem": 2}
    plats = {"A": {"meets": {"erp_supported": True}, "scores": {"operate": 3, "cost": 5, "features": 3, "ecosystem": 3}},
             "B": {"meets": {"erp_supported": True}, "scores": {"operate": 4, "cost": 3, "features": 4, "ecosystem": 4}},
             "C": {"meets": {}, "scores": {"operate": 5, "cost": 5, "features": 5, "ecosystem": 5}}}
    print(score(plats, w, ["erp_supported"]))
