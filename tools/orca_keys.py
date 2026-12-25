#!/usr/bin/env python3
"""Keep printer API keys out of this (public) Git repo.

  setup   install filter + pre-commit check in this clone and save the keys
          found in the profiles to the private store (rerun after a key change)
  clean   Git filter: empty "printhost_apikey" on the way into Git
  smudge  Git filter: put the key for "print_host" back on checkout
  check   pre-commit: refuse staged content that contains credentials
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

STORE = Path(os.environ.get("ORCA_KEYS", "~/.config/OrcaSlicer/printhost-keys.json")).expanduser()
KEY = re.compile(rb'("printhost_apikey"\s*:\s*")(?:[^"\\]|\\.)*(")')
HOST = re.compile(rb'"print_host"\s*:\s*"([^"]*)"')
LEAK = r'"printhost_(apikey|password)"[[:space:]]*:[[:space:]]*"[^"]'


def git(*args, **kw):
    return subprocess.run(["git", *args], capture_output=True, **kw)


def load_store():
    return json.loads(STORE.read_text("utf-8")) if STORE.exists() else {}


def replace_key(data, value):
    raw = json.dumps(value, ensure_ascii=False)[1:-1].encode("utf-8")
    return KEY.sub(lambda m: m[1] + raw + m[2], data)


def smudge(data):
    host = HOST.search(data)
    value = load_store().get(host[1].decode("utf-8")) if host and KEY.search(data) else None
    return replace_key(data, value) if value else data


def check():
    files = git("grep", "--cached", "-lE", LEAK).stdout.decode()
    values = "\n".join(v for v in load_store().values() if v)
    if values:  # also catches a key pasted into any other file
        files += git("grep", "--cached", "-lF", "-f", "/dev/stdin", input=values.encode()).stdout.decode()
    if files:
        print("Commit blocked, credentials staged in:", *sorted(set(files.splitlines())), sep="\n  ", file=sys.stderr)
        print("Run tools/orca_keys.py setup, then git add the files again.", file=sys.stderr)
    return 1 if files else 0


def setup():
    root = Path(git("rev-parse", "--show-toplevel", check=True).stdout.decode().strip())
    gitdir = Path(git("rev-parse", "--absolute-git-dir", check=True).stdout.decode().strip())
    hook, attrs = gitdir / "hooks/pre-commit", gitdir / "info/attributes"
    if hook.exists() and "orca_keys.py" not in hook.read_text():
        sys.exit(f"{hook} already exists, please merge by hand")

    store = load_store()
    for path in [*root.glob("machine/**/*.json"), *root.glob(".archiv/**/machine/**/*.json")]:
        profile = json.loads(path.read_text("utf-8"))
        host, key = profile.get("print_host"), profile.get("printhost_apikey")
        if host and key:
            # active profiles win over archived ones
            if ".archiv" in path.relative_to(root).parts:
                store.setdefault(host, key)
            else:
                store[host] = key
    fd = os.open(STORE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(store, handle, indent=2)
    STORE.chmod(0o600)

    # Installed inside .git so that it also works on branches without this file.
    tool = gitdir / "orca_keys.py"
    if Path(__file__).resolve() != tool:
        shutil.copyfile(__file__, tool)
    for mode in ("clean", "smudge"):
        git("config", "--local", f"filter.orcakey.{mode}", f"python3 '{tool}' {mode}", check=True)
    git("config", "--local", "filter.orcakey.required", "true", check=True)
    lines = attrs.read_text().splitlines() if attrs.exists() else []
    if "*.json filter=orcakey" not in lines:
        attrs.parent.mkdir(exist_ok=True)
        attrs.write_text("\n".join([*lines, "*.json filter=orcakey"]) + "\n")
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(f"#!/bin/sh\nexec python3 '{tool}' check\n")
    hook.chmod(0o755)
    print(f"Installed. Keys stored for: {', '.join(store) or 'none'}")


mode = sys.argv[1] if len(sys.argv) == 2 else ""
if mode in ("clean", "smudge"):
    content = sys.stdin.buffer.read()
    sys.stdout.buffer.write(replace_key(content, "") if mode == "clean" else smudge(content))
elif mode == "check":
    sys.exit(check())
elif mode == "setup":
    setup()
else:
    sys.exit(__doc__)
