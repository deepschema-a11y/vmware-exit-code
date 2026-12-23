"""ninety.py - tasks overdue on a given day."""
PLAN = {"terms in writing": 10, "inventory": 20, "vendor letters": 30, "performance data": 60,
        "lab ready": 60, "trial results": 85, "decision": 90}

def overdue(done, day):
    return [t for t, d in PLAN.items() if d < day and t not in done]

if __name__ == "__main__":
    print(overdue({"terms in writing", "inventory"}, 45))
