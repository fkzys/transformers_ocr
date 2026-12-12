# Transformers OCR

Command and configuration reference.

## CLI

| Command | Description |
|---|---|
| `recognize` | Screenshot, crop, copy the text. Alias `ocr`. |
| `hold` | OCR a fragment and keep it for the next `recognize`. |
| `start` | Start the listener. `--foreground` runs it in the terminal. Alias `listen`. |
| `stop` | Stop the listener. |
| `restart` | Restart the listener. |
| `status` | Print state, platform, and model. |
| `download` | Create the venv and install manga-ocr. |
| `purge` | Delete the venv, model data, and the whole Hugging Face cache. Alias `nuke`. |

`recognize` and `hold` accept `--image-path PATH` to OCR a file instead of the screen.
The original file is never deleted; a temporary copy is staged in the runtime dir and removed after recognition.

## Crop overlay

| Action | Input |
|---|---|
| Select region | Left-click drag |
| Pan | Middle-click drag |
| Zoom | Scroll wheel / `+` / `-` |
| Rotate CW 90° | `r` |
| Rotate CCW 90° | `Shift+r` |
| Reset selection and fit view | `0` |
| Accept | Enter / Space |
| Clear selection | Right-click (when a selection exists) |
| Cancel | Escape / Right-click (no selection) / close window |

With no selection the whole screenshot is sent. Rotation changes only the view while the crop keeps the original orientation.

## Config file

The optional config file is `~/.config/transformers_ocr/config` with `$XDG_CONFIG_HOME` respected.\
File uses one `key=value` pair per line: `#` starts a comment line, inline comments are not supported, and unknown keys are ignored.\
Restart the listener after editing.

| Key | Description | Default |
|---|---|---|
| `model` | Hugging Face model or local directory | `tatsumoto/manga-ocr-base` |
| `clip_command` | Custom clipboard command | `xclip`/`wl-copy` |
| `force_cpu` | `yes` or `true` forces CPU inference | `no` |
| `screenshot_dir` | Existing directory for saved images and text | *(disabled)* |

### Models

The default is [`tatsumoto/manga-ocr-base`](https://huggingface.co/tatsumoto/manga-ocr-base), which ships safetensors weights with no pickle.

| Model | Notes |
|---|---|
| `tatsumoto/manga-ocr-base` | **Default.** Safetensors. |
| `jzhang533/manga-ocr-base-2025` | Safetensors. |
| `kha-white/manga-ocr-base` | Original model, pickle weights. |

```bash
echo 'model=jzhang533/manga-ocr-base-2025' >> ~/.config/transformers_ocr/config
transformers_ocr restart
```

Any Hugging Face model or local directory compatible with the manga-ocr architecture is accepted.

### Clipboard command

`%TEXT%` is replaced with the recognized text as one argument and without it the text is written to the command's stdin.
The command must exit within 10 seconds.

```bash
# Send directly to GoldenDict
echo 'clip_command=goldendict %TEXT%' >> ~/.config/transformers_ocr/config
transformers_ocr restart
```

### Screenshot saving

Set `screenshot_dir` to an existing directory to keep each result as `trocr_<YYYYmmdd_HHMMSS>.png` plus `.gt.txt` with the recognized text.
Only `recognize` saves while held fragments are written with the `recognize` that includes them.

```bash
echo 'screenshot_dir=/home/user/screenshots/ocr' >> ~/.config/transformers_ocr/config
transformers_ocr restart
```

## Usage

### Holding text

Held fragments live only in the listener and are cleared by `recognize` or when the listener stops.

### Image path

```bash
img=$(mktemp -u --suffix .png)
flameshot gui --path "$img" --delay 100
transformers_ocr recognize --image-path "$img"
```

### Purge

```bash
transformers_ocr purge
```

> This removes `~/.local/share/manga_ocr` and the **entire**
> `~/.cache/huggingface` directory, including models downloaded by other
> tools. Run `transformers_ocr download` afterwards.
