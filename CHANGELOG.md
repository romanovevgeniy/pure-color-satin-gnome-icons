# Changelog

## 1.4.2

- Resolve the Price Monitoring window, start page and About dialog via the gnome-monitoring alias.

## 1.4.1

- Added a Satin interpretation of the Linux Price Monitoring icon (Мониторинг цен) for both launcher identifiers.

## 1.4.0

- Added a Devices context, 16 device designs, 36 folders and 24 file icons.
- Added separate system and project previews, opt-in assignment and scoped undo.
- Added compact variants and kept symbolic panel icons inherited.

## 1.3.0

- Added 24 application folder designs, compact variants and a dedicated preview, assignment and undo scope.

## 1.2.0

- Added seven designs for eight Pictures and Videos subfolders and a scoped assignment and reset option.

## 1.1.0

- Added 16 folder designs and an optional Nautilus assignment tool with preview and undo.

## 1.0.0

- Expanded the catalog to 256 application designs, including ChatGPT and Calf.
- Split GNOME Console from Ptyxis and refreshed 15 existing designs.
- Added 16 folder designs and 32 file types, with compact artwork at 16 and 24 px.
- Preserved Adwaita symbolic icons. Build workers now render up to four designs concurrently.

- Added Satin designs for Blender, Darktable, Mission Center, Warehouse, HandBrake, OBS Studio and Podman Desktop, with native and Flatpak icon aliases.
- Retained the established GIMP and Inkscape designs and the GNOME terminal aliases.

## 0.2.0 — Linux distribution support

- Documented distribution-specific dependencies and GNOME activation on Ubuntu, Debian, Fedora, Arch, openSUSE and derivatives.
- Added distribution build checks and portable tar, Debian and RPM package generation.
- Detect GNOME before automatically activating the theme; other desktops can select it manually.
- Added system-wide package installation without changing user settings.

## 0.1.2 — dock refresh fix

- Wait two seconds after switching temporarily to Adwaita during an update, allowing GNOME Shell and dock extensions to refresh before reactivating Satin.

## 0.1.1 — source integrity fix

- Repaired four truncated source artwork files in the initial upload.
- Added SHA-256 verification of every source sheet before rendering, plus a standalone source verification command.

## 0.1.0 — initial public project

- 40 core app designs plus 16 popular applications.
- Empty and full trash icons.
- Size-specific PNGs at 10 resolutions, with precise, transparent tile geometry.
- Theme inheritance, aliases for common packaging identifiers, and optional launcher overrides.
- Reproducible artwork manifest, installer, validation tool and bilingual documentation.
