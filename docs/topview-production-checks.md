# Topview production checks from the first project

Observed in Drama Studio during SuperHero U preparation on 2026-10-16. These are historical findings to test, not universal claims about every Topview version.

- Confirm Drama Studio versus Canvas before editing. Preserve the selected project and approved source.
- Make authoritative Outline changes before dependent production-card edits. During the later cleanup, no top update/sync/regeneration bars were used, as requested by the user.
- Match source shot IDs to production cards. Extra custom cards can shift numbering; preserve them unless their removal is authorized.
- A scene-selection click can finish before the editor switches, or be affected by pending saves. Check the displayed source and selected card, finish the edit, leave it, and reopen it. An immediate successful fill is insufficient.
- Some possessive prop `@` labels caused owner characters to be attached. A plain `Attached prop reference (name):` label avoided the observed extra character while retaining the actual prop image. Verify this behavior in the current editor before adopting it.
- Remove unwanted reference chips before adding missing ones when the reference limit is full. Verify actual chips and media, not just names in the prompt.
- Compare the intended prompt body separately from a platform-added attachment header. Compare unique intended reference names. A stale auxiliary registry can omit a reference explicitly required by the approved prompt; reconcile the discrepancy rather than blindly removing the image.
- Check the actual model, duration, resolution, count, reference appearance variant and sound mode. Words inside the prompt do not set those controls.
- Silent beats require an explicit no-speech/no-lip-sync condition. Dialogue beats should identify the exact language, speakers and words; offscreen/radio speech must not animate an onscreen listener's lips.
- `EDIT ONLY — DO NOT GENERATE` is a workflow instruction, not proof the platform disables its Generate button. Exclude such cards from generation separately.
- Existing generated clips do not change when a prompt is corrected. Keep script-input QA distinct from output review.

## Unresolved persistence issue

Old model defaults and broad reference lists sometimes returned after reload/new-session entry. A competing-window notice was present, but no causal link was established. Do not claim that duplicate tabs caused the reset. Respect the user's request to keep other project tabs open.

The 299-card audit passed captured in-session reopened configurations across six episodes. It was not a simultaneous live snapshot and did not prove persistence across reload. Recheck effective inputs immediately before any future authorized render; record a reset as an unresolved blocker, not a pass.

## Evidence levels

Distinguish prepared locally, edited in the UI, reopened and matched, survived a new session, authorized to render, generated, and reviewed/accepted. Report the strongest level actually observed. Preserve before/after evidence in the project, and keep reusable lessons here.
