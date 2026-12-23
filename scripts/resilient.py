"""resilient.py - space available after one node fails."""
def resilient(node_tb, used_tb, copies=2):
    usable_after = (sum(node_tb) - max(node_tb)) / copies
    return used_tb <= usable_after, round(usable_after, 1)

if __name__ == "__main__":
    print(resilient([20, 20, 20, 20], 26), resilient([20, 20, 20, 20], 33))
