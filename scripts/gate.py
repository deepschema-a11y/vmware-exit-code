"""gate.py - the next step allowed."""
def next_step(steps, passed):
    for s in steps:
        if s["step"] not in passed:
            return s["step"]
    return None

if __name__ == "__main__":
    print(next_step([{"step": i} for i in range(1, 9)], {1, 2, 4}))
