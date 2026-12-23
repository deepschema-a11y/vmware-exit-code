"""exceptions.py - machines built on the old platform without approval."""
def unapproved(vms, freeze_date, approved):
    return [v["name"] for v in vms if v["created"] >= freeze_date and v["name"] not in approved]

if __name__ == "__main__":
    print(unapproved([{"name": "x", "created": "2027-03-01"}, {"name": "y", "created": "2027-05-02"}],
                     "2027-04-01", set()))
