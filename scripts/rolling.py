"""rolling.py - order of host moves while keeping capacity."""
def plan(total_hosts, gb_each, load_gb, start=2, target=0.8):
    old, new, steps = total_hosts - start, start, []
    moved = 0.0
    while old > 0:
        movable = min(load_gb - moved, new * gb_each * target - moved)
        moved += max(0, movable)
        remaining = load_gb - moved
        free = 0
        while old - free > 0 and (old - free - 1) * gb_each * target >= remaining:
            free += 1
        if free == 0:
            break
        old, new = old - free, new + free
        steps.append((old, new, round(moved)))
    return steps

if __name__ == "__main__":
    print(plan(total_hosts=11, gb_each=768, load_gb=4200))
