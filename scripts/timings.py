"""timings.py - actual against planned minutes."""
def overrun(steps):
    return {n: a - p for n, p, a in steps if a > p * 1.2}

if __name__ == "__main__":
    print(overrun([("stop", 10, 9), ("final sync", 15, 34), ("checks", 30, 31)]))
