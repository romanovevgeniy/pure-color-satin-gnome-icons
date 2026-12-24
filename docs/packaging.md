# Linux packages

The theme follows the FreeDesktop icon theme layout and contains architecture-independent PNGs and relative icon aliases.

| Package | Installation | Scope |
| --- | --- | --- |
| Portable tar.gz | `python3 install.py` in the extracted folder | Current user |
| DEB (all) | `sudo apt install ./<filename>.deb` | System-wide |
| RPM (noarch) | `sudo dnf install ./<filename>.rpm` or `sudo zypper install ./<filename>.rpm` | System-wide |

The system packages do not execute per-user settings changes. Select the theme after installation. Native packages are project-built binaries, not official distribution repositories.

## Build

```bash
python3 tools/build.py
python3 tools/check.py
python3 tools/package.py --format portable
python3 tools/package.py --format deb
python3 tools/package.py --format rpm
```

DEB packaging needs `dpkg-deb`; RPM packaging needs `rpmbuild`. `--format all` builds all formats, and `--output PATH` changes the destination. Output is stored in ignored `dist/` by default. The RPM describes artwork through a custom license reference, not MIT; consult ARTWORK.md.

CI runs render/validation in distro containers and packages the resulting theme separately. Push a version tag matching `v*` to publish the built assets to a GitHub Release after the matrix passes. A regular main-branch build publishes an Actions artifact only.

The installer supports XDG_DATA_HOME and auto-activation only in a detected GNOME session. The optional launcher fixes are available for per-user installation, not applied by the native packages.
