"""bound.py - software tied to hardware identity."""
def bound(software):
    return [s["name"] for s in software if s.get("bound_to") in {"mac", "cpu", "dongle", "disk"}]

if __name__ == "__main__":
    print(bound([{"name": "cad server", "bound_to": "mac"}, {"name": "wiki"}]))
