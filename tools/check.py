#!/usr/bin/env python3
"""Verify all icon names, PNG dimensions, context directories and aliases."""
import struct
from pathlib import Path
from build import THEME,SIZES,CONTEXTS,manifest,verify_sources
from configparser import ConfigParser

def verify(theme=THEME):
    rows=manifest()
    # These launchers share the Satin terminal design across GNOME distributions.
    # Guard against accidentally dropping the aliases during artwork updates.
    terminal=next((row for row in rows if row[1]=="org.gnome.Ptyxis"), None)
    required={"ptyxis","org.gnome.Terminal","gnome-terminal","utilities-terminal"}
    if terminal is None or not required.issubset(terminal[6]):
        raise ValueError("Missing required GNOME terminal aliases")
    console=next(row for row in rows if row[1]=="org.gnome.Console")
    if "kgx" not in console[6] or console[0:1]+console[2:6]==terminal[0:1]+terminal[2:6]:
        raise ValueError("Console must have its own design and kgx alias")
    verify_sources(rows)
    index=ConfigParser(interpolation=None)
    index.read(theme/"index.theme")
    registered=set(index["Icon Theme"]["Directories"].split(","))
    for size in SIZES:
        for context,label in CONTEXTS.items():
            section=f"{size}x{size}/{context}"
            if section not in registered or index[section]["Context"]!=label or index.getint(section,"Size")!=size:
                raise ValueError(f"Invalid theme registration: {section}")
    count=0
    for size in SIZES:
        for sheet,name,x,y,w,h,aliases,context in rows:
            directory=f"{size}x{size}/{context}"
            p=theme/directory/(name+".png")
            with p.open("rb") as f: header=f.read(24)
            if len(header)!=24 or header[:8]!=b"\x89PNG\r\n\x1a\n" or struct.unpack(">II",header[16:24])!=(size,size):
                raise ValueError(f"Invalid or incorrectly sized PNG: {p}")
            for alias in aliases:
                a=p.with_name(alias+".png")
                if not a.is_file() or a.resolve()!=p.resolve():
                    raise ValueError(f"Missing or broken icon alias: {a}")
            count+=1
    print(f"Verified {len(rows)} designs × {len(SIZES)} sizes = {count} PNGs, plus all aliases.")
    return count

if __name__=="__main__": verify()
