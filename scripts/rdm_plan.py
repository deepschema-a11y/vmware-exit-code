"""rdm_plan.py - choose handling for a raw disk."""
def plan(shared, size_tb, app_replicates):
    if shared:
        return "new guest cluster"
    if app_replicates:
        return "replicate to new server"
    return "copy into virtual disk" if size_tb <= 2 else "present volume or stage copy"

if __name__ == "__main__":
    for c in ((True, 1, False), (False, 1, False), (False, 8, False)):
        print(plan(*c))
