"""desktop_plan.py - group desktops by handling."""
def plan(desktops):
    out = {"rebuild": 0, "move": 0}
    for d in desktops:
        out["move" if d["persistent"] else "rebuild"] += 1
    return out

if __name__ == "__main__":
    print(plan([{"persistent": False}] * 120 + [{"persistent": True}] * 15))
