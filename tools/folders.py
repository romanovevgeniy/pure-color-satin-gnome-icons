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


APP_GROUPS = {
    "claude": ['Claude', 'Claude Code', 'Claude Projects'],
    "postman": ['Postman', 'Postman Collections'],
    "chatgpt": ['ChatGPT', 'ChatGPT Desktop'],
    "gemini": ['Gemini', 'Gemini CLI'],
    "cursor": ['Cursor', 'Cursor Projects'],
    "vscode": ['VSCode', 'VS Code', 'Visual Studio Code'],
    "github": ['GitHub', 'GitHub Desktop'],
    "docker": ['Docker', 'Docker Desktop'],
    "jetbrains": ['JetBrains', 'JetBrainsProjects'],
    "android-studio": ['AndroidStudioProjects', 'Android Studio Projects', 'Android Studio'],
    "pycharm": ['PyCharmProjects', 'PyCharm Projects', 'PyCharm'],
    "idea": ['IdeaProjects', 'IntelliJ IDEA', 'IntelliJ Projects'],
    "obsidian": ['Obsidian', 'Obsidian Vault', 'Obsidian Vaults'],
    "notion": ['Notion'],
    "zotero": ['Zotero'],
    "calibre": ['Calibre Library', 'Calibre', 'Библиотека calibre'],
    "telegram": ['Telegram', 'Telegram Desktop'],
    "discord": ['Discord'],
    "zoom": ['Zoom'],
    "steam": ['Steam', 'SteamLibrary', 'Steam Library'],
    "dropbox": ['Dropbox'],
    "nextcloud": ['Nextcloud'],
    "onedrive": ['OneDrive'],
    "google-drive": ['Google Drive', 'GoogleDrive'],
}
APP_NAMES = {label.casefold(): "folder-"+key
             for key, labels in APP_GROUPS.items() for label in labels}
HOME_NAMES = {**APP_NAMES, ".claude": "folder-claude"}


PICTURES = {
    "camera": "folder-camera",
    "screenshots": "folder-screenshots",
    "снимки экрана": "folder-screenshots",
    "stage": "folder-stage",
    "wallpapers": "folder-wallpapers",
}


VIDEOS = {
    "anydesk": "folder-anydesk",
    "camera": "folder-video-camera",
    "recordings": "folder-recordings",
}


def roots(scope):
    folders = {}
    if scope in (None, "apps"):
        base = NAMES if scope is None else {}
        folders[HOME] = {**base, **HOME_NAMES}
        for name in ("Documents", "Документы", "Projects", "Проекты"):
            folders[HOME/name] = {**base, **APP_NAMES}
        for name in ("Downloads", "Загрузки"):
            folders[HOME/name] = APP_NAMES
        # Only Postman's own working directory receives the files emblem.
        folders[HOME/"Postman"] = {"files": "folder-postman"}
    if scope in (None, "media", "pictures"):
        for name in ("Pictures", "Изображения"):
            folders[HOME/name] = PICTURES
    if scope in (None, "media", "videos"):
        for name in ("Videos", "Видео"):
            folders[HOME/name] = VIDEOS
    return folders


def candidates(scope=None):
    for root, names in roots(scope).items():
        if root.is_symlink() or not root.is_dir():
            continue
        for path in sorted(root.iterdir()):
            name = path.name.casefold()
            icon = names.get(name)
            if "print" in names and name.startswith("print-") and len(name)==16 and name[6:].replace("-", "").isdigit():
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
    scope = parser.add_mutually_exclusive_group()
    for name in ("pictures", "videos", "media", "apps"):
        scope.add_argument("--"+name+"-only", dest="scope", action="store_const", const=name,
                           help="Restrict to "+("Pictures and Videos" if name=="media" else name.title()))
    args = parser.parse_args()
    records = json.loads(STATE.read_text()) if STATE.exists() else {}
    if args.undo:
        targets = [(Path(p), icon) for p, icon in records.items()
                   if not args.scope or roots(args.scope).get(Path(p).parent, {}).get(Path(p).name.casefold()) == icon]
    else:
        targets = list(candidates(args.scope))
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
