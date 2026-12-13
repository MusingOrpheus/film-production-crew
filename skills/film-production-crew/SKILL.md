---
name: film-production-crew
description: "Coordinate an AI filmmaking crew across projects, from approved source and reference assets through model-specific shot preparation, independent QA and render review."
---

# Film Production Crew
Use this workflow for a production assignment, not as a standing authorization to generate or change external projects. It also works without a Dot: a Dot can coordinate the same files when it has access.

## Load the production, not a remembered franchise
Resolve the requested workspace, application surface, project ID and episode/version. Read its current instructions and approved source. Distinguish RPG records, adapted screenplay, production derivative, Canvas and Drama Studio; similar episode numbers are not interchangeable. Use [project-packet.md](references/project-packet.md). Keep franchise canon, geography, period, colors, runtimes and budgets in the project packet, never in these shared skills.
Preserve useful prior work. A dated export is evidence of that date, not live application state. Identify conflicts and work on unaffected items while an essential decision is pending.

## Route work
All named skills are sibling folders in this package; read only those needed:
- ../film-creative-producer/SKILL.md: source-to-screen decisions and coverage.
- ../film-concept-artist/SKILL.md: character, environment and prop references.
- ../film-cinematographer/SKILL.md: blocking and shot design.
- ../film-performance-director/SKILL.md: acting tasks, listening beats and the Voice Bible.
- ../film-video-prompt-specialist/SKILL.md: one prompt specialist routing to the four model profiles.
- ../topview-script-editor/SKILL.md: direct saved script and binding changes.
- ../film-production-qa/SKILL.md: review the actual saved artifacts independently.
- ../wan3-shot-director/SKILL.md, ../seedance25-shot-director/SKILL.md, ../seedance20-mini-shot-director/SKILL.md, ../minimax-h3-shot-director/SKILL.md: compile a shot for the exact model and delivery surface.
These are reusable role instructions, not permanently running agents. Delegate only when authorized and tools permit. Otherwise perform labeled passes serially; disclose that self-review is not an independent agent review.

## Handoffs
Brief -> source/beat map -> approved art registry -> shot specification -> platform-specific prompt and input bindings -> saved readback -> QA -> authorized render -> output inspection -> accepted take.
Each handoff records inputs, artifact paths/hashes, decisions, remaining issues and the next owner. A failed render returns to the responsible role; it does not license a story rewrite.
Track script/asset/prompt revisions together. Any change to their effective content invalidates the affected QA result. Keep previous accepted takes.

Use the project packet and its scene, reference and take records as the production second brain. When the task calls for story notes, route the approved draft to [story editing](references/story-editing.md) and record accepted decisions before downstream work. Use [The Foy Way](references/foy-way.md) for scene-level performance, blocking and take selection. Route the relevant parts through the existing crew roles and keep the selected take range with the editorial handoff.

When the user asks for the full Foy Way guide, exercises or source material, open [the full playbook](references/foy-way-playbook.md). It includes the Gemini prompt, worked scene card, copyable shot brief and pilot.

No autonomous paid testing budget is implied by building the crew. Honor existing explicit generation authorization without repeatedly asking; otherwise finish the reviewable plan before requesting a spend decision. Never use a paid submit as capability discovery. Inspect an uncertain submission before retrying to avoid duplicate charges.
For experiments use [experiment-protocol.md](references/experiment-protocol.md); results remain untested until outputs are actually reviewed.

For scenes headed to an edit, have editorial [review an early rough cut](references/foy-way.md#early-rough-cut-review) as soon as the exchange can be watched. Use available takes and clearly marked placeholders to test whether the turn, pacing, and continuity work before polishing shots. Record pickup, timing and repair decisions on the scene card, then move toward picture lock. New picture changes after lock require updating affected sound/color deliverables; this does not imply permission to spend or publish.

For approved take repair or performance-guided character replacement, use [performance transfer](references/performance-transfer.md). Start with a direct edit candidate; add preprocessing only for a demonstrated need or authorized comparison. Preserve the selected project surface.
