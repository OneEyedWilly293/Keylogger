# Agent instructions

Read [README.md](README.md), the [product spec](docs/SPEC.md), and the [implementation roadmap](docs/ROADMAP.md) before making changes.

## Scope

- Read input through the interactive terminal that runs the recorder in the foreground.
- Save each session to a separate local Markdown file. Keep the active recording notice visible until the session ends.
- Keep keyboard input limited to the running terminal, including when it is embedded in an IDE.

## Workflow

- Use one roadmap item as the unit of work. Check its dependencies and acceptance criteria before editing.
- Verify changes through the normal terminal entry point with synthetic input. Record the checks you ran and any that remain pending.
- Update the relevant roadmap checkbox when its acceptance criteria are met. Update the spec when the user approves a change to product behavior.
