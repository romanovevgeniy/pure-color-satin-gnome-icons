#!/usr/bin/env python3
"""Build and install the optional Pure Color Satin Dynamic GNOME extension."""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
UUID = "pure-color-satin-dynamic@romanovevgeniy.github.com"
SOURCE = ROOT / "extension" / UUID
DATA = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share"))
TARGET = DATA / "gnome-shell/extensions" / UUID
MARKER = ".pure-color-satin-dynamic"


def render_days(stage):
    magick = shutil.which("magick") or shutil.which("convert")
    fc_match = shutil.which("fc-match")
    if not magick or not fc_match:
        raise SystemExit("ImageMagick and fontconfig are required to render the day icons.")
    candidates = subprocess.check_output(
        [fc_match, "-s", "-f", "%{file}\n", "sans-serif:style=Bold"], text=True
    ).splitlines()
    font = next((f for f in candidates if Path(f).suffix.lower() in {".ttf", ".otf"} and Path(f).is_file()), None)
    if not font:
        raise SystemExit("Install a bold sans-serif TrueType/OpenType font (e.g. Noto Sans).")
    days = stage / "days"
    days.mkdir()
    for day in range(1, 32):
        subprocess.run(
            [magick, str(stage / "artwork/calendar-blank.png"), "-font", font,
             "-fill", "#3b275e", "-pointsize", "164", "-gravity", "center",
             "-annotate", "+0+64", str(day), "-strip", "-depth", "8",
             "PNG32:" + str(days / f"{day}.png")], check=True
        )


def build(stage):
    shutil.copytree(SOURCE, stage, ignore=shutil.ignore_patterns("gschemas.compiled"))
    subprocess.run(["glib-compile-schemas", "--strict", str(stage / "schemas")], check=True)
    render_days(stage)
    (stage / MARKER).touch()


def gnome(*args):
    cmd = shutil.which("gnome-extensions")
    return bool(cmd and subprocess.run([cmd, *args], check=False).returncode == 0)


def owned_target():
    if TARGET.is_symlink() or (TARGET.exists() and not (TARGET / MARKER).is_file()):
        raise SystemExit(f"Refusing to modify unmanaged extension path: {TARGET}")


def install(enable):
    if not shutil.which("gnome-extensions"):
        raise SystemExit("The optional extension requires GNOME Shell and gnome-extensions.")
    owned_target()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".satin-dynamic-", dir=TARGET.parent) as tmp:
        stage = Path(tmp) / UUID
        build(stage)
        backup = Path(tmp) / "backup"
        if TARGET.exists():
            gnome("disable", UUID)
            TARGET.rename(backup)
        try:
            stage.rename(TARGET)
        except BaseException:
            if backup.exists():
                backup.rename(TARGET)
            raise
    print("Installed:", TARGET)
    if enable and not gnome("enable", UUID):
        print(f"Log out and back in, then run: gnome-extensions enable {UUID}")
    print(f"Preferences: gnome-extensions prefs {UUID}")


def uninstall():
    owned_target()
    if TARGET.exists():
        gnome("disable", UUID)
        shutil.rmtree(TARGET)
        print("Removed the extension; the current appearance and settings are retained.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--no-enable", action="store_true")
    args = parser.parse_args()
    if args.uninstall:
        uninstall()
    else:
        install(not args.no_enable)
