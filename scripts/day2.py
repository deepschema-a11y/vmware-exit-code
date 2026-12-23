"""day2.py - time each task against what is acceptable."""
def slow(tasks):
    return [n for n, (minutes, limit) in tasks.items() if minutes > limit]

if __name__ == "__main__":
    print(slow({"patch host": (45, 60), "add node": (240, 120), "file restore": (12, 30)}))
