# Product spec

## Goal

Let someone see a count of their own typing activity in a dedicated browser practice area. The first release is a local, single-page demo built with HTML, CSS, and JavaScript. The session count stays in memory.

## Session behavior

| Action | Expected behavior |
| --- | --- |
| Open the page | Show an inactive session and a count of `0`. |
| Choose Start | Clear the previous count, focus the practice area, and start a session. If the area cannot receive focus, stay inactive. |
| Press an eligible key | Add one to the count while the session is active and the practice area has focus. |
| Choose Stop, press Escape in the practice area, move focus elsewhere, or hide the page | End the session and keep the count visible. |
| Choose Reset | End the session and return the count to `0`. |
| Return to the tab or practice area | Stay inactive until the next Start. |
| Reload the page | Return to the initial state. |

An eligible event is a printable `keydown` in the focused practice area. Shift is allowed. Ignore auto-repeat, composition events, navigation keys, and combinations with Control, Alt, or Meta. Inspect the event only to decide whether to increment the count or end the session with Escape. Keep the aggregate count and active state as the session data.

## Interface

- Provide labeled Start, Stop, and Reset buttons, brief practice instructions, a visible session status, and a count.
- Give the practice area a visible focus indicator. Let Tab move focus away normally.
- Make session status changes available to assistive technology. Keep the count readable without announcing every increment.

## Release criteria

- A user can start, practice, stop, and reset using the keyboard alone.
- A printable press inside the active practice area increments the count once. Holds, ignored keys, input outside the area, and input after Stop do not increment it.
- Escape, focus loss, and tab switches stop the session. Returning to the page never restarts it.
- Starting again and reloading both begin with a fresh count. Session data is held only in memory and stays on the page.
