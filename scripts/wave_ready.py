"""wave_ready.py - six yes or no answers before a wave."""
Q = ["backup", "owner", "rehearsed", "deadline", "cluster", "decider"]

def ready(answers):
    no = [q for q in Q if not answers.get(q)]
    return ("go", []) if not no else ("no go", no)

if __name__ == "__main__":
    print(ready({q: True for q in Q}))
    print(ready({"backup": True, "owner": True, "cluster": True}))
