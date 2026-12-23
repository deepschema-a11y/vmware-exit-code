"""admins.py - admin accounts without multifactor or owner."""
def weak(accounts):
    return [a["name"] for a in accounts
            if a["role"] == "admin" and (not a.get("mfa") or not a.get("owner"))]

if __name__ == "__main__":
    print(weak([{"name": "devika", "role": "admin", "mfa": True, "owner": "devika"},
                {"name": "svc-old", "role": "admin", "mfa": False}]))
