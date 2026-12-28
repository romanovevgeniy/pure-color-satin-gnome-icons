# Pure Color Satin

A GNOME icon theme with dimensional, matte-satin artwork, rich colors and consistent rounded-square geometry. Designed to feel at home in both light and dark desktops — without glass effects or a one-size-fits-all monochrome style.

[Русская версия](README.ru.md)

![Pure Color Satin — icon collection](docs/preview.webp)

**257 app designs · 99 folders · 16 devices · 56 file types · 2 trash states · 10 native sizes · GNOME**

[Price Monitoring](docs/catalog.md) · [Icon preview](docs/price-monitoring.png)

Includes ChatGPT, Claude, Gemini, Ollama, JetBrains IDEs, Linux terminals, creative tools and games. [Browse all identifiers](docs/catalog.md).

![Satin folders and file types](docs/files.webp)

![Camera · Screenshots · Stage · Wallpapers · Снимки экрана](docs/pictures.webp)
![AnyDesk · Camera · Recordings](docs/videos.webp)

The file manager chooses icons by MIME type. Thumbnails can take precedence. Some folders (such as Git and cloud storage) require manual selection. Small sizes use simplified artwork for folders, files and eight GNOME apps.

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
| Ubuntu, Debian, Mint, Pop!_OS | `sudo apt install ./pure-color-satin-gnome-icons_1.4.2_all.deb` |
| Fedora / DNF-based | `sudo dnf install ./pure-color-satin-gnome-icons-1.4.2-1.noarch.rpm` |
| openSUSE | `sudo zypper install ./pure-color-satin-gnome-icons-1.4.2-1.noarch.rpm` |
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

### Optional: live calendar and automatic appearance (experimental)

The companion GNOME extension **Pure Color Satin Dynamic** is installed separately.
It renders 31 day icons from a dedicated satin calendar background and updates
the GNOME Calendar icon in Shell without replacing the application's files.
The calendar feature only applies while Pure Color Satin is selected.

```bash
python3 install-dynamic.py
gnome-extensions prefs pure-color-satin-dynamic@romanovevgeniy.github.com
```

Requires GNOME Shell, Python 3, ImageMagick, fontconfig, a bold sans-serif
font, and `glib-compile-schemas` (usually included with GLib). If GNOME does
not recognize a newly installed extension, log out and back in, then enable it
in Extensions. GNOME 46–51 are the intended targets; live Shell and Dash to Dock
compatibility needs user testing. Disable other dynamic-icon extensions first.

Live calendar and automatic appearance can be toggled independently. Both are
enabled initially; the default schedule is light at 07:00 and dark at 20:00
(local time). Choose sunrise/sunset in preferences and enter and confirm your
city coordinates. Solar calculation is approximate, offline, and supports polar
day/night; until coordinates are confirmed, fixed times are used. The system
color scheme changes, not individual application or custom GTK themes. Manual
appearance changes persist until the next scheduled transition or schedule edit.

Remove the optional extension using `python3 install-dynamic.py --uninstall`.
The selected appearance is retained. Schedule logic can be tested with Node.js:
`node tests/test-schedule.mjs`.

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
| Media & graphics | Spotify, VLC, Steam, GIMP, Inkscape, Blender, Darktable, HandBrake, OBS Studio |
| Utilities | AmneziaVPN, Boxes, Disks, Logs, Resources, Mission Center, Warehouse, Podman Desktop, Trash |

See [the full catalog](docs/catalog.md) for exact icon identifiers and aliases.

## Compatibility

The original theme and trash icons were tested on Fedora Workstation with GNOME and Wayland. CI builds and validates the assets in Ubuntu, Debian, Fedora, Arch and openSUSE containers. Container checks cover rendering and package consistency, not graphical desktop behavior. GNOME remains the primary target; other desktops are not comprehensively tested. The theme has fallback support through Adwaita and hicolor; unsupported apps keep their original icons.

## Contributing

