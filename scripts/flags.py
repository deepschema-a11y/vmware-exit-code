"""flags.py - mark machines needing special handling."""
def flags(vm):
    out = []
    if vm.get("rdm"): out.append("raw disk")
    if vm.get("shared_disk"): out.append("shared disk")
    if vm.get("vtpm"): out.append("virtual TPM")
    if vm.get("gpu"): out.append("GPU")
    if vm.get("appliance"): out.append("vendor appliance")
    if vm.get("disk_tb", 0) > 2: out.append("large disk")
    if vm.get("snapshots", 0) > 0: out.append("snapshots")
    return out

if __name__ == "__main__":
    print(flags({"vtpm": True, "disk_tb": 4, "snapshots": 3}))
