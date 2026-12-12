# Transformers OCR

## Runtime layout

- Client: `/usr/bin/transformers_ocr` runs on the system Python; no heavy
  dependencies.
- Listener venv: `~/.local/share/manga_ocr/pyenv`, created by `download` and
  recreated on every run.
- Model weights: `~/.cache/huggingface`, downloaded on the first recognition.
- Config: `~/.config/transformers_ocr/config`.
- Runtime and temporary files: `$XDG_RUNTIME_DIR/transformers_ocr/`
  (FIFO, PID, lock, screenshots, crops), or
  `$TMPDIR/transformers_ocr_<uid>/` when the runtime dir is unavailable.
- systemd user unit: `transformers_ocr.service` under `/usr/lib/systemd/user`.

## Listener

- Started by the first `recognize`/`hold`, or by the systemd unit; stays until
  `stop`, logout, or service shutdown.
- Loads the model once. Held text lives in memory and is lost when the listener
  stops.
- Starting an already running listener is a no-op.

## Logs

With the systemd unit, listener output goes to `journalctl --user -u transformers_ocr.service`.
A listener started automatically by the client discards its output, you can use `transformers_ocr start --foreground` to see it.

## Purge

`transformers_ocr purge` removes `~/.local/share/manga_ocr` and the entire `~/.cache/huggingface` directory, including models downloaded by other tools.
