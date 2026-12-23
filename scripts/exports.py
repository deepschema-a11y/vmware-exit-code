"""exports.py - exported disks past their delete date."""
def expired(files, today):
    return [f["path"] for f in files if f["delete_after"] < today]

if __name__ == "__main__":
    print(expired([{"path": "/export/erp.vmdk", "delete_after": "2027-04-01"},
                   {"path": "/export/web.vmdk", "delete_after": "2027-09-01"}], "2027-05-01"))
