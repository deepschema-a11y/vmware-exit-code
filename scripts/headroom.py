"""headroom.py - can one host fail while one is in maintenance."""
def headroom(hosts, gb_per_host, used_gb, reserve=32):
    out = {}
    for down in (0, 1, 2):
        cap = (hosts - down) * (gb_per_host - reserve)
        out[down] = round(used_gb / cap, 2)
    return out

if __name__ == "__main__":
    print(headroom(hosts=8, gb_per_host=768, used_gb=4200))
