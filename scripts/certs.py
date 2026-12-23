"""certs.py - certificates close to expiry."""
def soon(certs, today, days=45):
    import datetime
    return [n for n, d in certs.items()
            if (datetime.date.fromisoformat(d) - today).days <= days]

if __name__ == "__main__":
    import datetime
    print(soon({"pve1": "2027-03-01", "pbs": "2028-01-01"}, datetime.date(2027, 2, 1)))
