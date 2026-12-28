#!/usr/bin/env python3
"""Install / remove Pure Color Satin for the current Linux user."""
import argparse
import os
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parent
DATA=Path(os.environ.get("XDG_DATA_HOME",Path.home()/".local/share"))
STATE=Path(os.environ.get("XDG_STATE_HOME",Path.home()/".local/state"))/"pure-color-satin-gnome-icons"
THEME_NAME="PureColor-Satin-Crisp"
THEME=DATA/"icons"/THEME_NAME
SOURCE=ROOT/"theme"/THEME_NAME
MARKER=".pure-color-satin-crisp"
KEY=("org.gnome.desktop.interface","icon-theme")
SPECIAL={"dev.zed.Zed.desktop":"pure-color-zed","AmneziaVPN.desktop":"pure-color-amnezia"}

def settings_get():
    return subprocess.run(["gsettings","get",*KEY],capture_output=True,text=True,check=True).stdout.strip().strip("'")

def settings_set(name):
    subprocess.run(["gsettings","set",*KEY,name],check=True)

def is_gnome_session():
    desktop = ":".join((os.environ.get("XDG_CURRENT_DESKTOP", ""),
                        os.environ.get("XDG_SESSION_DESKTOP", "")))
    return "gnome" in desktop.lower()

def activate_theme():
    if not is_gnome_session() or not shutil.which("gsettings"):
        print("Select Pure Color Satin Crisp in your desktop's appearance settings.")
        return
    try:
        if settings_get()==THEME_NAME:
            settings_set("Adwaita")
            time.sleep(2)
        settings_set(THEME_NAME)
        print("Theme activated.")
    except (OSError, subprocess.CalledProcessError):
        print("Theme installed, but automatic activation failed. Select it in GNOME Tweaks.")

def state_read():
    p=STATE/"launchers.json"
    return json.loads(p.read_text()) if p.exists() else {}

def state_write(state):
    STATE.mkdir(parents=True,exist_ok=True)
    p=STATE/"launchers.json"
    temp=p.with_suffix(".tmp")
    temp.write_text(json.dumps(state,indent=2,ensure_ascii=False))
    temp.replace(p)

def change_icon(text,new):
    lines=text.splitlines(keepends=True)
    section=""
    for i,line in enumerate(lines):
        if line.startswith("["): section=line.strip()
        if section=="[Desktop Entry]" and line.startswith("Icon="):
            lines[i]=f"Icon={new}\n";return "".join(lines)
    raise ValueError("Launcher has no Icon key")

def fix_launchers():
    try: from gi.repository import Gio
    except ImportError:
        print("PyGObject is unavailable; optional launcher overrides skipped.");return
    state=state_read()
    apps={a.get_id():a for a in Gio.AppInfo.get_all()}
    for desktop_id,alias in SPECIAL.items():
        if desktop_id in state: continue
        app=apps.get(desktop_id)
        if app is None: continue
        icon=app.get_icon()
        if not isinstance(icon,Gio.FileIcon): continue
        original=icon.get_file().get_path()
        if not original or not Path(original).is_file(): continue
        target=DATA/"applications"/desktop_id
        target.parent.mkdir(parents=True,exist_ok=True)
        if target.is_symlink():
            print("Skipped symlinked launcher:",desktop_id);continue
        content=Path(app.get_filename()).read_text()
        revised=change_icon(content,alias)
        fallback=DATA/"icons/hicolor/512x512/apps"/(alias+Path(original).suffix)
        fallback.parent.mkdir(parents=True,exist_ok=True)
        created=not fallback.exists() and not fallback.is_symlink()
        if not created and (not fallback.is_symlink() or os.readlink(fallback)!=original):
            print("Skipped conflicting fallback:",fallback);continue
        record={"had_local":target.exists(),"original":content,"installed":revised,
                "original_icon":original,"fallback":str(fallback),"created_fallback":created}
        state[desktop_id]=record;state_write(state)
        if created: fallback.symlink_to(original)
        target.write_text(revised)
        print("Configured launcher:",desktop_id)

def install(activate,fix):
    sys.path.insert(0,str(ROOT/"tools"))
    from check import verify
    if not (SOURCE/"index.theme").is_file() or not (SOURCE/"48x48/apps/io.github.romanovevgeniy.MonitoringPrices.png").is_file():
        from build import build
        build(SOURCE)
    verify(SOURCE)
    if THEME.is_symlink() or (THEME.exists() and not (THEME/MARKER).is_file()):
        sys.exit("Existing theme folder is not managed by Pure Color Satin; refusing to replace it.")
    THEME.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".satin-",dir=THEME.parent) as temp:
        stage=Path(temp)/THEME_NAME
        shutil.copytree(SOURCE,stage,symlinks=True)
        (stage/MARKER).touch()
        backup=Path(temp)/"previous"
        if THEME.exists(): THEME.rename(backup)
        try: stage.rename(THEME)
        except BaseException:
            if backup.exists(): backup.rename(THEME)
            raise
    if fix: fix_launchers()
    cache=shutil.which("gtk-update-icon-cache")
    if cache: subprocess.run([cache,"-f",str(THEME)],check=False)
    if activate:
        activate_theme()
    print("Pure Color Satin installed at",THEME)

def uninstall():
    if is_gnome_session() and shutil.which("gsettings"):
        try:
            if settings_get()==THEME_NAME: settings_set("Adwaita")
        except (OSError, subprocess.CalledProcessError):
            print("Could not reset the active theme; choose a different theme manually.")
    state=state_read()
    for desktop_id,record in list(state.items()):
        target=DATA/"applications"/desktop_id
        if target.is_symlink(): print("Skipped changed symlink:",target);continue
        if target.is_file():
            current=target.read_text()
            if current==record["installed"]:
                if record["had_local"]: target.write_text(record["original"])
                else: target.unlink()
            else:
                alias=SPECIAL[desktop_id]
                if f"Icon={alias}" in current.splitlines():
                    target.write_text(change_icon(current,record["original_icon"]))
        fallback=Path(record["fallback"])
        if record["created_fallback"] and fallback.is_symlink() and os.readlink(fallback)==record["original_icon"]: fallback.unlink()
        del state[desktop_id];state_write(state)
    if THEME.is_dir() and not THEME.is_symlink() and (THEME/MARKER).is_file():shutil.rmtree(THEME)
    print("Pure Color Satin removed (Adwaita restored if it was active).")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--uninstall",action="store_true")
    p.add_argument("--no-activate",action="store_true")
    p.add_argument("--fix-launchers",action="store_true",help="optional local Zed/AmneziaVPN launcher overrides")
    p.add_argument("--verify",action="store_true")
    args=p.parse_args()
    if args.verify:
        sys.path.insert(0,str(ROOT/"tools"));from check import verify;verify(SOURCE);return
    if os.geteuid()==0:sys.exit("Run without sudo.")
    if args.uninstall:uninstall()
    else:install(not args.no_activate,args.fix_launchers)

if __name__=="__main__":main()
