# Transformers OCR

[![CI](https://github.com/fkzys/transformers_ocr/actions/workflows/ci.yml/badge.svg)](https://github.com/fkzys/transformers_ocr/actions/workflows/ci.yml)
[![Chat](https://img.shields.io/badge/chat-join-green)](https://tatsumoto-ren.github.io/blog/join-our-community.html)
![License](https://img.shields.io/github/license/fkzys/transformers_ocr)
[![Spec](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/fkzys/specs/refs/heads/main/version.json&maxAge=300)](https://github.com/fkzys/specs)

An OCR tool for the GNU operating system that uses `Transformers`.
Supports Xorg and Wayland.

> [Mining from manga](https://tatsumoto.neocities.org/blog/mining-from-manga.html)
> — a guide on using OCR for language learning with Anki.

This is a maintained fork of the [original project](https://github.com/Ajatt-Tools/transformers_ocr) by Ajatt-Tools.

https://user-images.githubusercontent.com/69171671/177458117-ba858b79-0b2e-4605-9985-5801d9685bd6.mp4

Screen capture and the crop overlay use native libraries like Xlib, D-Bus, SDL2 loaded via ctypes; no external screenshot tools are required.
The `manga-ocr`, `transformers`, and `torch` packages are installed into an isolated virtual environment under `~/.local/share/manga_ocr` to keep your system clean.

> If your machine is slow, consider using Tesseract instead.

## Docs

- **[usage](docs/usage.md)**
    - [CLI](docs/usage.md#cli)
    - [Crop overlay](docs/usage.md#crop-overlay)
    - [Config file](docs/usage.md#config-file)
        - [Models](docs/usage.md#models)
        - [Clipboard command](docs/usage.md#clipboard-command)
        - [Screenshot saving](docs/usage.md#screenshot-saving)
    - [Usage](docs/usage.md#usage)
        - [Holding text](docs/usage.md#holding-text)
        - [Image path](docs/usage.md#image-path)
        - [Purge](docs/usage.md#purge)
- **[notes](docs/notes.md)**
    - [Runtime layout](docs/notes.md#runtime-layout)
    - [Listener](docs/notes.md#listener)
    - [Logs](docs/notes.md#logs)
    - [Purge](docs/notes.md#purge)
- **[tests](tests/README.md)**

## Installation

### Arch Linux

Install from the AUR:

```bash
yay -S transformers_ocr-git
```

Install with [gitpkg](https://github.com/fkzys/gitpkg):

```
gitpkg install transformers_ocr
```

### Other distros (manual install)

**Step 1.** Install the dependencies for your platform.

<details>
<summary>Xorg</summary>

* [pip](https://pypi.org/project/pip/)
* [xclip](https://github.com/astrand/xclip) (clipboard)
* [libX11](https://www.x.org/) (screen capture)
* [SDL2](https://www.libsdl.org/) + [SDL2_image](https://github.com/libsdl-org/SDL_image) (screen capture and crop overlay)
* [libnotify](https://gitlab.gnome.org/GNOME/libnotify) (`notify-send`, optional desktop notifications)

</details>

<details>
<summary>Wayland</summary>

* [pip](https://pypi.org/project/pip/)
* [wl-clipboard](https://github.com/bugaevc/wl-clipboard) (`wl-copy`)
* [xdg-desktop-portal](https://github.com/flatpak/xdg-desktop-portal) (screen capture — usually already running)
* [SDL2](https://www.libsdl.org/) + [SDL2_image](https://github.com/libsdl-org/SDL_image) (it's optional but recommended; crop overlay)
* [libnotify](https://gitlab.gnome.org/GNOME/libnotify) (`notify-send`, optional desktop notifications)

</details>

On X11 the screenshot is saved through SDL2_image, so both SDL2 libraries are required for capture. On Wayland only the overlay needs them and without it the full screenshot is sent to OCR.

**Step 2.** Clone and install.

```bash
git clone 'https://github.com/fkzys/transformers-ocr.git'
cd transformers-ocr
sudo make install
```

To uninstall:

```bash
sudo make uninstall
```

## Setup

**Step 1.** Download the model and dependencies (once):

```bash
transformers_ocr download
```

The virtual environment is recreated on every run, so use it after a Python upgrade as well.
Model weights are downloaded to `~/.cache/huggingface` on the first recognition.

**Step 2.** Enable the systemd user service:

```bash
systemctl --user enable --now transformers_ocr.service
```

This is the recommended way to run the listener. The unit starts at login, runs the listener in the foreground, restarts it on failure, and is bound to `graphical-session.target`.

Check it with:

```bash
systemctl --user status transformers_ocr.service
```

Do not start the listener from the window manager. Bind keys to the client instead; the service keeps the model loaded and does the OCR.

## Hotkeys

**i3wm** (`~/.config/i3/config`):

```
bindsym $mod+o        exec --no-startup-id transformers_ocr recognize
bindsym $mod+Shift+o  exec --no-startup-id transformers_ocr hold
```

**Sway** (`~/.config/sway/config`):

```
bindsym $mod+o        exec transformers_ocr recognize
bindsym $mod+Shift+o  exec transformers_ocr hold
```

Press the key and select a region; the text is copied to the clipboard.
`hold` remembers fragments without copying; the next `recognize` joins them with `、` and copies the result.

See [Crop overlay](docs/usage.md#crop-overlay) for all controls and [CLI](docs/usage.md#cli) for every command.

## License

GNU GPL, version 3 or later.
