# Product spec

## Session behavior

| Action | Expected behavior |
| --- | --- |
| Launch from an interactive terminal | Create a fresh log, show a recording notice, and begin reading terminal input. |
| Type into the running terminal | Show recent keypresses in order and append one timestamped line per input event delivered by the terminal. |
| Type in another window or in the IDE editor | Leave the log unchanged. |
| Press `Ctrl+S` | Stop recording, restore the terminal, and show the saved log path. |
| Launch with redirected input or output | Report that an interactive terminal is required. |
| Launch again | Create a separate log and preserve prior sessions. |

The preview holds up to 32 recent keys and displays as many as fit on one row. Backspace appears as a keypress and keeps the earlier keys visible until they scroll out of the preview.

## Log format

- Create `keystrokes-*.md` in the current directory or in the existing directory selected with `--output-dir`.
- Begin each line with an ISO 8601 timestamp that includes milliseconds and the local UTC offset. Follow it with the key as a JSON string inside a Markdown code span.
- Represent Enter, Tab, Backspace, and Escape by name. Other special keys use the names reported by the terminal library. Unicode characters and Markdown backticks can appear as JSON escapes.

The recorder works with input the terminal actually delivers. It can receive pasted text and keys repeated by the terminal. Standalone modifier presses and shortcuts intercepted by the terminal or IDE may produce no input. `Ctrl+S` serves as the exit command and is omitted from the log. During recording, `Ctrl+C` is treated as input when the terminal delivers it.
