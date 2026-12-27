#!/usr/bin/env python3
"""Opt-in folder emblems for Nautilus. Recursion only for an explicit project."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys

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


SYSTEM = {
    Path("/"+name): "folder-"+name
    for name in ("etc","boot","usr","var","tmp","dev","opt","mnt","root")
}
SYSTEM[Path("/home")] = "folder-system-home"
PROJECT = {name: "folder-"+name for name in (
    "cmd","internal","pkg","api","handlers","middleware","models","repository",
    "service","migrations","database","docker","deploy","configs","tests","docs",
    "assets","vendor","build","dist","bin","lib")}
PROJECT.update({".git":"folder-git", ".github":"folder-github", ".vscode":"folder-vscode",
                "node_modules":"folder-modules", "config":"folder-configs", "test":"folder-tests",
                "services":"folder-service","repositories":"folder-repository"})
PRUNE = {".git","node_modules","vendor","build","dist","bin","target","__pycache__"}
SPECIAL_FILES = {
    "go.mod":"text-x-go-mod", "go.sum":"text-x-go-sum", ".env":"text-x-dotenv",
    ".gitignore":"text-x-gitignore","Dockerfile":"text-x-dockerfile",
    "Containerfile":"text-x-containerfile",
    **{name:"text-x-compose" for name in
       ("docker-compose.yml","docker-compose.yaml","compose.yml","compose.yaml")},
}
EXTENSIONS = {".conf":"text-x-config", ".ini":"text-x-ini", ".service":"text-x-systemd-unit",
              ".pem":"application-x-pem-file", ".key":"application-x-pem-key",
              ".crt":"application-pkix-cert"}


def system_paths():
    targets = dict(SYSTEM)
    for name in ("config","ssh","local","cache"):
        targets[HOME/("."+name)] = "folder-"+name
    return targets


def project_files(root, include_files):
    """Only match filenames. Never read project contents or follow symlinks."""
    for current, dirs, files in os.walk(root, followlinks=False):
        base = Path(current)
        descend = []
        for name in sorted(dirs):
            path = base/name
            if path.is_symlink() or path.is_mount():
                continue
            if name in PROJECT:
                yield path, PROJECT[name]
            if name not in PRUNE and (not name.startswith(".") or name==".github"):
                descend.append(name)
        dirs[:] = descend
        if include_files:
            for name in sorted(files):
                path = base/name
                icon = SPECIAL_FILES.get(name) or EXTENSIONS.get(path.suffix.lower())
                if icon and not path.is_symlink() and path.is_file():
                    yield path, icon


def in_scope(path, icon, scope):
    if scope == "system":
        return system_paths().get(path) == icon
    if not scope:
        return True
    return roots(scope).get(path.parent, {}).get(path.name.casefold()) == icon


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
    scope.add_argument("--system-only", action="store_const", dest="scope", const="system",
                       help="Only the listed Linux and home configuration directories")
    scope.add_argument("--project", type=Path, help="A single project directory")
    parser.add_argument("--files", action="store_true", help="Also assign special project filenames")
    args = parser.parse_args()
    if args.files and not args.project:
        parser.error("--files requires --project")
    if args.project:
        if args.project.is_symlink() or not args.project.is_dir():
            parser.error("Choose an existing, non-symlink project directory")
        args.project = args.project.resolve()
        if args.project == HOME or args.project == Path("/") or args.project in SYSTEM:
            parser.error("Choose a specific project directory")
    if args.apply and os.geteuid()==0:
        parser.error("Apply icons in your own desktop session without sudo")
    records = json.loads(STATE.read_text()) if STATE.exists() else {}
    if args.project:
        targets = list(project_files(args.project, args.files))
    elif args.undo:
        targets = [(Path(p), icon) for p, icon in records.items()
                   if in_scope(Path(p), icon, args.scope)]
    elif args.scope == "system":
        targets = list(system_paths().items())
    else:
        targets = list(candidates(args.scope))
    errors = 0
    for path, icon in targets:
        if args.undo and records.get(str(path)) != icon:
            continue
        try:
            if path.is_symlink() or path.resolve()!=path:
                continue
            folder = icon.startswith("folder-")
            if not (path.is_dir() if folder else path.is_file()):
                continue
            attrs = metadata(path)
            if args.undo:
                if attrs.get(KEY)==icon and not attrs.get(URI):
                    subprocess.run(["gio","set","-t","unset",str(path),KEY], check=True)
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
            directory = ICONS if folder else ICONS.parent/"mimetypes"
            if not (directory/(icon+".png")).is_file():
                raise SystemExit("Install the updated Satin theme for this user first.")
            subprocess.run(["gio","set","-t","string",str(path),KEY,icon], check=True)
            records[str(path)] = icon
            save(records)
        except (PermissionError, subprocess.CalledProcessError) as exc:
            print("Skipped:", path, exc, file=sys.stderr)
            errors += 1
    if errors:
        raise SystemExit(f"{errors} paths could not be updated or inspected")


if __name__ == "__main__":
    main()
