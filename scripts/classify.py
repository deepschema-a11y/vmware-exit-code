"""classify.py - first pass grouping of an exported inventory."""
import csv, io

def classify(row):
    if row["Power"] == "PoweredOff":
        return "confirm and retire"
    if "Server 2008" in row["GuestOS"] or "Server 2003" in row["GuestOS"]:
        return "rebuild or isolate"
    if float(row["UsedGB"]) > 2000:
        return "large"
    return "standard"

if __name__ == "__main__":
    data = """Name,Power,GuestOS,UsedGB
a,PoweredOn,Windows Server 2022,120
b,PoweredOff,Ubuntu,40
c,PoweredOn,Windows Server 2008 R2,60
d,PoweredOn,Windows Server 2019,5200
"""
    for r in csv.DictReader(io.StringIO(data)):
        print(r["Name"], classify(r))
