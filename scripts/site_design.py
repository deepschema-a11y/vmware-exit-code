"""site_design.py - a first suggestion, to be argued with."""
def suggest(outage_cost_per_hour, onsite_it, wan_reliable):
    if outage_cost_per_hour > 5000:
        return "clustered pair with quorum device"
    if not onsite_it and not wan_reliable:
        return "replicated pair"
    return "single host, spare and tested restore"

if __name__ == "__main__":
    print(suggest(12000, False, True))
    print(suggest(300, False, False))
