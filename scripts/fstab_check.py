"""fstab_check.py - entries that depend on device names."""
def risky(fstab):
    return [l.split()[0] for l in fstab.splitlines()
            if l.strip() and not l.startswith("#") and l.split()[0].startswith("/dev/sd")]

if __name__ == "__main__":
    print(risky("UUID=ab12 / ext4 defaults 0 1\n/dev/sdb1 /data xfs defaults 0 2"))
