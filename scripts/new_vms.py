"""new_vms.py - machines that appeared or vanished since last week."""
def changes(old, new):
    return {"added": sorted(set(new) - set(old)), "gone": sorted(set(old) - set(new))}

if __name__ == "__main__":
    print(changes(["a", "b", "c"], ["a", "c", "d"]))
