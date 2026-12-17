"""Run a CCAR-F code example and keep its real output (same rule as the ISC2 lessons)."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))

def code(fn, title, intro, note=""):
    path = os.path.join(HERE, "code", fn)
    src = open(path).read().rstrip()
    out = subprocess.run(["python3", "-I", path], capture_output=True, text=True, check=True).stdout.rstrip()
    return {"title": title, "intro": intro, "language": "Python", "code": src, "output": out, "note": note}
