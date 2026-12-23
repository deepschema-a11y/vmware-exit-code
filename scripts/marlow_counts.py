"""marlow_counts.py - the invented estate by handling."""
ESTATE = {"ordinary": 228, "unclaimed": 41, "powered_off": 22, "database": 16,
          "appliance": 8, "vendor_bound": 1, "raw_disk": 2}

if __name__ == "__main__":
    total = sum(ESTATE.values())
    print(total, round(ESTATE["ordinary"] / total, 2))
