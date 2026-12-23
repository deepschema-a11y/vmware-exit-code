"""antiaffinity.py - pairs that share a host."""
def clashes(placement, keep_apart):
    return [(a, b, placement[a]) for a, b in keep_apart if placement.get(a) == placement.get(b)]

if __name__ == "__main__":
    print(clashes({"dc1": "pve1", "dc2": "pve1", "sql1": "pve2", "sql2": "pve3"},
                  [("dc1", "dc2"), ("sql1", "sql2")]))
