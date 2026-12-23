"""cpu_base.py - features common to all hosts."""
def common(hosts):
    sets = [set(v) for v in hosts.values()]
    return sorted(set.intersection(*sets))

if __name__ == "__main__":
    print(common({"a": ["avx2", "aes", "avx512"], "b": ["avx2", "aes"]}))
