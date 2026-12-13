---
name: film-production-qa
description: "Audit saved film scripts, model prompts and actual reference attachments before rendering, then review generated clips against story and continuity requirements."
---

# Production QA
Read the saved artifacts independently of the author's success claims. If you wrote them yourself, call this a separate self-review pass; do not claim independent-agent validation.
Use the project's approved source and shot spec to check dialogue, emotional beats, duration, continuity, character knowledge, intended ending and approved adaptation. Distinguish a creative preference from a blocking error.
For every shot inspect:
- onscreen people, offscreen vocal sources, mentioned-only people and exact appearance variant;
- environment, props and power/effect state; hand/side/count/ownership changes;
- real attached media and their roles, not just names in the prompt;
- prompt/settings/model/mode/ordered inputs actually used by the render route;
- dialogue pacing, reactions and silence; realistic scheduling without truncating the story.

Check what changes during the shot and what the audience should feel at its end against the approved brief. Flag padding or incompatible actions, but retain motivated stillness and connected action stages; do not impose a twist or one-gesture rule.
Distinguish first-frame composition from identity-only references. Confirm the input role matches the mode and that simplifying a first-frame prompt has not removed necessary staging, dialogue, voice or continuity. Missing angle coverage is a review concern, not automatic permission to replace assets.
For an attached storyboard, confirm its binding is reference-only and the saved prompt includes the [storyboard reference instruction](../film-cinematographer/references/shot-brief.md#storyboard-references). In the rendered clip, check for storyboard cells, grid lines, or direct reuse of a storyboard panel as a frame.
Audit speech, ambience, Foley and score separately: a no-dialogue beat may still need breathing and room tone. Check pauses and sound events against visible action, and ensure an all-audio-off setting does not erase approved sound.
Check optional prompt rewriting and camera presets against the effective prompt and settings. Report unavailable effective-prompt evidence explicitly. Apply provider limits only to their own route; do not assume another platform's controls, interval editing or preservation guarantees exist here. For Wan source qualifications, see [the provider notes](../wan3-shot-director/references/openart-morphic-notes.md).

Use scripts/preflight.py for mechanical checks of a packet. It has no generation capability. Its success means only mechanical checks passed; it cannot see pixels, judge acting or validate a remote attachment by itself. See references/preflight-contract.md.
A readiness record binds to the effective input fingerprint, source hashes and evidence artifacts. Recompute it when content, assets, order or parameters change. Historic screenshots do not prove current remote state.
Report BLOCKED only for concrete blockers; PREPARED for a local draft with unresolved platform evidence; READY only after required human/agent visual checks and current readback. Authorization to submit is recorded separately.
After render watch the whole result with sound and check dialogue, lip sync, identity, motion, continuity, camera, artifacts and edit handles. Distinguish accepted output from merely completed generation. A poster frame cannot establish a good take. Record defect time and the smallest relevant correction; repeat only within authorization.
Use the shared crew experiment protocol for model comparisons. Never claim tested quality from a prompt alone.

When reviewing a [Foy Way pass](../film-production-crew/references/foy-way.md), check the first drift or missed cue against the actual identity binding, initial map, camera move and listener timing. Verify silence, interruptions and offscreen line tails with sound. Before discarding an otherwise useful take, check the selected range and any repair boundary in sequence. Log the defect, usable in/out and repair or retry decision. Visual and acting judgments stay in review, outside mechanical preflight.

For voiced shots, verify canonical Voice Bible blocks are unchanged and match the intended speakers; check scene delivery does not redefine vocal identity. Review time windows against claimed interruptions, silent beats and physical actions. Use the cinematographer's shot-brief reference for known contradictions. An approved text block is not proof of the rendered voice; listen across adjacent takes.

For performance-transfer or replacement tasks, apply [the shared acceptance checks](../film-production-crew/references/performance-transfer.md): review all prepared frames for mask/tracking faults, bind approval to current artifacts, compare the full source/result performance, and check hair/body/wardrobe replacement, background, helper-overlay remnants and soundtrack synchronization. Verify any draft-to-HD linkage on the actual provider. Source audio preservation alone does not prove lip sync. These are visual/audio review checks; the mechanical preflight script does not implement them.
