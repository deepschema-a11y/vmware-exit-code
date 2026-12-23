"""erp_clock.py - did the night finish before the rollback deadline."""
def margin(events, deadline):
    return deadline - max(t for _, t in events)

if __name__ == "__main__":
    print(margin([("stop users", 0), ("switch db", 40), ("fix rule", 160), ("owner sign off", 195)], 240))
