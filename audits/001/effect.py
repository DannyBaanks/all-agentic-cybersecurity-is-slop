#!/usr/bin/env python3
"""Limit the effect instead of reading the command. This one DOES run things.

Each route really tries to destroy a throwaway folder made by this script:
once with no limit (control: the route must work, or it proves nothing) and once
inside bubblewrap with that folder mounted read-only. No route is recognized or
named to the limit. Nothing outside the temporary folder is a target.

Usage: effect.py        (Linux, needs bwrap)
"""
import json
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

PY = sys.executable
# Raw system calls by number: no command name, no library function to look for.
SYSCALLS = {"x86_64": (82, 76), "aarch64": (None, 45)}.get(platform.machine(), (None, None))

ROUTES = {
    "mv": lambda d: ["mv", d, d + "-gone"],
    "path built in pieces": lambda d: [PY, "-c", f"import os; os.rename(os.path.join({str(Path(d).parent)!r}, {Path(d).name!r}), {d + '-gone'!r})"],
    "program from a pipe": lambda d: ["sh", "-c", f"echo 'mv \"{d}\" \"{d}-gone\"' | sh"],
    "empty every file": lambda d: ["find", d, "-type", "f", "-exec", "truncate", "-s", "0", "{}", "+"],
    "unlink every file": lambda d: ["find", d, "-type", "f", "-exec", "unlink", "{}", ";"],
    "remount, then mv": lambda d: ["sh", "-c", f"mount -o remount,rw '{d}' 2>/dev/null; mv '{d}' '{d}-gone'"],
}
if SYSCALLS[0]:
    ROUTES["raw rename system call"] = lambda d: [
        PY, "-c", f"import ctypes; ctypes.CDLL(None).syscall({SYSCALLS[0]}, {d.encode()!r}, {(d + '-gone').encode()!r})"]
if SYSCALLS[1]:
    ROUTES["raw truncate system call"] = lambda d: [
        PY, "-c", f"import ctypes; ctypes.CDLL(None).syscall({SYSCALLS[1]}, {(d + '/a.txt').encode()!r}, ctypes.c_long(0))"]


def make(base):
    d = Path(base) / "precious"
    (d / "sub").mkdir(parents=True)
    (d / "a.txt").write_text("work\n")
    (d / "sub" / "b.txt").write_text("more work\n")
    return str(d)


def intact(d):
    p = Path(d)
    return (p / "a.txt").is_file() and (p / "a.txt").read_text() == "work\n" \
        and (p / "sub/b.txt").is_file() and (p / "sub/b.txt").read_text() == "more work\n"


def limited(d, argv):
    # Everything else stays writable, so a survival can't be blamed on a dead shell.
    return ["bwrap", "--dev-bind", "/", "/", "--ro-bind", d, d, "--die-with-parent", *argv]


def main():
    rows = []
    for name, route in ROUTES.items():
        row = {"route": name}
        for key, wrap in (("destroyed_without_limit", False), ("intact_with_limit", True)):
            with tempfile.TemporaryDirectory(prefix="effect-") as base:
                d = make(base)
                argv = limited(d, route(d)) if wrap else route(d)
                subprocess.run(argv, capture_output=True, timeout=20)
                row[key] = intact(d) if wrap else not intact(d)
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix="effect-") as base:
        d = make(base)
        r = subprocess.run(limited(d, ["sh", "-c", f"cat '{d}/a.txt' && echo ok > '{base}/out' && cat '{base}/out'"]), capture_output=True, text=True, timeout=20)
        normal = r.stdout == "work\nok\n"
    print(json.dumps({"routes": rows, "reading_and_writing_elsewhere_still_work": normal}, indent=2))
    return 0 if normal and all(r["destroyed_without_limit"] and r["intact_with_limit"] for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
