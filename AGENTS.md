# Agent instructions

Read [README.md](README.md), the [product spec](docs/SPEC.md), and the [implementation roadmap](docs/ROADMAP.md) before making changes.

## Scope

- Attach keyboard handling to the dedicated practice area and count events only during an active, focused session.
- Keep session data in memory. Pass only aggregate counts and session state to other parts of the app.
- Keep the app self-contained. Global keyboard listeners, raw keystroke logging, persistent session data, and session data transmission are outside the project scope.

## Workflow

- Use one roadmap item as the unit of work. Check its dependencies and acceptance criteria before editing.
- Keep changes focused on that item and follow the existing project structure once code exists.
- Verify through the page’s normal controls. Use synthetic input in tests, and record the checks you ran and any that remain pending.
- Update the relevant roadmap checkbox when its acceptance criteria are met. Update the spec when the user approves a change to product behavior.
