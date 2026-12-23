"""cores.py - licensable cores with a per processor minimum."""
def licensable(hosts, minimum=16):
    return sum(sockets * max(cores, minimum) for sockets, cores in hosts)

if __name__ == "__main__":
    hosts = [(2, 12)] * 4 + [(2, 24)] * 4 + [(1, 32)] * 3
    physical = sum(s * c for s, c in hosts)
    print(physical, licensable(hosts))
