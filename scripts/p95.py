"""p95.py - percentile of measured use."""
def p95(xs):
    s = sorted(xs)
    return s[min(len(s) - 1, int(0.95 * len(s)))]

if __name__ == "__main__":
    import random
    random.seed(7)
    cpu = [random.betavariate(2, 8) * 100 for _ in range(2000)]
    print(round(sum(cpu) / len(cpu), 1), round(p95(cpu), 1), round(max(cpu), 1))
