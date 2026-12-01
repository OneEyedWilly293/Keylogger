# Implementation roadmap

Start with KL-01. Use the [product spec](SPEC.md) for expected behavior and [AGENTS.md](../AGENTS.md) for repository conventions.

## KL-01 — Build the session controls

- [ ] Create a single page with Start, Stop, and Reset, a focusable practice area, session status, and a count display.
- [ ] Wire up the in-memory session state and connect the controls to it.

**Acceptance.** The page opens with an inactive session and `0`. Start focuses the practice area and activates a fresh session. Stop ends the session. Reset clears the count and returns to inactive.

## KL-02 — Count eligible presses

Depends on KL-01.

- [ ] Attach the keyboard handler to the practice area and count eligible input according to the spec.
- [ ] End the session on Escape, focus loss, or a hidden page.

**Acceptance.** Known practice input produces the expected count. Repeated, ignored, or out-of-area input leaves the count unchanged. The session stays inactive after focus returns.

## KL-03 — Verify the first release

Depends on KL-02.

- [ ] Verify keyboard-only operation, visible focus, and accessible status and count.
- [ ] Run through the spec with synthetic or test input, including a second session and a page reload.
- [ ] Add local launch and verification instructions to the README.

**Acceptance.** Every release criterion can be checked locally using the documented steps. Record the browser used and flag any pending checks.
