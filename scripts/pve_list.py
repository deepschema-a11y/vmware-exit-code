"""pve_list.py - list VMs from an API response."""
def rows(resources):
    return sorted((r["node"], r["name"], r["status"]) for r in resources if r["type"] == "qemu")

if __name__ == "__main__":
    sample = [{"type": "qemu", "node": "pve1", "name": "web1", "status": "running"},
              {"type": "storage", "node": "pve1"},
              {"type": "qemu", "node": "pve2", "name": "app1", "status": "stopped"}]
    for r in rows(sample):
        print(*r)
