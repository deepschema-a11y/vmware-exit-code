"""exit_check.py - how ready are we to leave the new platform."""
ITEMS = ["disk export tested", "backup restores elsewhere", "config documented", "term end known"]

def open_items(done):
    return [i for i in ITEMS if i not in done]

if __name__ == "__main__":
    print(open_items({"config documented", "term end known"}))
