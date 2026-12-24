# Pure Color Satin

Тема иконок для GNOME с объёмными матовыми материалами, насыщенными цветами и единой геометрией. Подходит для светлого и тёмного оформления, не пытаясь копировать другую операционную систему.

[English README](README.md)

![Коллекция Pure Color Satin](docs/preview.webp)

**56 дизайнов приложений · 2 состояния корзины · 10 размеров · GNOME**

## Установка

Установка выполняется в домашний каталог пользователя, без root. Для сборки из исходников нужны Git, Python 3 и ImageMagick:

| Дистрибутив | Установка зависимостей |
| --- | --- |
| Ubuntu, Debian, Linux Mint, Pop!_OS | `sudo apt install git python3 imagemagick` |
| Fedora, Nobara и другие на DNF | `sudo dnf install git python3 ImageMagick` |
| Arch, Manjaro, EndeavourOS | `sudo pacman -S git python imagemagick` |
| openSUSE Tumbleweed / Leap | `sudo zypper install git python3 ImageMagick` |

```bash
git clone https://github.com/romanovevgeniy/pure-color-satin-gnome-icons.git
cd pure-color-satin-gnome-icons
python3 install.py
```

ImageMagick нужен только для сборки. Для готового пакета достаточно Python 3. Тема автоматически активируется в GNOME. В других окружениях выбери её в настройках внешнего вида. Для установки без активации используй `--no-activate`.

Опционально, для приложений с абсолютным путём к иконке:

```bash
python3 install.py --fix-launchers
```

Команда создаёт локальные переопределения Zed и AmneziaVPN при необходимости, сохраняя исходную конфигурацию. Для этой опции нужен PyGObject.

## Готовые пакеты

Скачай пакет из [GitHub Releases](https://github.com/romanovevgeniy/pure-color-satin-gnome-icons/releases), когда релиз опубликован, либо артефакт `linux-packages` успешной [сборки GitHub Actions](https://github.com/romanovevgeniy/pure-color-satin-gnome-icons/actions).

| Дистрибутив | Команда |
| --- | --- |
| Ubuntu, Debian, Mint, Pop!_OS | `sudo apt install ./pure-color-satin-gnome-icons_0.2.0_all.deb` |
| Fedora и производные | `sudo dnf install ./pure-color-satin-gnome-icons-0.2.0-1.noarch.rpm` |
| openSUSE | `sudo zypper install ./pure-color-satin-gnome-icons-0.2.0-1.noarch.rpm` |
| Arch, Manjaro, остальные Linux | Распаковать универсальный архив `.tar.gz` и выполнить `python3 install.py` внутри папки. |

Используй фактическую версию имени скачанного файла. DEB/RPM устанавливают тему в `/usr/share/icons` для всех пользователей и не меняют личные настройки. ImageMagick не нужен. В GNOME выбери Pure Color Satin Crisp через GNOME Tweaks или командой:

```bash
gsettings set org.gnome.desktop.interface icon-theme PureColor-Satin-Crisp
```

Если ранее была установлена локальная тема, она имеет приоритет перед системным пакетом. При переходе на DEB/RPM удали локальную версию её установщиком. Системный пакет удаляется командами `sudo apt remove pure-color-satin-gnome-icons`, `sudo dnf remove pure-color-satin-gnome-icons` или `sudo zypper remove pure-color-satin-gnome-icons`. Перед удалением переключись на стандартную тему.

## Обновление

```bash
git pull
python3 tools/build.py
python3 install.py
```

## Переключение и удаление

```bash
gsettings set org.gnome.desktop.interface icon-theme PureColor-Satin-Crisp
gsettings set org.gnome.desktop.interface icon-theme Adwaita
python3 install.py --uninstall
```

Тему можно выбирать через GNOME Tweaks. Если кэш GNOME не обновился, может потребоваться повторный вход в сеанс.

## Особенности

- Единая форма, прозрачные края и выделяющие логотипы цветные подложки.
- Мягкий сатиновый объём вместо плоских картинок и агрессивного глянца.
- 10 размеров от 16 до 512 px, отдельная отрисовка и лёгкая резкость для дока.
- Пустая и заполненная корзина.
- Остальные системные и символические значки наследуются от Adwaita.

Полный перечень иконок и их технические имена: [каталог](docs/catalog.md).

## Совместимость

Исходная версия проверена на Fedora Workstation с GNOME и Wayland. CI собирает и проверяет изображения в контейнерах Ubuntu, Debian, Fedora, Arch и openSUSE. Контейнерная проверка не подтверждает поведение графического рабочего стола. GNOME остаётся основным окружением; другие окружения требуют дополнительного тестирования. При отсутствии специальной иконки GNOME использует стандартную.

## Развитие проекта

Предлагай новые иконки в Issues, прикладывая название приложения и значение `Icon=` из его desktop-файла.
[Руководство для разработчиков](CONTRIBUTING.md) · [История изменений](CHANGELOG.md).

Код установки и сборки распространяется по [MIT](LICENSE). Художественные материалы и права на сторонние товарные знаки оговорены отдельно в [ARTWORK.md](ARTWORK.md).
