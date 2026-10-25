# Performance transfer: Topview compatibility

Reviewed 2026-10-25. Documentation review only; live account capability lookup was unavailable and Chrome project inspection timed out. No generation or account-setting change was made. This is not a READY record for any shot.

## Documented paths

- [Topview Body Swap](https://www.topview.ai/video-character-swap) advertises source-video plus character-image replacement while retaining performance and scene context. It acknowledges drift, especially with occlusions and crowded shots. Treat this as a direct candidate; the page does not establish the underlying model or Genjustsu preprocessing.
- [Topview API reference](https://docs.topview.ai/reference/image-to-video-v2-text-to-video-omni-reference-api-usage) documents Seedance 2.5 mixed references and `draftMode=true` with resolution 480. Ordinary 480p is not draft mode. The inspected page does not establish accepted-draft-to-HD completion.
- The installed Canvas contract describes `omniReferenceTaskType` values `auto`, `edit`, `extend`, conditional on live capability support. It requires genuine video for edits/extensions. REST fields, Canvas inputs and Drama Studio controls are separate interfaces.

## Routing decisions

For in-place appearance repair, prefer the user's selected surface when it exposes the required source-video/reference edit. For a new performance-guided shot use reference generation, preserving the intended distinction. Never transplant Enhancor payloads, IDs, human-face flags or limits into Topview.

Keep Drama Studio as the episode's production home when requested. This review did not verify its source-video editing controls, draft completion or repaired-clip import. Inspect those before promising an entirely in-episode workflow. If a separate Body Swap or Canvas operation is needed, prepare that proposal without relocating the project; verify how the accepted result will return to the episode.

Genjustsu's depth, mask and mesh preparation and original-audio restoration are external steps unless Topview explicitly exposes equivalents. A prepared MP4 may be a candidate video reference, but its usefulness and precise audio handling require a bounded trial. Do not label it a supported special depth/mesh input solely because video upload exists.

For Canvas-owned tasks use its supported upload and capability-bound submit tools. Public REST documentation is evidence of product support, not permission to bypass Canvas ownership or inject unknown parameters. If live evidence is unavailable, leave the packet PREPARED. No paid capability probes.

## Evidence to collect before a trial

Record current surface/model/mode, actual attachments and their roles, input/output timing, audio handling, quoted cost and any draft/finish linkage. Recheck draft completion separately from a resolution selector. Preserve the source take and final approved soundtrack. Use [the shared workflow](../../film-production-crew/references/performance-transfer.md) and Production QA for acceptance; no render is authorized by this note.
