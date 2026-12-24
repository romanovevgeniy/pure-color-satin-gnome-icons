# Pure Color Satin

A GNOME icon theme with dimensional, matte-satin artwork, rich colors and consistent rounded-square geometry. Designed to feel at home in both light and dark desktops — without glass effects or a one-size-fits-all monochrome style.

[Русская версия](README.ru.md)

![Pure Color Satin — icon collection](docs/preview.webp)

**56 application designs · 2 trash states · 10 native sizes · GNOME**

## Quick start

The theme is installed for your user only; no root access is required.

### Install from the source repository

Install Git, Python 3 and ImageMagick (only used to render the source artwork):

| Distribution | Build dependencies |
| --- | --- |
| Ubuntu, Debian, Linux Mint, Pop!_OS | `sudo apt install git python3 imagemagick` |
| Fedora, Nobara and DNF-based systems | `sudo dnf install git python3 ImageMagick` |
| Arch, Manjaro, EndeavourOS | `sudo pacman -S git python imagemagick` |
| openSUSE Tumbleweed / Leap | `sudo zypper install git python3 ImageMagick` |

```bash
git clone https://github.com/romanovevgeniy/pure-color-satin-gnome-icons.git
cd pure-color-satin-gnome-icons
python3 install.py
```

The first installation builds the PNGs from the included artwork. If you use a prebuilt package, ImageMagick is not needed. On GNOME, the installer selects the theme automatically. On other FreeDesktop-compatible desktops, choose Pure Color Satin Crisp in their appearance settings.

Optional: add local launcher overrides for Zed and AmneziaVPN if their native launchers use hardcoded icon paths. The option uses PyGObject and retains the previous local configuration.

```bash
python3 install.py --fix-launchers
```

To install without changing the active theme, use `--no-activate`.

### Install a prebuilt package

Download the package from [GitHub Releases](https://github.com/romanovevgeniy/pure-color-satin-gnome-icons/releases) when available, or the `linux-packages` artifact of a successful [GitHub Actions build](https://github.com/romanovevgeniy/pure-color-satin-gnome-icons/actions).

| Distribution | Package / command |
| --- | --- |
| Ubuntu, Debian, Mint, Pop!_OS | `sudo apt install ./pure-color-satin-gnome-icons_0.2.0_all.deb` |
| Fedora / DNF-based | `sudo dnf install ./pure-color-satin-gnome-icons-0.2.0-1.noarch.rpm` |
| openSUSE | `sudo zypper install ./pure-color-satin-gnome-icons-0.2.0-1.noarch.rpm` |
| Arch, Manjaro, other Linux distributions | Extract the portable `.tar.gz` and run `python3 install.py` inside the folder. |

Use the actual downloaded version in the filename. The packages are architecture-independent and need no ImageMagick at installation time. DEB/RPM install under `/usr/share/icons` without changing personal settings; activate the theme using GNOME Tweaks or:

```bash
gsettings set org.gnome.desktop.interface icon-theme PureColor-Satin-Crisp
```

If you already installed the same theme into your home folder, that local copy takes precedence over the system package. Remove it using its original installer before switching to the DEB/RPM method.

Remove a system package with `sudo apt remove pure-color-satin-gnome-icons`, `sudo dnf remove pure-color-satin-gnome-icons`, or `sudo zypper remove pure-color-satin-gnome-icons` respectively. Switch to the default icon theme before removal.

### Update

```bash
git pull
python3 tools/build.py
python3 install.py
```

### Switch and uninstall

```bash
gsettings set org.gnome.desktop.interface icon-theme PureColor-Satin-Crisp
gsettings set org.gnome.desktop.interface icon-theme Adwaita
python3 install.py --uninstall
```

You can also choose the theme in GNOME Tweaks. Session-specific icon caches may require reopening the application overview or logging out and back in.

## Design

- Satin materials and subtle depth, with recognizable, independently stylized app artwork.
- Uniform rounded squares, consistent visual weight, and transparent outer margins.
- Dedicated raster assets at 16, 24, 32, 48, 64, 96, 128, 192, 256 and 512 pixels.
- Native-size resampling and restrained sharpening for the dock and app grid.
- Empty and full trash icons; unthemed system and symbolic icons inherit Adwaita.

## What's included

| Category | Examples |
| --- | --- |
| GNOME | Files, Settings, Calendar, Calculator, Software, Clocks, Camera, Extensions |
| Browsers | Firefox, Chrome, Chromium, Brave |
| Development | Zed, VS Code, VSCodium, Bruno, DBeaver, btop |
| Communication | Telegram, Thunderbird, Discord, Slack, LocalSend |
| Productivity | Obsidian, ONLYOFFICE, LibreOffice Writer, Calc and Impress, Bitwarden, KeePassXC |
| Media & graphics | Spotify, VLC, Steam, GIMP, Inkscape |
| Utilities | AmneziaVPN, Boxes, Disks, Logs, Resources, Trash |

See [the full catalog](docs/catalog.md) for exact icon identifiers and aliases.

## Compatibility

The original theme and trash icons were tested on Fedora Workstation with GNOME and Wayland. CI builds and validates the assets in Ubuntu, Debian, Fedora, Arch and openSUSE containers. Container checks cover rendering and package consistency, not graphical desktop behavior. GNOME remains the primary target; other desktops are not comprehensively tested. The theme has fallback support through Adwaita and hicolor; unsupported apps keep their original icons.

## Contributing

Requests, bug reports and contributions are welcome. Please include the app name and its desktop entry's `Icon=` value when requesting an icon.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the artwork pipeline and style guide, [Linux packaging](docs/packaging.md) for distribution builds, and [CHANGELOG.md](CHANGELOG.md) for release history.

## License and artwork

Installer, build tools and supporting code are available under the [MIT License](LICENSE). Artwork is AI-assisted, independently stylized and inspired by third-party application icons. Third-party names and trademarks remain the property of their respective owners. This project is unofficial and is not endorsed by those owners. MIT does not grant rights to third-party trademarks or apply to the artwork; see [ARTWORK.md](ARTWORK.md).