Requests, bug reports and contributions are welcome. Please include the app name and its desktop entry's `Icon=` value when requesting an icon.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the artwork pipeline and style guide, [Linux packaging](docs/packaging.md) for distribution builds, and [CHANGELOG.md](CHANGELOG.md) for release history.

## License and artwork

Installer, build tools and supporting code are available under the [MIT License](LICENSE). Artwork is AI-assisted, independently stylized and inspired by third-party application icons. Third-party names and trademarks remain the property of their respective owners. This project is unofficial and is not endorsed by those owners. MIT does not grant rights to third-party trademarks or apply to the artwork; see [ARTWORK.md](ARTWORK.md).

## Named folders in Nautilus

After a per-user install, run these commands in a GNOME session with GIO and GVfs.

```bash
python3 tools/folders.py          # preview
python3 tools/folders.py --apply  # assign matching icons
python3 tools/folders.py --undo   # remove assignments
```

The tool checks direct children of home, Documents, Projects, Downloads, Pictures and Videos, including Russian equivalents, plus `~/Postman/files`. Existing custom icons and symlinks are skipped. See the [name list](tools/folders.py). Run the assignment again for newly created folders. No background service is installed. Run the undo command before removing the theme.

Use `python3 tools/folders.py --apply --pictures-only` for Camera, Screenshots, Снимки экрана, Stage and Wallpapers. Replace `--apply` with `--undo` to reset only these assignments.

Use `--videos-only` for AnyDesk, Camera and Recordings under Videos, or `python3 tools/folders.py --apply --media-only` to handle Pictures and Videos together.

### Application folders

![Application folders](docs/app-folders.webp)

After installing the theme, run one of these commands in a GNOME terminal.

```bash
python3 tools/folders.py --apps-only           # preview
python3 tools/folders.py --apps-only --apply   # assign
python3 tools/folders.py --apps-only --undo    # reset only this group
```

Names match exactly, ignoring case. Examples include `~/Documents/Claude`, `~/.claude`, `~/Postman` and `~/Postman/files`. The [name list](docs/catalog.md#application-folder-names) includes user-created names. Actual paths depend on application settings. The tool does not create application folders. Repeat assignment after new folders appear.

## Devices, Linux directories and development

![Storage and peripherals](docs/devices.webp)

Device artwork follows the icon name requested by the desktop. Devices reported as generic disks share the generic design. Symbolic panel icons still use the inherited theme.

![System and development folders](docs/development.webp)

After a per-user install, run from the theme repository in a GNOME session with GIO and GVfs. The first two commands are previews. Substitute a real project directory.

```bash
python3 tools/folders.py --system-only
python3 tools/folders.py --project ~/Projects/demo --files
python3 tools/folders.py --system-only --apply
python3 tools/folders.py --project ~/Projects/demo --files --apply
```

Replace `--apply` with `--undo` while keeping the same scope to reset it. Unscoped undo resets all recorded assignments. Existing custom icons and symlinks are skipped. Repeat assignment for new files.

System scope covers `/etc`, `/home`, `/boot`, `/usr`, `/var`, `/tmp`, `/dev`, `/opt`, `/mnt`, `/root`, `~/.config`, `~/.ssh`, `~/.local` and `~/.cache`. Use your own account without sudo. Only user metadata is assigned. Restricted paths and mounts without metadata support may be skipped.

Project scope walks only the selected directory, skipping the contents of hidden directories except `.github` and pruning dependencies and build trees including vendor, node_modules, bin, build and dist. Matching uses filenames alone.

![Additional file types](docs/formats.webp)

MIME lookup varies by distribution. The optional `--files` switch assigns filename-specific icons for Go modules, Dockerfiles, Compose, .env, .gitignore, INI, CONF, SERVICE, PEM, KEY and CRT. Review matches before applying, especially if the project also contains Keynote .key presentations. Default applications stay unchanged. Thumbnails can take precedence.
