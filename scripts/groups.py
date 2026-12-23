"""groups.py - connected machines from observed pairs."""
def groups(edges):
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in edges:
        parent[find(a)] = find(b)
    out = {}
    for x in parent:
        out.setdefault(find(x), []).append(x)
    return sorted(sorted(g) for g in out.values())

if __name__ == "__main__":
    print(groups([("web1", "app1"), ("app1", "db1"), ("print", "ad1"), ("web2", "app1")]))
