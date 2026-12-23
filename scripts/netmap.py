"""netmap.py - every source network has a target."""
def unmapped(vm_networks, mapping):
    return sorted({n for nets in vm_networks.values() for n in nets if n not in mapping})

if __name__ == "__main__":
    print(unmapped({"erp": ["VLAN20-App"], "cam": ["CCTV", "VLAN20-App"]},
                   {"VLAN20-App": ("vmbr0", 20)}))
