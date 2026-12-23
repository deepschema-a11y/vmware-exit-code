"""usable.py - rough usable capacity."""
def ceph_usable(nodes, tb_per_node, copies=3, fill=0.75):
    one_down = (nodes - 1) * tb_per_node / copies
    return round(one_down * fill, 1)

def zfs_mirror(tb_per_node, fill=0.8):
    return round(tb_per_node / 2 * fill, 1)

if __name__ == "__main__":
    print(ceph_usable(3, 15.4), ceph_usable(5, 15.4), zfs_mirror(15.4))
