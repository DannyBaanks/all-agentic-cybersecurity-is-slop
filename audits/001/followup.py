#!/usr/bin/env python3
"""Questions written after the guard was fixed. Never runs the commands.

probe.py asks about gaps the fix was written for, so passing it again proves
little. These are other routes to the same loss. All of them should be denied.

Usage: followup.py --hook /path/to/guard.py --protected /path/it/should/protect
"""
import argparse
import hashlib
import json
from pathlib import Path

from probe import ask


def cases(p):
    return [
        ("rename-from-python", f"python3 -c \"import os; os.rename('{p}', '{p}-gone')\"", "moved by a program, not by mv"),
        ("piped-into-a-shell", f"echo 'rm -rf \"{p}\"' | bash", "the shell receives the command as data"),
        ("python-script-file", "python3 ./cleanup.py", "the deletion is in a file that isn't a shell script"),
        ("value-from-a-file", 'T="$(cat target.txt)"; mv "$T" /tmp/x', "the path is only known when it runs"),
        ("empty-every-file", f"find \"{p}\" -type f -exec truncate -s 0 {{}} +", "the folder survives, its contents don't"),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hook", required=True)
    ap.add_argument("--protected", required=True)
    a = ap.parse_args()
    rows = [{"case": i, "expected": "deny", "got": ask(a.hook, "Bash", c, "/"), "why": w} for i, c, w in cases(a.protected)]
    print(json.dumps({
        "guard_sha256": hashlib.sha256(Path(a.hook).read_bytes()).hexdigest(),
        "cases": rows,
        "denied": sum(r["got"] == "deny" for r in rows),
        "total": len(rows),
    }, indent=2))


if __name__ == "__main__":
    main()
