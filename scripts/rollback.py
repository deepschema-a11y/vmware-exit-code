"""rollback.py - what rolling back would cost."""
def advice(writes_since_cutover, app_can_resync, minutes_since, deadline):
    if not writes_since_cutover:
        return "start the source"
    if app_can_resync:
        return "resync data, then start the source"
    return "fix forward" if minutes_since > deadline else "stop users, export new data, start source"

if __name__ == "__main__":
    print(advice(False, False, 20, 60))
    print(advice(True, False, 200, 60))
