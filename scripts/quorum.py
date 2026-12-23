"""quorum.py - how many failures a cluster survives."""
def survives(nodes, qdevice=False):
    votes = nodes + (1 if qdevice else 0)
    need = votes // 2 + 1
    return votes - need

if __name__ == "__main__":
    for n, q in ((2, False), (2, True), (3, False), (5, False)):
        print(n, q, survives(n, q))
