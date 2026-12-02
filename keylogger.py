#!/usr/bin/env python3

import argparse
import curses
import json
import os
import sys
import termios
from collections import deque
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile


STOP_KEY = "\x13"
CONTROL_KEYS = {
    "\b": "Backspace",
    "\t": "Tab",
    "\n": "Enter",
    "\r": "Enter",
    "\x1b": "Escape",
    "\x7f": "Backspace",
    curses.KEY_BACKSPACE: "Backspace",
    curses.KEY_ENTER: "Enter",
}


def key_name(key):
    if key in CONTROL_KEYS:
        return CONTROL_KEYS[key]
    if isinstance(key, int):
        return curses.keyname(key).decode("ascii")
    return key


def markdown_entry(key):
    timestamp = datetime.now().astimezone().isoformat(timespec="milliseconds")
    encoded_key = json.dumps(key).replace("`", r"\u0060")
    return f"{timestamp} `{encoded_key}`  \n"


def preview_label(key):
    if key == " ":
        return "Space"
    if len(key) == 1 and "\x01" <= key <= "\x1a":
        return f"Ctrl+{chr(ord(key) + ord('@'))}"
    if not key.isprintable():
        return json.dumps(key)[1:-1]
    return key


def recent_input_line(recent_keys, columns):
    prefix = "Recent input: " if columns >= 28 else ""
    remaining = columns - len(prefix)
    visible_keys = []
    for key in reversed(recent_keys):
        label = f"[{key}]"
        # Allow two columns for each non-ASCII character so wide keys fit.
        width = sum(1 if char.isascii() else 2 for char in label)
        if width > remaining:
            break
        visible_keys.append(label)
        remaining -= width + 1
    return prefix + " ".join(reversed(visible_keys))


def show_status(screen, log_path, recent_keys):
    screen.erase()
    height, width = screen.getmaxyx()
    lines = (
        "Recording terminal input. Ctrl+S to stop.",
        recent_input_line(recent_keys, width - 1),
        f"Log: {ascii(str(log_path))}",
    )
    for row, line in enumerate(lines[:height]):
        if width > 1 and line:
            screen.addnstr(row, 0, line, width - 1)
    screen.refresh()


def configure_stop_key(input_fd):
    settings = termios.tcgetattr(input_fd)
    # Allow Ctrl+S through flow control and read Ctrl+C as input.
    settings[0] &= ~termios.IXON
    control_chars = settings[6]
    if control_chars[termios.VINTR] == b"\x03":
        control_chars[termios.VINTR] = bytes([os.fpathconf(input_fd, "PC_VDISABLE")])
    termios.tcsetattr(input_fd, termios.TCSANOW, settings)
    curses.def_prog_mode()


def record_session(screen, input_fd, output_dir):
    configure_stop_key(input_fd)
    with NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=output_dir,
        prefix="keystrokes-",
        suffix=".md",
        delete=False,
        buffering=1,
    ) as log:
        log_path = Path(log.name)
        recent_keys = deque(maxlen=32)
        try:
            show_status(screen, log_path, recent_keys)
            while True:
                key = screen.get_wch()
                if key == STOP_KEY:
                    return log_path
                if key != curses.KEY_RESIZE:
                    name = key_name(key)
                    log.write(markdown_entry(name))
                    recent_keys.append(preview_label(name))
                show_status(screen, log_path, recent_keys)
        except KeyboardInterrupt:
            return log_path


def main():
    parser = argparse.ArgumentParser(description="Record input typed into this terminal.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("."),
        help="directory for the Markdown log (default: current directory)",
    )
    args = parser.parse_args()

    if not sys.stdin.isatty() or not sys.stdout.isatty():
        parser.error("launch this program in an interactive terminal")

    try:
        input_fd = sys.stdin.fileno()
        if os.tcgetpgrp(input_fd) != os.getpgrp():
            parser.error("launch this program in the foreground")
        log_path = curses.wrapper(record_session, input_fd, args.output_dir.resolve())
    except KeyboardInterrupt:
        return 130
    except (OSError, curses.error, termios.error) as error:
        print(f"Keylogger: {error}", file=sys.stderr)
        return 1

    print(f"Saved recording to {log_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
