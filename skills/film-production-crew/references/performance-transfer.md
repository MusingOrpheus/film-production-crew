# Optional performance transfer and take repair

Use when an approved source performance has valuable timing, movement or camera work to preserve while changing a subject's appearance. This supplements source-to-screen production; it does not replace writing, staging or reference preparation. Adding this workflow does not install third-party software or authorize uploads, preprocessing charges or rendering.

## Select the least complex useful route

1. Identify the accepted source take and what specifically fails. Distinguish in-place replacement from a new shot guided by motion. A source with poor acting or wrong timing is not automatically worth preserving.
2. Map each input separately: motion/performance master, intended identity, wardrobe, environment and final audio master. Preserve approved references and canon. For footage that only guides performance, explicitly exclude its costume, face and set from the new design.
3. Check direct source-video editing or character replacement first. Use depth, subject isolation or facial tracking only when a demonstrated defect or an authorized comparison justifies additional processing. Do not assume more preprocessing improves the result.
4. Before spending, record the exact provider, product surface, model, input roles, mode, estimated preprocessing/generation costs and bounded attempt count. A method demonstrated with one provider is not a supported mode on another. For Topview, read [compatibility notes](../../seedance25-shot-director/references/performance-transfer-topview.md).

## Prepared performance inputs

Keep the original unchanged. When using a prepared motion clip, record its relationship to the source: trim interval, frame rate, frame count, dimensions, duration, audio offset and transformations. Review the entire prepared clip before submission, including occlusions, hands, hair edges, props crossing the subject, mask leakage and tracking gaps. Bind review to the exact files and prompt; any preparation change invalidates it.

Depth/mesh images are guidance, not the desired final skin texture or color palette. Name the reference that supplies final appearance and the source that supplies background/camera. Ask that helper overlays disappear, then inspect the result for their remnants. Separate hair, build and clothing replacement from a face-only request when the approved intent is full-character replacement. Tracking intended for one face must not be assumed to preserve an ensemble.

## Audio and performance

Choose the final soundtrack before transfer. Options are an already accepted source track, a separately approved character performance, or authorized native generation. Restoring source audio retains the source voice; it does not convert a stand-in into the character's canonical voice. The Voice Bible remains the identity reference, while a timed recording establishes this take's delivery. If replacement audio changes timing, reassess visual synchronization rather than laying it over mismatched mouth movement.

Keep original and processed tracks distinct. Do not impose a fixed pitch shift as a universal production step. Use processing only for a stated audio need, and verify duration and intelligibility. Quiet shots may need room tone but no words. A source without audio must be supported explicitly by the chosen preparation path; never invent dialogue to satisfy a tool.

## Completion and acceptance

A provider's accepted-draft completion, a fresh generation using the draft as reference, and ordinary upscaling are different operations. Use task-based completion only when the actual route documents it; save draft and completion IDs separately. Preserve the accepted draft. Never represent a new generation as guaranteed identical finishing.

After an authorized render, compare the full source and result with sound: performance cues, speaking/listening timing, identity and wardrobe, object contact, camera/background, overlay removal and soundtrack synchronization. Check both beginning and ending for clipped speech, timing drift or an artificial frame hold. Exact audio-file preservation does not prove lip sync. Record costs per accepted take, including preprocessing and failures, rather than relying on advertised generation prices.

Return the candidate, source/input hashes, provider evidence/date, review notes and unresolved issues to Production QA. Keep readiness separate from authorization. Resume an uncertain paid job by checking its stored status rather than submitting again.

## Evidence and limits

Reviewed 2026-10-25: [Sirio Berati / TEIN repository](https://github.com/sirioberati/Genjustsu-Open-Source-Workflow), [integration notes](https://github.com/sirioberati/Genjustsu-Open-Source-Workflow/blob/main/docs/ENHANCOR-API.md), [validation report](https://github.com/sirioberati/Genjustsu-Open-Source-Workflow/blob/main/docs/VALIDATION.md), [audio implementation](https://github.com/sirioberati/Genjustsu-Open-Source-Workflow/blob/main/audio_workflow.py), and [walkthrough](https://www.youtube.com/watch?v=d6spCMcfkew). Full transcript read; demonstration videos not independently graded. No local execution or render trial.

The package combines depth/segmentation and optional facial tracking with Enhancor Seedance. It restores the source soundtrack after generation. Its validation report describes a successful macOS run; mesh modes are experimental and aimed at a centered single speaker. Windows setup is directed to WSL2. Treat these as author-reported observations, not general reliability evidence. The video's claimed reconstruction of another product's internals is unverified. Filter-workaround claims are not adopted as quality techniques.

Enhancor-specific draft completion uses the accepted request ID, not a re-uploaded movie. The packaged media-hosting defaults use public URLs; assess destinations and retention before uploads. Prefer a selected provider's supported upload mechanism when adapting. Hosted preprocessing remains billable even when the local application is open source. Code/documentation licensing and example-art/media licensing differ; this hub links the source without copying its code or media.

[TheoreticallyMotion Control](https://theoreticallymedia.com/tools/theoretically-motion-control/) is another candidate when a rehearsal supplies exact body timing. The creator documents local pose and depth processing and reports that the generator can sometimes ignore the reference. Confirm the input role on the chosen route. Compare the prepared reference with the ordinary rehearsal clip and score the same performance, identity and continuity. This is separate from the camera blockout in [The Foy Way](foy-way.md) and has no local trial result here.
