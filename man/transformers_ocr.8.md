---
title: TRANSFORMERS_OCR
section: 8
header: System Administration
footer: transformers_ocr
---

# NAME

transformers_ocr — screen OCR tool using Hugging Face transformers models

# SYNOPSIS

**transformers_ocr** [*options*] *command*

**transformers_ocr** [*options*] **recognize** [**\--image-path** *PATH*]

**transformers_ocr** [*options*] **hold** [**\--image-path** *PATH*]

# DESCRIPTION

**transformers_ocr** is an OCR tool that uses Hugging Face transformers models
(manga-ocr by default) to extract text from screen regions. It runs as a
background listener process that communicates via a FIFO pipe. A screenshot
is taken, optionally previewed for cropping, then sent to the OCR model.

Supports both X11 and Wayland. Requires a downloaded model (run **download**
once after installation).

# COMMANDS

**recognize** [**\--image-path** *PATH*]
:   OCR a part of the screen. Takes a screenshot and extracts text.
    If **\--image-path** is given, uses that file instead of a screenshot.
    Aliases: **ocr**.

**hold** [**\--image-path** *PATH*]
:   OCR a region and append the text to the hold buffer. Held fragments are
    joined with **、** and copied by the next **recognize**. **hold** does not
    touch the clipboard by itself.

**start** [**\--foreground**]
:   Start the background listener process. With **\--foreground**, runs in
    the current terminal. Aliases: **listen**.

**stop**
:   Stop the background listener.

**restart**
:   Stop and restart the listener.

**status**
:   Print listening status, platform, and model.

**download**
:   Create the virtual environment and download the OCR model files. Must be
    run once after installation.

**purge**
:   Delete the virtual environment, model data, and the entire Hugging Face
    cache. Aliases: **nuke**.

# OPTIONS

**-h**, **\--help**
:   Show usage summary and exit.

# CONFIGURATION

The optional configuration file is
**$XDG_CONFIG_HOME/transformers_ocr/config**
(default **~/.config/transformers_ocr/config**). It uses one **key=value**
pair per line; lines starting with **#** are comments and inline comments are
not supported.

**model**
:   Hugging Face model name or local directory compatible with the manga-ocr
    architecture. Default: **tatsumoto/manga-ocr-base**.

**clip_command**
:   Command used to copy text. **%TEXT%** is replaced with the recognized
    text; without it the text is written to the command's stdin.

**force_cpu**
:   **yes** or **true** forces CPU inference.

**screenshot_dir**
:   Existing directory for saved crops (**trocr_*.png**) and recognized text
    (**trocr_*.gt.txt**).

# ENVIRONMENT

**WAYLAND_DISPLAY**
:   Selects the Wayland capture backend. When unset, X11 is used.

**XDG_RUNTIME_DIR**
:   Holds the FIFO, PID, and lock files under **transformers_ocr/**.

**XDG_CONFIG_HOME**
:   Overrides the configuration directory.

# EXIT STATUS

**0**
:   Success, including handled conditions such as a cancelled screenshot or a
    missing clipboard program (reported via notification).

**1**
:   Startup or configuration error, for example the model is not downloaded.

**130**
:   Interrupted (Ctrl+C).

# FILES

**~/.local/share/manga_ocr/\***
:   Virtual environment and model data (populated by
    **transformers_ocr download**).

**$XDG_RUNTIME_DIR/transformers_ocr/**
:   FIFO, PID, and lock files used to control the listener.

**~/.cache/huggingface/**
:   Model weights downloaded on first use. Removed entirely by **purge**.

**~/.config/transformers_ocr/config**
:   Optional configuration file.

# SEE ALSO

**manga-ocr**(1)
