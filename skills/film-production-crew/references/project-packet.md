# Project packet
Create this in the chosen project's production area. These are fields, not invented values:
- project_id, name, root, output_directory; delivery surface and its verified URL/ID.
- source: approved script path, hash/revision, adaptation policy, approved ending; map source scenes to platform episode/shot IDs.
- direction: audience, format, visual style, period, pacing, language; separate fixed canon from proposed production choices.
- sources: authority and date of each ruling; unresolved conflicts.
- scene_record: scene ID and script revision; objectives, obstacle, dramatic turn and visible or audible cue; story notes with reviewer and disposition; links to shot, reference and edit records.
- asset_registry: entity key, type, look/state, approved image path/hash, remote asset ID, actual media ID/mention, evidence of attachment, evidence date.
- shot: source range, dramatic purpose, dialogue verbatim, emotional change, observable performance, on/offscreen/mentioned entities, start/end states, prop holders, camera, lighting, sound, duration and handles, post tasks.
- generation: exact provider/model/mode, live capability evidence/date, supported inputs, parameters, prompt file/hash, ordered role-to-media bindings.
- take_review: take and shot IDs, input and prompt revisions, attempt purpose and cost, earliest defect and timecode if any, usable in/out, decision, edit location or next owner.
- authorization: what may be edited/generated, available budget and retry limit, approval already given. Unknown is not zero or permission.
- QA: reviewed effective input fingerprint, evidence paths, reviewer type, blockers, passed scope. Distinguish draft prepared, local checks passed, live attachment verified, approved to submit and rendered/accepted.
Use stable entity keys rather than positional cast lists. One reference may supply several duties only when explicitly mapped; one duty must not silently borrow another asset's appearance.
Do not require custom sheets for every background object. Approved generic props may be text-defined; recurring identifiable designs need approved references. A mentioned absent person does not need to be rendered.

Use [The Foy Way scene record](foy-way.md#keep-one-scene-record) for the editorial and production handoff. These additional production notes can live beside the machine-readable preflight packet. The [preflight contract](../../film-production-qa/references/preflight-contract.md) governs the checker’s inputs.
