"""lag_gate.py - only switch when the replica has caught up."""
def ready(lag_seconds, writes_stopped, checks_ok):
    return writes_stopped and checks_ok and lag_seconds == 0

if __name__ == "__main__":
    print(ready(0, True, True), ready(4, True, True))
