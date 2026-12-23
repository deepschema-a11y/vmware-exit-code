"""tree_diff.py - files that differ between two listings."""
def differ(src, dst):
    return {"missing": sorted(set(src) - set(dst)),
            "changed": sorted(k for k in set(src) & set(dst) if src[k] != dst[k])}

if __name__ == "__main__":
    print(differ({"a.xlsx": 10, "b.doc": 5, "c.pdf": 7}, {"a.xlsx": 10, "b.doc": 6}))
