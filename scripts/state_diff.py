"""state_diff.py - services and mounts that changed."""
def diff(before, after):
    return {k: {"lost": sorted(set(before[k]) - set(after.get(k, []))),
                "new": sorted(set(after.get(k, [])) - set(before[k]))} for k in before}

if __name__ == "__main__":
    print(diff({"services": ["sql", "agent", "backup"], "mounts": ["C", "D", "E"]},
               {"services": ["sql", "agent"], "mounts": ["C", "D", "E"]}))
