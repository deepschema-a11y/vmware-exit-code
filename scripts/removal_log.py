"""removal_log.py - a dated record of hosts removed from VMware."""
def record(log, host, date, cores):
    log.append({"host": host, "removed": date, "cores": cores})
    return sum(e["cores"] for e in log)

if __name__ == "__main__":
    log = []
    print(record(log, "esx01", "2027-06-01", 48), record(log, "esx02", "2027-06-08", 48))
