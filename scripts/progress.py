"""progress.py - what has moved, from two name lists."""
def progress(planned, on_new, on_old):
    moved = set(planned) & set(on_new) - set(on_old)
    both = set(on_new) & set(on_old)
    return {"moved": len(moved), "of": len(planned), "running_twice": sorted(both)}

if __name__ == "__main__":
    print(progress(["web1", "app1", "db1"], ["web1", "app1"], ["db1", "app1"]))
