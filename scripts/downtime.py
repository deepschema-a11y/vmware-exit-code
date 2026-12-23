"""downtime.py - outage estimate for cold and warm moves."""
def cold_minutes(used_gb, mb_per_s, fixed=15):
    return round(used_gb * 1024 / mb_per_s / 60 + fixed, 1)

def warm_minutes(change_gb_per_h, hours_since_sync, mb_per_s, fixed=15):
    return round(change_gb_per_h * hours_since_sync * 1024 / mb_per_s / 60 + fixed, 1)

if __name__ == "__main__":
    for gb in (80, 500, 4000):
        print(gb, cold_minutes(gb, 200), warm_minutes(6, 1, 200))
