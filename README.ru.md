# Pure Color Satin

Тема иконок для GNOME с объёмными матовыми материалами, насыщенными цветами и единой геометрией. Подходит для светлого и тёмного оформления, не пытаясь копировать другую операционную систему.

[English README](README.md)

![Коллекция Pure Color Satin](docs/preview.webp)

**257 иконок приложений · 99 папок · 16 устройств · 56 типов файлов · 2 состояния корзины · 10 размеров · GNOME**

[Мониторинг цен](docs/catalog.md) · [Посмотреть значок](docs/price-monitoring.png)

В коллекции есть ChatGPT, Claude, Gemini, Ollama, IDE JetBrains, терминалы, графические редакторы и игры. [Все идентификаторы иконок](docs/catalog.md).

![Папки и типы файлов Satin](docs/files.webp)

![Camera · Screenshots · Stage · Wallpapers · Снимки экрана](docs/pictures.webp)
![AnyDesk · Camera · Recordings](docs/videos.webp)

Файловый менеджер выбирает значки по MIME-типу. Предпросмотр содержимого может заменить значок. Для некоторых папок, например Git и облачных хранилищ, значок нужно выбрать вручную. В размерах 16 и 24 пикселя папки, файлы и восемь приложений GNOME используют упрощённые рисунки.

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
| Ubuntu, Debian, Mint, Pop!_OS | `sudo apt install ./pure-color-satin-gnome-icons_1.4.2_all.deb` |
| Fedora и производные | `sudo dnf install ./pure-color-satin-gnome-icons-1.4.2-1.noarch.rpm` |
| openSUSE | `sudo zypper install ./pure-color-satin-gnome-icons-1.4.2-1.noarch.rpm` |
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

## Дополнительно: живой календарь и автоматическая тема (экспериментально)

Расширение GNOME **Pure Color Satin Dynamic** устанавливается отдельно.
Оно создаёт 31 вариант иконки календаря с числом дня месяца и обновляет
значок GNOME Calendar в оболочке. Иконка применяется только при активной
теме Pure Color Satin.

```bash
python3 install-dynamic.py
gnome-extensions prefs pure-color-satin-dynamic@romanovevgeniy.github.com
```

Нужны GNOME Shell, Python 3, ImageMagick, fontconfig, жирный шрифт без
засечек и `glib-compile-schemas` (обычно входит в GLib). Если GNOME не
обнаружит новое расширение, выйди из сеанса, войди снова и включи его в
менеджере расширений. Целевые версии GNOME 46–51; работа в реальном GNOME и
Dash to Dock ещё требует пользовательской проверки. Другие расширения
динамических иконок лучше отключить.

Календарь и автоматическая смена темы включаются независимо. По умолчанию
обе функции включены: светлая тема с 07:00, тёмная с 20:00 по местному времени.
В настройках можно выбрать восход/закат, ввести координаты города и подтвердить
их. Солнце рассчитывается приблизительно и без интернета, включая полярный день
и ночь; до подтверждения координат используются заданные часы. Меняется системный
режим GNOME, а не отдельные темы приложений. Ручной выбор сохраняется до
следующего перехода по расписанию или изменения настроек расписания.

Удаление: `python3 install-dynamic.py --uninstall`. Последний выбранный режим
сохраняется. Проверка логики расписания: `node tests/test-schedule.mjs`.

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

## Значки для именованных папок

После установки темы для текущего пользователя запусти в сеансе GNOME с GIO и GVfs.

```bash
python3 tools/folders.py          # посмотреть список
python3 tools/folders.py --apply  # назначить значки
python3 tools/folders.py --undo   # отменить назначения
```

Скрипт проверяет только непосредственные подпапки домашнего каталога, Documents, Projects, Downloads, Pictures и Videos, а также их русских аналогов. Отдельно проверяется каталог `~/Postman/files`. Он пропускает символические ссылки и папки с собственными значками. Полный список имён есть в [скрипте](tools/folders.py). Для новых папок повтори команду с `--apply`. Фоновая служба не нужна. Перед удалением темы выполни `--undo`.

Для Camera, Screenshots, Снимки экрана, Stage и Wallpapers в Pictures используй `python3 tools/folders.py --apply --pictures-only`. Чтобы отменить только эти назначения, замени `--apply` на `--undo`.

Для AnyDesk, Camera и Recordings в Videos используй `--videos-only`. Для обеих папок сразу выполни `python3 tools/folders.py --apply --media-only`.

### Папки приложений

![Папки приложений](docs/app-folders.webp)

После установки темы выполни в терминале GNOME одну из команд.

```bash
python3 tools/folders.py --apps-only           # показать найденные папки
python3 tools/folders.py --apps-only --apply   # назначить значки
python3 tools/folders.py --apps-only --undo    # отменить назначения этой группы
```

Скрипт сопоставляет точные имена без учёта регистра. Например, значок Claude получат `~/Documents/Claude` и `~/.claude`, а значок Postman получат `~/Postman` и `~/Postman/files`. [Все варианты названий](docs/catalog.md#application-folder-names) включают и пользовательские имена. Приложения могут использовать другие пути. Скрипт не создаёт папки приложений. Для новых папок запусти назначение ещё раз.

## Устройства, Linux и разработка

![Накопители, периферия и устройства](docs/devices.webp)

GNOME выбирает значок по имени, которое запрашивает приложение. Если система сообщает об SSD как об обычном диске, появится общий значок. Символические значки верхней панели и боковой панели остаются системными.

![Системные каталоги и папки проектов](docs/development.webp)

После установки для своего пользователя открой терминал в каталоге темы. Для назначения нужны GIO и GVfs в сеансе GNOME. Первые две команды только показывают список. Укажи каталог своего проекта вместо примера.

```bash
python3 tools/folders.py --system-only
python3 tools/folders.py --project ~/Projects/demo --files
python3 tools/folders.py --system-only --apply
python3 tools/folders.py --project ~/Projects/demo --files --apply
```

Для отмены замени `--apply` на `--undo`, сохранив остальные параметры. Команда `--undo` без указания области отменяет все сохранённые назначения. Скрипт оставляет сторонние значки и пропускает символические ссылки. Повтори назначение для новых файлов.

Системный режим проверяет `/etc`, `/home`, `/boot`, `/usr`, `/var`, `/tmp`, `/dev`, `/opt`, `/mnt`, `/root`, а также `~/.config`, `~/.ssh`, `~/.local` и `~/.cache`. Назначения хранятся в пользовательских метаданных. Запускай без sudo. Недоступные папки и файловые системы без поддержки метаданных могут остаться без значков.

Режим проекта обходит выбранный каталог. Он назначает значки самим папкам `.git`, `node_modules`, `vendor`, `build`, `dist` и `bin`, пропуская их содержимое. Скрытые каталоги пропускаются, кроме `.github`. Содержимое файлов не читается.

![Дополнительные типы файлов](docs/formats.webp)

Значки форматов подбираются по MIME-типу. Параметр `--files` дополнительно распознаёт `go.mod`, `go.sum`, `Dockerfile`, `Containerfile`, Compose, `.env`, `.gitignore`, INI, CONF, SERVICE, PEM, KEY и CRT по имени. Проверь список перед применением, особенно для `.key`, если в проекте есть презентации Keynote. Ассоциации приложений не меняются. Миниатюры могут скрывать значки.
