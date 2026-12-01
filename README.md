# Keylogger

Keylogger is a planned browser-based typing activity demo. Start a session, focus the practice area, and see how many keys you press there. The app keeps the count in memory until you reset, start a new session, or close the page.

## First release

The first release is a single page with Start, Stop, and Reset controls, a focusable practice area, and a session count. Tracking begins with an explicit Start and ends when the practice area loses focus or the page becomes hidden.

## Project documents

- [Product spec](docs/SPEC.md) defines session behavior, input handling, and release criteria.
- [Implementation roadmap](docs/ROADMAP.md) breaks the work into agent-sized tasks.
- [Agent instructions](AGENTS.md) describe how to work in this repository.

The repository is at the planning stage. The first implementation task is [KL-01](docs/ROADMAP.md#kl-01--build-the-session-controls).
