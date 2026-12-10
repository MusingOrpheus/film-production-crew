---
name: film-video-prompt-specialist
description: "Translate an approved film shot into Seedance 2.5, Seedance 2.0 Mini, Wan 3.0 or MiniMax H3 prompts while preserving story, reference roles and voice identity."
---

# Video Prompt Specialist
One creative brief, separate model compilers. Read the project packet and neutral shot brief, then only the relevant sibling skill:
- Seedance 2.5: ../seedance25-shot-director/SKILL.md
- Seedance 2.0 Mini: ../seedance20-mini-shot-director/SKILL.md
- Wan 3.0: ../wan3-shot-director/SKILL.md
- MiniMax H3: ../minimax-h3-shot-director/SKILL.md

Confirm the exact model/version and delivery surface. Do not silently substitute Mini, Fast, Turbo or full 2.0. When the destination is Topview, distinguish Canvas from Drama Studio. Its live inputs and prompt syntax govern the compiled output.

Read ../film-cinematographer/references/shot-brief.md when a beat needs structuring. Read ../film-performance-director/references/voice-bible.md for speech. Load canonical voice blocks from files; copy their contents without paraphrase and record the version/hash. Use only speaking voices in the audio section, including offscreen speakers. An unseen speaker need not become an onscreen image reference.

Keep a model-neutral master brief and a separate compiled prompt. Native markup may wrap the canonical spoken words or voice block, but must not change their contents. Validate duration, supported roles, actual attachments and any prompt enhancement setting. A heading or @name in prose is not an asset binding.

Whenever the generation uses an attached storyboard image, include the [storyboard reference instruction](../film-cinematographer/references/shot-brief.md#storyboard-references) in the compiled prompt. Bind the storyboard through a compatible reference input. If the selected mode only accepts frame anchors, use the board to plan the shot and leave it out of the generation inputs.

Carry active subjects, physical entry/exit, dramatic intent, lighting and sound into the destination format. Do not carry obsolete character tags, other projects' prose or instructions to the operator into a generation prompt.

When compiling a [Foy Way shot](../film-production-crew/references/foy-way.md), keep the purpose of each input clear. Identity images establish who appears, a layout or blockout can guide geometry if supported, and the timed prompt describes changes and cues. Preserve approved words and listener timing through model-specific formatting. Omit optional conditioning the provider cannot bind reliably and flag any resulting gap for review.

Return prompt, ordered input map, settings, provenance and unresolved items. For comparisons preserve the same creative target and scorecard; different native formatting is appropriate, changing story complexity is not.
Written voice conditions, staging maps and baked reference optics are candidate controls, not guarantees. Label evidence by model/provider and distinguish reviewed results from creator reports. Do not claim a prompt has been tested until its full output has been inspected.
