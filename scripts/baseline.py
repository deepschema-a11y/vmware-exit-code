"""baseline.py - host settings against your baseline."""
BASE = {"mfa": True, "mgmt_isolated": True, "remote_logs": True, "root_ssh_password": False}

def drift(hosts):
    return {h: [k for k, v in BASE.items() if cfg.get(k) != v]
            for h, cfg in hosts.items() if any(cfg.get(k) != v for k, v in BASE.items())}

if __name__ == "__main__":
    print(drift({"pve1": {"mfa": True, "mgmt_isolated": True, "remote_logs": False,
                          "root_ssh_password": False}}))
