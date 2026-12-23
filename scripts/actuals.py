"""actuals.py - cumulative saving against plan by quarter."""
def cumulative(plan, actual):
    p = a = 0
    out = []
    for x, y in zip(plan, actual):
        p, a = p + x, a + y
        out.append((p, a, a - p))
    return out

if __name__ == "__main__":
    for row in cumulative([-60, -20, 10, 17], [-75, -28, 9, 17]):
        print(row)
