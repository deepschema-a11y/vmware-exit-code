"""cloud_cost.py - a monthly estimate for always on machines."""
def monthly(vms, price_vcpu_h, price_gb_h, price_disk_gb, hours=730):
    return round(sum(v["cpu"] * price_vcpu_h * hours + v["mem"] * price_gb_h * hours
                     + v["disk"] * price_disk_gb for v in vms))

if __name__ == "__main__":
    print(monthly([{"cpu": 4, "mem": 16, "disk": 200}] * 50, 0.03, 0.004, 0.08))
