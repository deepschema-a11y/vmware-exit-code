"""refs.py - files that still point at the old management server."""
import os, re

def find(root, pattern=r"vcenter\.[\w.-]+"):
    hits = []
    for d, _, files in os.walk(root):
        for f in files:
            with open(os.path.join(d, f), errors="ignore") as fh:
                if re.search(pattern, fh.read()):
                    hits.append(f)
    return sorted(hits)

if __name__ == "__main__":
    import tempfile
    d = tempfile.mkdtemp()
    open(os.path.join(d, "report.ps1"), "w").write("Connect-VIServer vcenter.marlow.example")
    open(os.path.join(d, "clean.sh"), "w").write("echo ok")
    print(find(d))
