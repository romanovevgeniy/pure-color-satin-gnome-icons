#!/usr/bin/env python3
"""Build a complete size-specific icon theme from the artwork manifest."""
import argparse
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

def manifest():
    rows=[]
    used=set()
    for line in (ART/"manifest.tsv").read_text().splitlines():
        if not line or line.startswith("#"): continue
        sheet,name,rect,aliases=line.split("|")
        alias=[a for a in aliases.split(",") if a]
        for n in [name,*alias]:
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*",n) or n in used:
                raise ValueError(f"Invalid or duplicate icon name: {n}")
            used.add(n)
        if Path(sheet).name!=sheet or not (ART/"sheets"/sheet).is_file():
            raise ValueError(f"Unknown source sheet: {sheet}")
        x,y,w,h=map(int,rect.split(","))
        if min(x,y)<0 or min(w,h)<=0: raise ValueError(rect)
        context="places" if name in {"user-trash","user-trash-full"} else "apps"
        rows.append((sheet,name,x,y,w,h,alias,context))
    return rows

def verify_sources(rows=None):
    rows=manifest() if rows is None else rows
    expected={}
    for line in (ART/"checksums.sha256").read_text().splitlines():
        digest,path=line.split(maxsplit=1)
        expected[path]=digest
    for sheet in sorted({row[0] for row in rows}):
        rel="artwork/sheets/"+sheet
        actual=hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
        if expected.get(rel)!=actual:
            raise SystemExit(f"Source artwork checksum mismatch: {rel}\n"
                             "Run git pull --ff-only and ensure the source file matches artwork/checksums.sha256.")
    print(f"Verified {len({row[0] for row in rows})} source artwork sheets.")

def run(magick,*args):
    subprocess.run([magick,*map(str,args)],check=True)

def render(dest):
    cmd=shutil.which("magick") or shutil.which("convert")
    if not cmd: raise SystemExit("Install ImageMagick to build the theme (the prebuilt theme needs no ImageMagick).")
    rows=manifest()
    verify_sources(rows)
    dirs=[f"{s}x{s}/{c}" for s in SIZES for c in ("apps","places")]
    dest.mkdir(parents=True,exist_ok=True)
    idx="[Icon Theme]\nName=Pure Color Satin Crisp\nComment=Matte dimensional app icons for GNOME\nInherits=Adwaita,hicolor\nDirectories="+",".join(dirs)+"\n"
    for size in SIZES:
        for context in ("apps","places"):
            idx+=f"\n[{size}x{size}/{context}]\nSize={size}\nType=Fixed\nContext={'Applications' if context=='apps' else 'Places'}\n"
    (dest/"index.theme").write_text(idx)
    (dest/".pure-color-satin-crisp").touch()
    with tempfile.TemporaryDirectory() as temp:
        mask=Path(temp)/"mask.png"
        # Decode a sheet once per design, not once per output size.
        for sheet,name,x,y,w,h,_,_ in rows:
            run(cmd, ART/"sheets"/sheet, "-crop", f"{w}x{h}+{x}+{y}",
                "+repage", Path(temp)/(name+".miff"))
        for size in SIZES:
            inner=(size*480+256)//512
            radius=(inner*95+240)//480
            edge=inner-1
            run(cmd,"-size",f"{inner}x{inner}","xc:none","-fill","white","-draw",f"roundrectangle 0,0 {edge},{edge} {radius},{radius}",mask)
            # Small symbols lose local contrast when averaged over just a few
            # pixels. Lift their midtones and tighten edges after resampling.
            contrast = "2.0x47%" if size <= 32 else ("1.55x48%" if size <= 96 else "1.1x49%")
            sharp = "0x0.50+0.62+0.012" if size <= 32 else (
                "0x0.65+0.52+0.020" if size <= 96 else "0x0.75+0.30+0.028")
            for sheet,name,x,y,w,h,aliases,context in rows:
                d=dest/f"{size}x{size}"/context
                d.mkdir(parents=True,exist_ok=True)
                args=[Path(temp)/(name+".miff"), "-filter", "Lanczos",
                      "-resize", f"{inner}x{inner}!", "-channel", "RGB",
                      "-sigmoidal-contrast", contrast, "-unsharp", sharp, "+channel"]
                args+=["-alpha","on",mask,"-compose","DstIn","-composite","-gravity","center","-background","none","-compose","over","-extent",f"{size}x{size}","-strip","-depth","8",f"PNG32:{d/name}.png"]
                run(cmd,*args)
                for alias in aliases:
                    link=d/(alias+".png")
                    if link.is_symlink(): link.unlink()
                    elif link.exists(): raise FileExistsError(link)
                    link.symlink_to(name+".png")
            print(f"{size}px: {len(rows)} designs",flush=True)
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
