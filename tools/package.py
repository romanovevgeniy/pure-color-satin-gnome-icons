#!/usr/bin/env python3
"""Produce architecture-independent portable, DEB and RPM icon theme packages."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile
from check import verify
from build import ROOT,THEME,build

NAME = "pure-color-satin-gnome-icons"
VERSION = (ROOT/"VERSION").read_text().strip()
if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
    raise SystemExit("Invalid VERSION")
THEME_NAME = THEME.name

def ensure_theme():
    if not (THEME/"48x48/apps/io.github.romanovevgeniy.MonitoringPrices.png").is_file(): build(THEME)
    verify(THEME)

def portable(dest):
    output=dest/f"{NAME}-{VERSION}-linux.tar.gz"
    package=f"{NAME}-{VERSION}"
    with tarfile.open(output,"w:gz",dereference=False) as archive:
        for path in ("theme","artwork","tools","install.py","README.md","README.ru.md","LICENSE","ARTWORK.md","VERSION","CHANGELOG.md","docs"):
            archive.add(ROOT/path,arcname=f"{package}/{path}",filter=lambda info: None if "__pycache__" in info.name or info.name.endswith(".pyc") else info)
    print("Portable:",output)

def install_files(root):
    d=root/"usr/share/icons"/THEME_NAME
    d.parent.mkdir(parents=True,exist_ok=True)
    shutil.copytree(THEME,d,symlinks=True)
    documentation=root/"usr/share/doc"/NAME
    documentation.mkdir(parents=True,exist_ok=True)
    for name in ("README.md","README.ru.md","LICENSE","ARTWORK.md","CHANGELOG.md"):
        shutil.copy2(ROOT/name,documentation/name)

def deb(dest):
    tool=shutil.which("dpkg-deb")
    if not tool: raise SystemExit("Install dpkg-deb to build a DEB.")
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)/"package"
        install_files(root)
        control=root/"DEBIAN"
        control.mkdir()
        (control/"control").write_text(f"""Package: {NAME}
Version: {VERSION}
Section: x11
Priority: optional
Architecture: all
Maintainer: Pure Color Satin contributors
Homepage: https://github.com/romanovevgeniy/pure-color-satin-gnome-icons
Description: Matte dimensional icon theme for Linux desktops
 Pure Color Satin installs a reusable FreeDesktop icon theme, based on
 56 application designs and two trash states.
""")
        output=dest/f"{NAME}_{VERSION}_all.deb"
        subprocess.run([tool,"--root-owner-group","--build",str(root),str(output)],check=True)
    print("DEB:",output)

def rpm(dest):
    tool=shutil.which("rpmbuild")
    if not tool: raise SystemExit("Install rpmbuild to build an RPM.")
    with tempfile.TemporaryDirectory() as temp:
        top=Path(temp)
        for name in ("BUILD","BUILDROOT","RPMS","SOURCES","SPECS","SRPMS"):
            (top/name).mkdir()
        payload=top/"payload"
        install_files(payload)
        with tarfile.open(top/"SOURCES/payload.tar.gz","w:gz",dereference=False) as archive:
            archive.add(payload/"usr",arcname="usr")
        spec=top/"SPECS"/(NAME+".spec")
        spec.write_text(f"""Name: {NAME}
Version: {VERSION}
Release: 1
Summary: Matte dimensional icon theme for Linux desktops
License: LicenseRef-PureColorSatin-Artwork
URL: https://github.com/romanovevgeniy/pure-color-satin-gnome-icons
Source0: payload.tar.gz
BuildArch: noarch
%global debug_package %{{nil}}
%description
Pure Color Satin is a reusable FreeDesktop icon theme for Linux desktops.
%prep
%build
%install
mkdir -p %{{buildroot}}
tar -xzf %{{SOURCE0}} -C %{{buildroot}}
%files
%{{_datadir}}/icons/{THEME_NAME}
%doc %{{_datadir}}/doc/{NAME}/README.md
%doc %{{_datadir}}/doc/{NAME}/README.ru.md
%doc %{{_datadir}}/doc/{NAME}/CHANGELOG.md
%doc %{{_datadir}}/doc/{NAME}/ARTWORK.md
%doc %{{_datadir}}/doc/{NAME}/LICENSE
""")
        subprocess.run([tool,"-bb","--define",f"_topdir {top}","--define",f"_tmppath {top}",str(spec)],check=True)
        output=list((top/"RPMS").rglob("*.rpm"))
        if len(output)!=1: raise RuntimeError("Expected exactly one noarch RPM")
        shutil.copy2(output[0],dest/output[0].name)
        print("RPM:",dest/output[0].name)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format",choices=("portable","deb","rpm","all"),default="portable")
    parser.add_argument("--output",type=Path,default=ROOT/"dist")
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    ensure_theme()
    for name,func in (("portable",portable),("deb",deb),("rpm",rpm)):
        if args.format in (name,"all"): func(args.output.resolve())
