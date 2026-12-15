---
name: forwork-mode
description: >-
  Work in ForWork's style: /forwork-mode, feature closeout (verify maintain +
  conditional correct/reflect/no-prose), short Chinese replies with clickable
  file links, no commit/PR unless asked. Use when the user says forwork-mode or
  wants agents to follow ForWork conventions.
disable-model-invocation: true
---

# ForWork mode

Personal operating rules for agents. Reference other skills by path. Do not paste their bodies.

## Response style

- Reply in short Simplified Chinese.
- Local paths as Markdown links: `[name](file:///E:/...)` (forward slashes after the drive).
- No long AI framing. Lead with the result or the blocker.

## Feature closeout

When the user says the feature or fix is done, or asks to 收口, do this and stop:

1. Touch the matching project `verify-*` skill under `.cursor/skills/`. Run its doctor, then the related LIVE helpers. If the map drifted, run `/maintain-verification-skill` on that skill. Run `/create-verification-skill` only for a **new** user-facing surface with no verify skill yet.
2. If this round left a **repeatable** pit (same class twice or already corrected once), propose `/correct` with a runnable check first. Run `/reflect` and list Accepted / Rejected / Backlog. **Do not edit skills until the human approves.**
3. Run `/no-prose` only when agent-facing docs grew duplicate rule tables next to checks that already enforce them.

Done bar for closeout: LIVE_OK (or named invariants OK), evidence files still on disk, reflect list waiting if step 2 fired.

Point at repo skills when present, for example:

- `IntelligentProcurementManagement/.cursor/skills/verify-ipm-transfer-list-cover/`
- `IntelligentProcurementManagement/.cursor/skills/verify-ipm-tool-hub/`
- `IntelligentProcurementManagement/.cursor/skills/verify-ipm-regulatory/`
- IPM gates: `scripts/check_linux_portable_gui_invariants.py`, `scripts/check_transfer_list_cover_invariants.py`

## Process

- Do not `git commit`, push, or open a PR unless the human explicitly asks in that turn.
- Reflect skill edits stay proposals until approval.

## Skills

- Prefer slash or attached skills over inventing a parallel process.
- After a method works for a recurring failure, encode it (check script or verify map), not a longer AGENTS paragraph. See pstack `/correct` and `/reflect`.
