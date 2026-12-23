"""paths.py - group workloads by intended path."""
def group(vms):
    out = {}
    for v in vms:
        if v["vendor_requires_vmware"]:
            path = "stay for now"
        elif v["retiring_within_months"] <= 12:
            path = "leave in place and retire"
        elif v["saas_replacement"]:
            path = "replace"
        else:
            path = "migrate"
        out.setdefault(path, []).append(v["name"])
    return out

if __name__ == "__main__":
    base = {"vendor_requires_vmware": False, "retiring_within_months": 99, "saas_replacement": False}
    print(group([{**base, "name": "wms-db", "vendor_requires_vmware": True},
                 {**base, "name": "old-intranet", "retiring_within_months": 6},
                 {**base, "name": "mail-relay", "saas_replacement": True},
                 {**base, "name": "erp-app"}]))
