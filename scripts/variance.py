"""variance.py - planned against actual."""
def variance(plan, actual):
    return {k: round((actual[k] - plan[k]) / plan[k], 2) for k in plan}

if __name__ == "__main__":
    print(variance({"migration": 85, "licences": 90, "hardware": 60},
                   {"migration": 112, "licences": 82, "hardware": 66}))
