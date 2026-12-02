# Implementation roadmap

Use the [product spec](SPEC.md) for expected behavior and [AGENTS.md](../AGENTS.md) for repository conventions.

## KL-01 — Record terminal input

- [x] Start recording when launched in an interactive foreground terminal and show a recording notice.
- [x] Show recent keypresses while recording. Verified text and named keys, terminal resizing, and saved entries in a Linux pseudoterminal.
- [x] Stop on `Ctrl+S` and restore the terminal.

## KL-02 — Write the Markdown log

- [x] Write one timestamped line per terminal input event.
- [x] Create a new log each time and support selecting an output directory.

## KL-03 — Verify terminal launch

- [x] Document launch from a regular terminal or an IDE’s integrated terminal.
- [x] Verify the entry point with synthetic input in a Linux pseudoterminal. Checked terminal isolation, key encoding, timestamps, separate logs, redirected input, and terminal restoration.
- [x] Verify `Ctrl+S` with terminal flow control enabled before launch. Checked that `Ctrl+C` is recorded as input and that terminal settings are restored on exit, on a log-open failure, and during suspension.
- [ ] Run a manual smoke test in an IDE’s integrated terminal and on macOS.
