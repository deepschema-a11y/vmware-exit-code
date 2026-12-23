"""coverage.py - tasks only one person can do."""
def single(skills):
    return sorted(t for t, people in skills.items() if len(people) < 2)

if __name__ == "__main__":
    print(single({"restore": ["tom", "devika"], "ceph repair": ["devika"], "node add": []}))
