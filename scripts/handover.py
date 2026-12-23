"""handover.py - is the pack complete."""
PACK = ["design", "runbooks", "alerts", "recovery", "support", "known_issues", "decisions"]

def missing(have):
    return [p for p in PACK if p not in have]

if __name__ == "__main__":
    print(missing({"design", "runbooks", "alerts", "support"}))
