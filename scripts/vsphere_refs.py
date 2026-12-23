"""vsphere_refs.py - cluster objects that depend on vSphere."""
def refs(objects):
    return [o["name"] for o in objects if "vsphere" in o.get("provisioner", "").lower()]

if __name__ == "__main__":
    print(refs([{"name": "fast", "provisioner": "csi.vsphere.vmware.com"},
                {"name": "local", "provisioner": "rancher.io/local-path"}]))
