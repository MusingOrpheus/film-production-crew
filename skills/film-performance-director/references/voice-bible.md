# Voice Bible and written voice conditions

Store one UTF-8 canonical text file per approved character voice and version in the project's production assets. Keep the metadata outside the block:
- character/voice ID, version, approval state and source;
- exact file path and SHA-256;
- optional approved voice sample/media ID;
- verified provider/mode and accepted test-take IDs.

The block should identify durable register, timbre, resonance, accent/dialect supported by canon, articulation and habitual cadence. Use plain audible qualities. Do not infer accent from a name or appearance. Do not use another project's example voice as a franchise character.
A proposed description is not approved vocal identity. Existing approved audio remains evidence; listen before describing it when possible and mark uncertain descriptors as proposals.

Copy the approved block verbatim into every relevant spoken shot. No synonym substitutions, shortening or spontaneous character-name variants. Canonical files avoid repeated manual transcription. Revisions create a new version and invalidate affected QA.
Keep separate:
1. VOICE IDENTITY — immutable approved block.
2. SCENE DELIVERY — whisper, restraint, effort, urgency, emphasis, tempo change justified by this scene.
3. DIALOGUE — exact words, speaker, on/offscreen status and feasible interval.
4. SOUND — room tone, practical sounds and score intent.

An occasional whisper must not redefine a baritone as a new breathy voice. Habitual cadence is a baseline, not an order to laugh or shout during every scene. Describe delivery deviations explicitly without changing the canonical block. Do not force mouths closed on silent characters who are visibly chewing or breathing; prevent unscripted speech instead.

Text does not consume a media-reference slot, but consumes prompt budget and is not a deterministic voice ID. Voice samples may still improve continuity. Test, with authorization, audio-only vs text-only vs both using the same words, performance target, framing and model settings. If seed control exists use paired seeds; still review multiple takes before making broad claims.
Score speaker assignment, perceived identity across clips, accent, cadence, intelligibility, exact words, lip sync and correct listening silence. Compare at matched listening levels without processing away defects. Record actual cost per accepted take, not just cost per request.

The local preflight supports optional voice_bible entries (speaker, path, sha256, approved), and shot voice_speakers. With enforce_voice_locks enabled, every dialogue speaker must have an approved canonical block reproduced exactly once in the prompt. Real sound quality still requires listening.
