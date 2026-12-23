"""issues.py - post move issues by cause and age."""
def open_by_cause(issues, today):
    out = {}
    for i in issues:
        if not i.get("closed"):
            out.setdefault(i["cause"], []).append(today - i["opened"])
    return {k: (len(v), max(v)) for k, v in sorted(out.items())}

if __name__ == "__main__":
    print(open_by_cause([{"cause": "driver", "opened": 3}, {"cause": "network", "opened": 8},
                         {"cause": "driver", "opened": 9, "closed": True}], 14))
