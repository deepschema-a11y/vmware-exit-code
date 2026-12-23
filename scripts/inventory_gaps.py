"""inventory_gaps.py - rows missing what planning needs."""
import csv, io

NEEDED = ["Owner", "App", "Window", "Criticality"]

def gaps(rows):
    return {r["Name"]: [k for k in NEEDED if not r.get(k)] for r in rows
            if any(not r.get(k) for k in NEEDED)}

if __name__ == "__main__":
    data = "Name,Owner,App,Window,Criticality\nerp-app,finance,ERP,Sun 22-02,high\nsrv-old7,,,,\n"
    print(gaps(csv.DictReader(io.StringIO(data))))
