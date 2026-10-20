# Wan 3.0 evidence notebook
Reviewed 2026-10-19; earlier source observations retain their dates. Reported model names/versions are those of the sources. Local render testing: none yet. The techniques below are candidates, not win-rate claims.

## Primary vendor contract
[Alibaba prompt guide](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-prompt-guide) and [usage guide](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-guide).
The vendor covers ordered media references, audiovisual shot descriptions, optional timed cuts and exclusions inside the prompt. The two pages give different typical shot-length suggestions; neither is a requirement to cut every few seconds. Capability combinations and API parameters must be checked at the actual provider. The downloadable wan3-pe skill is a source to inspect, not a substitute for preserving approved story intent.

## Firsthand paired experiments: PixelDojo
[Guide and embedded comparisons](https://pixeldojo.ai/guides/wan-3-0-prompting-guide).
Reported paired tests favor visible camera outcomes over bare terminology, observable acting over emotion adjectives, and state checkpoints for multi-event action. These findings concern adherence, not guaranteed beauty. On 2026-10-15 we opened the paired rack-focus players: the expanded example begins with the man blurred and later shows his face sharp; the bare example remains a wider, softer subject view. Different compositions limit causal attribution. No audio accuracy or seed reproducibility was independently verified.
Its pre-release feature exclusions conflict with newer Alibaba capabilities: do not inherit its “no editing/extension” claims as global rules. Its no-separate-negative-field statement does not mean exclusions are impossible. Role exclusions did not outperform its control in that particular test.

## Creator's own experiment: loose ordering
[Character sheet surfing test](https://www.reddit.com/r/Akool_Official/comments/1w9wyxk/prompting_wan_30_10_secs_character_sheet/) and [follow-up model comparison](https://www.reddit.com/r/Akool_Official/comments/1wcugpg/wan_30_vs_seedance_25_x_akool_who_did_it_better/).
Author reports a 10-second character-reference run using sequential action and an explicit closing composition rather than rigid subsecond timing. Text and comments inspected; complete video not independently graded. Commenters identify wardrobe continuity failures in both outputs. This is a useful alternative formulation, not evidence that Wan cannot follow timestamps or that either model always wins.

## Provider's own tests: Fuser
[Four same-prompt tests](https://fuser.studio/articles/wan-3-0-vs-wan-2-6).
One run per model/test; reports timed cuts working, plus framing drift from a first frame and small-text problems. This contradicts a blanket ban on timed Wan prompts. Its sample is too small for reliability claims; its prices and node limits do not transfer to Topview.

## Our production hypotheses to test
- Object interaction: name holder, contact, release and final resting state. Check for duplication and teleportation.
- Reveal: define what remains hidden until the reveal; do not describe a future event as present scenery.
- Ensemble: separate the current performer from background listeners; use identifiable positions and keep idle mouths closed.
- Lighting: identify a physical source and the surfaces it changes. Maintain exposure during a move rather than stacking incompatible style terms.
- Camera: specify the subject's screen position and what the move reveals. Test restrained coverage against spectacle only when the beat warrants it.
These are our directing decisions, not experimentally established Wan-only laws. Map each trial to one potential failure. Do not transfer Wan 2.x sampler, CFG, LoRA or local-ComfyUI settings to hosted Wan 3.0 without evidence.

## Search exclusions
Unattributed model-named SEO sites and copied official-guide summaries were not treated as primary experiments. The 2026-10-15 pass did not establish a standalone YouTube walkthrough. The later Oxen review below is transcript-based; it does not claim full audiovisual inspection.

## Provider guide: Venice (reviewed 2026-10-19)
[Adapter notes](venice-adapter.md) separate Venice's reported limits from the reusable final-prompt pass. Treat the examples as guidance, not measured reliability. Verify Topview independently.

## Provider demonstration: Oxen with Alibaba (reviewed 2026-10-19)
[Timestamped transcript review](oxen-transcript-review.md) covers speaker/audio binding, timed multishot, narrow video repair and continuation. The skill incorporates these as conditional workflows with verification; no local render trial or performance ranking is implied.

## Provider guides: OpenArt and Morphic (reviewed 2026-10-19)
[Review and provider boundaries](openart-morphic-notes.md). These supply preparation heuristics and QA questions, not controlled evidence of better output. Platform controls remain separated from the shared Wan instructions.
