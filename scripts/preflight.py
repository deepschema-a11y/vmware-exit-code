"""preflight.py - block a migration that is not ready."""
def preflight(vm):
    problems = []
    if vm["snapshots"]: problems.append("remove snapshots")
    if vm["free_pct"] < 10: problems.append("free space")
    if not vm["local_admin_tested"]: problems.append("test local admin")
    if vm["encrypted"] and not vm["recovery_key"]: problems.append("get recovery key")
    if not vm["backup_verified"]: problems.append("verify backup")
    return problems

if __name__ == "__main__":
    print(preflight({"snapshots": 1, "free_pct": 7, "local_admin_tested": True,
                     "encrypted": True, "recovery_key": False, "backup_verified": True}))
