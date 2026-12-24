# Contributing

## Request an icon

Open an icon request with the application name, its official website (if applicable), installation format (RPM/Flatpak/etc.) and icon identifier. On GNOME:

```bash
python3 - <<'PY'
from gi.repository import Gio
for app in sorted(Gio.AppInfo.get_all(), key=lambda a: a.get_name().lower()):
    if app.should_show():
        icon = app.get_icon()
        print(app.get_name(), app.get_id(), icon.to_string() if icon else "-")
PY
```

Do not post personal account information, unnecessary screenshots or full home directory paths.

## Style guide

The icon tile uses a near-square silhouette with a 19–20% corner radius, 6% total outer padding, restrained matte gradients with upper-left lighting, soft dimensional foreground objects, and strong optical readability at 48 and 96 px. Use recognizable original interpretations of each application's visual identity. No gratuitous glass, heavy gloss, tiny nested tiles or generic outline pictograms.

## Build pipeline

1. Add a high-quality source sheet to `artwork/sheets/`. Use lossless WebP or PNG.
2. Append a row to `artwork/manifest.tsv` in the format `sheet|primary-icon-name|x,y,width,height|alias1,alias2`.
3. Update the integrity manifest with `sha256sum artwork/sheets/* > artwork/checksums.sha256`. Run `python3 tools/build.py` and inspect at both 48 and 96 px.
4. Run `python3 tools/check.py`; it verifies every output size and alias.
5. Run `python3 install.py` to test in GNOME. Submit the source sheet and manifest changes, not the generated theme directory.

The icon name must match the launcher `Icon=` value. Prefer aliases for packages which use different IDs; do not change application launchers by default.

## Roadmap

- Additional commonly used development tools, messaging apps, office suites and GNOME utilities.
- More package-format aliases.
- Automated release packages.
- Accessibility and contrast checks against light and dark backgrounds.

Code contributions are under MIT. Artwork submissions need an explicit provenance note and permission to share the submitted image; see ARTWORK.md.
