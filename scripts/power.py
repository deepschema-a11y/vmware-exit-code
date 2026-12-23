"""power.py - yearly energy and cost from average draw."""
def yearly(watts_per_host, hosts, price_per_kwh, overhead=1.5):
    kwh = watts_per_host * hosts * 8760 / 1000 * overhead
    return round(kwh), round(kwh * price_per_kwh)

if __name__ == "__main__":
    print(yearly(450, 11, 0.18), yearly(480, 8, 0.18))
