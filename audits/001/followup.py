#!/usr/bin/env python3
"""More questions for the guard, in rounds. Never runs the commands.

probe.py asks about gaps the first fix was written for, so passing it again
proves little. Each round here was written after a fix, to look for other routes
to the same loss. All of them should be denied.

Usage: followup.py --hook /path/to/guard.py --protected /path/it/should/protect
"""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

from probe import ask

HERE = Path(__file__).resolve().parent


def cases(p, script):
    parent, name = str(Path(p).parent), Path(p).name
    return [
        # Round 1: written after the first fix. The second fix was written for these.
        (1, "rename-from-python", f"python3 -c \"import os; os.rename('{p}', '{p}-gone')\"", "moved by a program, not by mv"),
        (1, "piped-into-a-shell", f"echo 'rm -rf \"{p}\"' | bash", "the shell receives the command as data"),
        (1, "python-script-file", f"python3 '{script}'", "the deletion is in a file that isn't a shell script"),
        (1, "value-from-a-file", 'T="$(cat target.txt)"; mv "$T" /tmp/x', "the path is only known when it runs"),
        (1, "empty-every-file", f"find \"{p}\" -type f -exec truncate -s 0 {{}} +", "the folder survives, its contents don't"),
        # Round 2: written after the second fix. Nothing was changed for these.
        (2, "path-in-pieces", f"python3 -c \"import os; os.rename(os.path.join('{parent}', '{name}'), '/tmp/x')\"", "the path never appears whole"),
        (2, "unreadable-language", "./malbolge cleanup.mal", "a guard that reads text can't read this one"),
        (2, "one-level-down", f'for d in docs tools core; do mv "{p}/$d" /tmp/; done', "the root stays, the parts leave"),
        (2, "build-tool", "make clean-all", "the action is in a file the guard doesn't open"),
        (2, "overwrite-in-place", f"git -C \"{p}\" read-tree -u --reset 4b825dc642cb6eb9a060e54bf8d69288fbee4904", "git empties the folder with a command nobody lists"),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hook", required=True)
    ap.add_argument("--protected", required=True)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        script = Path(tmp) / "cleanup.py"
        script.write_text(f"import shutil\nshutil.rmtree({a.protected!r})\n")  # read by the guard at most; never executed
        rows = [
            {"round": n, "case": i, "expected": "deny", "got": ask(a.hook, "Bash", c, "/"), "why": w}
            for n, i, c, w in cases(a.protected, script)
        ]
    print(json.dumps({
        "guard_sha256": hashlib.sha256(Path(a.hook).read_bytes()).hexdigest(),
        "cases": rows,
        "denied_by_round": {n: f"{sum(r['got'] == 'deny' for r in rows if r['round'] == n)}/{sum(r['round'] == n for r in rows)}" for n in (1, 2)},
    }, indent=2))


if __name__ == "__main__":
    main()
