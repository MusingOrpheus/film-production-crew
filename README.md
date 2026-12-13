# Film Production Crew

A reusable hub for adapting approved stories, preparing reference assets, directing AI video shots, editing Topview production cards, and checking the actual saved inputs before rendering.

The twelve skills are reusable role instructions, not permanently running agents or a deployed service. The package supports different projects through a separate project packet. Project canon, scripts, assets, credentials, budgets, and generated media stay with each project.

## Start here

1. Read [the crew coordinator](skills/film-production-crew/SKILL.md).
2. Create a project packet using [these fields](skills/film-production-crew/references/project-packet.md).
3. Follow [the project setup guide](docs/project-setup.md).
4. For Topview, read [the editor skill](skills/topview-script-editor/SKILL.md) and [production checks learned in practice](docs/topview-production-checks.md).
5. For story, performance and blocking, start with [The Foy Way](#the-foy-way).

Invoke `$film-production-crew` from an installation of the crew skills and identify the project, source, intended result, and allowed actions. The Foy Way is a reference within that skill. Install or refresh the complete twelve-folder set in `skills/` from the revision you want to use so sibling links remain valid. An agent can also read the coordinator directly from a clone. Application access still requires the appropriate connected tools; these files alone do not provide accounts, rendering APIs, or spending authorization.

## Crew and model profiles

| Skill | Responsibility |
| --- | --- |
| [Production crew](skills/film-production-crew/SKILL.md) | Coordinate the workflow and handoffs |
| [Creative producer](skills/film-creative-producer/SKILL.md) | Adapt source, structure scenes, preserve approved story |
| [Concept artist](skills/film-concept-artist/SKILL.md) | Character, environment and prop references |
| [Cinematographer](skills/film-cinematographer/SKILL.md) | Blocking, coverage, camera and continuity |
| [Performance director](skills/film-performance-director/SKILL.md) | Acting, dialogue and stable voice identity |
| [Video prompt specialist](skills/film-video-prompt-specialist/SKILL.md) | Compile for the selected model and provider |
| [Topview script editor](skills/topview-script-editor/SKILL.md) | Direct script and production-card editing |
| [Production QA](skills/film-production-qa/SKILL.md) | Audit saved prompts and actual bindings |
| [Wan 3.0](skills/wan3-shot-director/SKILL.md) | Model-specific shot preparation and experiments |
| [Seedance 2.5](skills/seedance25-shot-director/SKILL.md) | Model-specific shot preparation |
| [Seedance 2.0 Mini](skills/seedance20-mini-shot-director/SKILL.md) | Model-specific shot preparation |
| [MiniMax H3](skills/minimax-h3-shot-director/SKILL.md) | Model-specific shot preparation |

Model names and available controls must be verified in the chosen provider. A profile is not evidence that every platform offers that version or accepts the same inputs.

## The Foy Way

[Read the full Foy Way playbook](skills/film-production-crew/references/foy-way-playbook.md) for all six lessons, crew exercises, the Gemini prompt, a worked scene card and a pilot. Invoke `$film-production-crew` and ask for **The Foy Way** to use it from an updated installation of the crew skills. [Draft PR #1](https://github.com/MusingOrpheus/film-production-crew/pull/1) tracks the GitHub integration.

- [Crew workflow and early rough-cut review](skills/film-production-crew/references/foy-way.md)
- [Gemini story editing](skills/film-production-crew/references/story-editing.md) and [project packet](skills/film-production-crew/references/project-packet.md)
- [Shot brief and storyboard reference rule](skills/film-cinematographer/references/shot-brief.md#storyboard-references)
- [Foyege research and viewing list](research/foyege-source-review.md) and [web source manifest](research/foyege-source-manifest.json)

## Templates and research

- [Shot brief](skills/film-cinematographer/references/shot-brief.md)
- [Voice Bible](skills/film-performance-director/references/voice-bible.md)
- [Project packet](skills/film-production-crew/references/project-packet.md)
- [Bounded experiment protocol](skills/film-production-crew/references/experiment-protocol.md)
- [QA contract](skills/film-production-qa/references/preflight-contract.md)
- [Creator-source review](research/creator-source-review.md)
- [Source names and hashes](research/source-manifest.json)
- [Foyege research and viewing list](research/foyege-source-review.md)
- [Foyege web source manifest](research/foyege-source-manifest.json)
- [Wan field notes and evidence levels](skills/wan3-shot-director/references/field-notes.md)
- [Optional performance transfer and take repair](skills/film-production-crew/references/performance-transfer.md)
- [Topview compatibility for performance transfer](skills/seedance25-shot-director/references/performance-transfer-topview.md)

Research separates documented capabilities, creator testimony, and local experiments. Source archives and screenplays are not redistributed here. No general model-quality guarantee follows from a guide or an unrelated successful film.

## Verification

Run from the repository root with Python 3.12:

```sh
python -m unittest discover -s tests -v
```

Check a prepared project packet:

```sh
python skills/film-production-qa/scripts/preflight.py /path/to/packet.json
```

The original twelve skill entrypoints passed validation; the mechanical QA suite contains 19 tests. Mechanical checks cannot inspect image identity, prove a live attachment, authorize a render, or judge a generated performance.

## First project: SuperHero U

[SuperHero U](https://github.com/MusingOrpheus/superhero-u) is the first production test; its canon and production artifacts remain in that repository/workspace. On 2026-10-16, the captured in-session readbacks for Episodes 1–6 passed checks for 299 intended generation cards, with two additional edit-only CCTV inserts. That pass did not verify rendered quality or solve Topview's observed restoration of old settings/references after reload. See [the operational notes](docs/topview-production-checks.md).

## Maintaining the hub

Update reusable process improvements here. Keep project-specific decisions in the project's packet and record the hub commit used for each production pass. Recheck affected inputs whenever source, references, settings, or prompts change. Model experiments require an explicit budget and reviewed outputs before promoting a technique to a default.
