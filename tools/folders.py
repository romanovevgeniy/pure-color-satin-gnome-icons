#!/usr/bin/env python3
"""Opt-in folder emblems for Nautilus. No daemon or recursive scan."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

HOME = Path.home()
DATA = Path(os.environ.get("XDG_DATA_HOME", HOME/".local/share"))
STATE = Path(os.environ.get("XDG_STATE_HOME", HOME/".local/state"))/"pure-color-satin-gnome-icons"/"folders.json"
ICONS = DATA/"icons/PureColor-Satin-Crisp/512x512/places"
KEY = "metadata::custom-icon-name"
URI = "metadata::custom-icon"
GROUPS = {
    "codex": "codex", "backup": "backup backups", "gnome-backup": "gnome-backup gnome-backups",
    "projects": "projects проекты", "sources": "sources src", "go": "go golang",
    "bruno": "bruno", "monitoring": "monitoring мониторинги", "print": "print",
    "learning": "learning study обучение", "personal": "personal", "sandbox": "sandbox",
    "archive": "archive archives архив", "packages": "packages", "design": "design дизайн",
    "scripts": "scripts", "calendar": "calendar", "git": "git", "cloud": "cloud"
}
NAMES = {name: "folder-"+kind for kind, names in GROUPS.items() for name in names.split()}


def candidates():
    roots = [HOME, HOME/"Documents", HOME/"Документы", HOME/"Projects", HOME/"Проекты"]
    for root in roots:
        if root.is_symlink() or not root.is_dir():
            continue
        for path in sorted(root.iterdir()):
            name = path.name.casefold()
            icon = NAMES.get(name)
            if name.startswith("print-") and len(name)==16 and name[6:].replace("-", "").isdigit():
                icon = "folder-print"
            if icon and not path.is_symlink() and path.is_dir():
                yield path, icon


def metadata(path):
    result = subprocess.run(["gio", "info", "-a", KEY+","+URI, str(path)],
                            capture_output=True, text=True, check=True)
    attrs = {}
    for line in result.stdout.splitlines():
        for key in (KEY, URI):
            if line.strip().startswith(key+":"):
                attrs[key] = line.strip()[len(key)+1:].strip()
    return attrs


def save(records):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=STATE.parent, delete=False) as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    os.replace(f.name, STATE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--apply", action="store_true")
    group.add_argument("--undo", action="store_true")
    args = parser.parse_args()
    records = json.loads(STATE.read_text()) if STATE.exists() else {}
    if args.undo:
        targets = [(Path(p), icon) for p, icon in records.items()]
    else:
        targets = list(candidates())
    for path, icon in targets:
        if not path.is_dir() or path.is_symlink() or path.resolve()!=path:
            continue
        attrs = metadata(path)
        if args.undo:
            if attrs.get(KEY)==icon and not attrs.get(URI):
                subprocess.run(["gio", "set", "-t", "unset", str(path), KEY], check=True)
                print("Reset:", path)
            records.pop(str(path))
            save(records)
            continue
        if attrs:
            print("Keep:", path)
            continue
        print(path, "→", icon)
        if not args.apply:
            continue
        if not (ICONS/(icon+".png")).is_file():
            raise SystemExit("Install the updated Satin theme for this user first.")
        subprocess.run(["gio", "set", "-t", "string", str(path), KEY, icon], check=True)
        records[str(path)] = icon
        save(records)


if __name__ == "__main__":
    main()
