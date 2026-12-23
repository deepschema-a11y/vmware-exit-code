"""waves.py - order groups by risk, respecting dependencies."""
def waves(groups, deps, size=2):
    done, out = set(), []
    while len(done) < len(groups):
        ready = sorted((g for g in groups if g not in done and set(deps.get(g, [])) <= done),
                       key=lambda g: groups[g])
        if not ready:
            raise ValueError("circular dependency")
        take = ready[:size]
        out.append(take)
        done |= set(take)
    return out

if __name__ == "__main__":
    risk = {"test": 1, "intranet": 2, "files": 2, "directory": 3, "erp": 5}
    print(waves(risk, {"files": ["directory"], "erp": ["directory", "files"]}))
