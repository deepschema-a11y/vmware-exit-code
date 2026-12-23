"""lun_guard.py - no volume presented to both platforms."""
def shared(vmware_luns, new_luns):
    return sorted(set(vmware_luns) & set(new_luns))

if __name__ == "__main__":
    print(shared(["lun1", "lun2"], ["lun3", "lun2"]))
