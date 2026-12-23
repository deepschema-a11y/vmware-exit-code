"""poc_result.py - score the questions."""
def result(questions, outcomes):
    failed = [q for q in questions if outcomes.get(q) != "pass"]
    return "pass" if not failed else "open: " + ", ".join(failed)

if __name__ == "__main__":
    print(result(["P-01", "P-02", "P-03"], {"P-01": "pass", "P-02": "pass"}))
