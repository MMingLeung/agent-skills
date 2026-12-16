---
name: forwork-mode
description: >-
  Work in ForWork's style: /forwork-mode, feature closeout (verify then
  reflect→correct→no-prose in that order), short Chinese replies with clickable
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

1. **Verify.** Touch the matching project `verify-*` under `.cursor/skills/`. Run doctor, then related LIVE helpers. If the map drifted, `/maintain-verification-skill`. `/create-verification-skill` only for a **new** surface with no verify skill yet.
2. **Pit hardening order (fixed):** if this round left a repeatable pit, or agent docs grew duplicate rule tables next to checks, run in this order only:
   1. `/reflect` — list Accepted / Rejected / Backlog. **Do not edit skills until the human approves.**
   2. `/correct` — after approval, encode Accepted items as runnable checks (or types/structure). Prove FAIL on a real past mistake, then PASS.
   3. `/no-prose` — after the checks exist, delete prose that only restates those checks. Skip if nothing duplicate grew.
3. Do not run `/correct` before `/reflect` approval. Do not run `/no-prose` before the matching `/correct` checks exist (or already existed).

Done bar: LIVE_OK (or named invariants OK), evidence still on disk; if step 2 fired, reflect list was approved and correct/no-prose finished as applicable.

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
