---
name: topview-script-editor
description: "Edit Topview Drama Studio scripts or Canvas scene cards directly, preserve approved coverage, and verify saved prompts and character/environment/prop bindings."
---

# Topview Script Editor
Identify the surface first: Drama Studio project/episode and Canvas canvasId/sceneNodeId have different contracts. Resolve from the user's target or current verified records; never substitute one for the other.
Use purpose-built available tools, then the authorized browser. Do not route routine edits through the in-app AI assistant or paid optimizer. A user-authorized single help question is different from requesting a rewrite.
Read the current saved script and references; save a before copy. Apply the smallest authorized change, preserving approved TV adaptation, dialogue, scene boundaries and shot cuts.
For Canvas read the installed operate-topview-canvas skill and current tool schema. Refresh capabilities before generation planning. Do not invent endpoints, IDs, model names or edit fields. Some relations may be create-only: inspect the actual contract, preserve the old version and update downstream targets when replacing a card.
For Drama Studio, inspect the current editor controls. Commit dependent edits serially. After each scene, verify text, duration, shot boundaries and references before moving on; autosave/rerenders may invalidate later fields. Do not use a batch of stale textbox handles.
Verification requires reopening/readback: compare the actual generation prompt, saved scene text, duration and attached media, not only a success toast. A tag alone is not an image attachment. Resolve character look, environment state and prop design separately. Record live evidence and time.
Known historical failure patterns to check, not assumed current bugs: Canvas scene text may save while a separate prompt field fails; asset-primary assignment may report success but read back empty; Drama Studio edits may drop shot boundaries. If encountered, use a supported explicit-input path and verify it, or report the affected operation incomplete.
Handoff to film-production-qa with before/after artifacts and effective input fingerprint. Do not render as part of a script-only request.

For take replacement or performance transfer, consult [Topview compatibility](../seedance25-shot-director/references/performance-transfer-topview.md). Body Swap, Canvas, REST and Drama Studio are distinct surfaces. Verify the episode's accepted-clip import/replacement path before promising reintegration, retain the original take, and do not move the production to Canvas without authorization.
