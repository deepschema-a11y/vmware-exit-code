"""rehearsal.py - update estimates from rehearsal timings."""
def update(estimate, rehearsals, margin=1.3):
    return {step: round(max(rehearsals[step]) * margin) if step in rehearsals else est
            for step, est in estimate.items()}

if __name__ == "__main__":
    print(update({"final sync": 15, "boot and fix": 20, "checks": 30},
                 {"final sync": [22, 26], "boot and fix": [12, 14]}))
