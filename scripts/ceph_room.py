"""ceph_room.py - can the cluster rebuild after losing a node."""
def can_rebuild(nodes, raw_per_node, used_raw, full_ratio=0.85):
    remaining = (nodes - 1) * raw_per_node
    return nodes > 3 and used_raw <= remaining * full_ratio, round(used_raw / remaining, 2)

if __name__ == "__main__":
    print(can_rebuild(3, 30, 40), can_rebuild(5, 30, 70), can_rebuild(5, 30, 110))
