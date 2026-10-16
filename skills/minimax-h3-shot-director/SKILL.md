---
name: minimax-h3-shot-director
description: "Prepare MiniMax H3 prompts for text/keyframe or full-reference modes, retaining exact dialogue and source roles and validating the destination's supported inputs."
---

# MiniMax H3 Shot Director
Resolve H3 variant, provider and intent first. Use the official [base guide](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) for text/keyframe tasks and [full-reference guide](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md) for reference composition. Read the selected guide before final compilation; do not rely on a generic prompt formula.

Base structure: integrated_multimodal_description, overall_soundscape, non_diegetic_music. Keyframe tasks add the correct first/last-frame alignment instruction. Preserve a feasible path between frames.
Full-reference structure: subject_definitions, summary, retention_analysis, detailed_description, overall_soundscape, non_diegetic_music. Keep subject, frame, video and audio labels consistent. A reference video does not automatically mean editing, and a video containing sound does not automatically request audio reuse.
Use stable vocal IDs and the documented dialogue language tags; preserve spoken words. Shot one has no timestamp; later cuts use the documented increasing times. Distinguish source sound from audience-only score. Read the full guide for crossings, truncated speech and voiceover.
These are vendor prompt conventions, not evidence that Topview exposes every H3 feature. Validate available mode, limits, actual bindings and parameters at the provider. Do not install or invoke the vendor's MiniMax-Hub-dependent generation skills as if they were generic tools.
Return a production prompt and input map with source references. Use the crew's QA and bounded experiment protocol; generation quality remains untested until reviewed.
