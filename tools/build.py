#!/usr/bin/env python3
"""Build a complete size-specific icon theme from the artwork manifest."""
import argparse
import os
from concurrent.futures import ThreadPoolExecutor
import hashlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/"artwork"
THEME=ROOT/"theme/PureColor-Satin-Crisp"
SIZES=(16,24,32,48,64,96,128,192,256,512)

CONTEXTS={"apps":"Applications", "places":"Places", "mimetypes":"MimeTypes", "devices":"Devices"}

APP_SMALL = ("org.gnome.Ptyxis","org.gnome.Console","org.gnome.Calendar",
             "org.gnome.Software","org.gnome.Calculator","org.gnome.Logs",
             "org.gnome.Boxes","org.gnome.TextEditor")
APP_SHEET = "24-apps-small.png"

def compact(sheet):
    if sheet.endswith(".png") and sheet.startswith(("21-", "22-", "23-", "25-", "26-", "27-", "28-", "29-", "30-", "31-", "32-")):
        return sheet.replace(".png", "-small.png")
    return None

def manifest():
    rows=[]
    used=set()
    for line in (ART/"manifest.tsv").read_text().splitlines():
        if not line or line.startswith("#"): continue
        sheet,name,rect,aliases,*extra=line.split("|")
        context=extra[0] if extra else "apps"
        if len(extra)>1 or context not in CONTEXTS:
            raise ValueError(line)
        alias=[a for a in aliases.split(",") if a]
        for n in [name,*alias]:
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*",n) or n in used:
                raise ValueError(f"Invalid or duplicate icon name: {n}")
            used.add(n)
        if Path(sheet).name!=sheet or not (ART/"sheets"/sheet).is_file():
            raise ValueError(f"Unknown source sheet: {sheet}")
        x,y,w,h=map(int,rect.split(","))
        if min(x,y)<0 or min(w,h)<=0: raise ValueError(rect)
        rows.append((sheet,name,x,y,w,h,alias,context))
    return rows

def verify_sources(rows=None):
    rows=manifest() if rows is None else rows
    expected={}
    for line in (ART/"checksums.sha256").read_text().splitlines():
        digest,path=line.split(maxsplit=1)
        expected[path]=digest
    sheets={row[0] for row in rows}
    sheets.update(filter(None, map(compact, list(sheets))))
    sheets.add(APP_SHEET)
    for sheet in sorted(sheets):
        rel="artwork/sheets/"+sheet
        actual=hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
        if expected.get(rel)!=actual:
            raise SystemExit(f"Source artwork checksum mismatch: {rel}\n"
                             "Run git pull --ff-only and ensure the source file matches artwork/checksums.sha256.")
    print(f"Verified {len(sheets)} source artwork sheets.")

def run(magick,*args):
    subprocess.run([magick,*map(str,args)],check=True, env={**os.environ,"MAGICK_THREAD_LIMIT":"1"})

def render(dest):
    cmd=shutil.which("magick") or shutil.which("convert")
    if not cmd: raise SystemExit("Install ImageMagick to build the theme (the prebuilt theme needs no ImageMagick).")
    rows=manifest()
    verify_sources(rows)
    dirs=[f"{s}x{s}/{c}" for s in SIZES for c in CONTEXTS]
    dest.mkdir(parents=True,exist_ok=True)
    idx="[Icon Theme]\nName=Pure Color Satin Crisp\nComment=Matte dimensional app icons for GNOME\nInherits=Adwaita,hicolor\nDirectories="+",".join(dirs)+"\n"
    for size in SIZES:
        for context in CONTEXTS:
            idx+=f"\n[{size}x{size}/{context}]\nSize={size}\nType=Fixed\nContext={CONTEXTS[context]}\n"
    (dest/"index.theme").write_text(idx)
    (dest/".pure-color-satin-crisp").touch()
    with tempfile.TemporaryDirectory() as temp:
        cache=Path(temp)
        for directory in dirs:
            (dest/directory).mkdir(parents=True, exist_ok=True)
        for size in SIZES:
            inner=(size*480+256)//512
            radius=(inner*95+240)//480
            edge=inner-1
            run(cmd,"-size",f"{inner}x{inner}","xc:none","-fill","white","-draw",
                f"roundrectangle 0,0 {edge},{edge} {radius},{radius}",cache/f"mask-{size}.png")

        def render_design(row):
            sheet,name,x,y,w,h,aliases,context=row
            small=compact(sheet)
            src=cache/(name+".miff")
            run(cmd, ART/"sheets"/sheet, "-crop", f"{w}x{h}+{x}+{y}", "+repage", src)
            if small:
                run(cmd, ART/"sheets"/small, "-crop", f"{w//4}x{h//4}+{x//4}+{y//4}",
                    "+repage",cache/(name+"-small.miff"))
            elif name in APP_SMALL:
                i=APP_SMALL.index(name)
                run(cmd, ART/"sheets"/APP_SHEET, "-crop", f"96x96+{96*(i%4)}+{96*(i//4)}",
                    "+repage",cache/(name+"-small.miff"))
            # Retain native transparency for folder tabs and folded paper.
            for size in SIZES:
                d=dest/f"{size}x{size}"/context
                source=cache/(name+"-small.miff") if (small or name in APP_SMALL) and size<=24 else src
                inner=size if small else (size*480+256)//512
                args=[source,"-filter","Lanczos","-resize",f"{inner}x{inner}!"]
                if not small:
                    contrast = "2.0x47%" if size<=32 else ("1.55x48%" if size<=96 else "1.1x49%")
                    sharp = "0x0.50+0.62+0.012" if size<=32 else (
                        "0x0.65+0.52+0.020" if size<=96 else "0x0.75+0.30+0.028")
                    args+=["-channel","RGB","-sigmoidal-contrast",contrast,"-unsharp",sharp,
                           "+channel","-alpha","on",cache/f"mask-{size}.png","-compose","DstIn",
                           "-composite","-gravity","center","-background","none","-compose","over",
                           "-extent",f"{size}x{size}"]
                run(cmd,*args,"-strip","-depth","8",f"PNG32:{d/name}.png")
                for alias in aliases:
                    (d/(alias+".png")).symlink_to(name+".png")

        with ThreadPoolExecutor(max_workers=min(os.cpu_count() or 1,4)) as pool:
            for i,_ in enumerate(pool.map(render_design,rows),1):
                if i%25==0 or i==len(rows):
                    print(f"{i}/{len(rows)} designs rendered",flush=True)
    print("Theme built:",dest)

def build(dest):
    dest=Path(dest)
    if dest.is_symlink() or (dest.exists() and not (dest/".pure-color-satin-crisp").is_file()):
        raise SystemExit("Output directory already exists and is not managed by this project: "+str(dest))
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".build-",dir=dest.parent) as temp:
        stage=Path(temp)/"theme"
        render(stage)
        backup=Path(temp)/"old"
        if dest.exists(): dest.rename(backup)
        try: stage.rename(dest)
        except BaseException:
            if backup.exists(): backup.rename(dest)
            raise
    print("Build complete:",dest)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=THEME)
    parser.add_argument("--verify-sources",action="store_true")
    args=parser.parse_args()
    if args.verify_sources: verify_sources()
    else: build(args.output)
