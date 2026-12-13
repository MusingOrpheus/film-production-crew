# Blocking, optics and optional staging maps

Sources: supplied CINEDANCE_SKILL; CINEDANCE HIGGSFIELD SKILL (1).skill and its blocking, optics, physics-lighting references; tig-diagram (1).skill (tig-blocking-map v2). These were written for Seedance/Higgsfield. Cross-model effectiveness remains a test hypothesis.

Use concrete positions, body orientation, gaze target, action path and contact with landmarks when ambiguity affects meaning. Describe desired focus and perspective instead of relying only on a lens name. Exact field-of-view degrees in a prompt are requests, not calibrated optics. Do not force blurry foregrounds, deep focus, hard cuts or backlighting onto every shot.

Optional staging reference:
- Build from an inspected, approved source frame and explicit layout. A camera-view diagram can preserve crop, relative scale, pose and facing; a separate top-down plan can help the human/agent reason about the set.
- If a diagram is generated, inspect it before attachment. Correct anatomy/prop height, missing subjects, crop completion or geometry errors; text cannot be assumed to override conflicting pixels.
- Creator candidate: thin, distinct muted outlines, little stylistic detail; identify figures by color and map them to character IDs in the prompt. Keep letters out of the reference if they risk visible text leakage.
- Declare composition/position as the diagram's role, with appearance and style assigned to the approved art. Translate tags into the actual provider's binding syntax.
- Reference order is an experimental variable. The source recommends the diagram last; only use that ordering when it does not conflict with required provider roles. Do not displace the true start-frame slot.
- Keep the original source frame and versioned geometry record. On changes, update the coordinate/layout plan and reference version instead of repeatedly degrading a generated diagram.
- Inspect results for seat swaps, eyeline flips, phantom people, transferred outline colors, drawn textures or graphic backgrounds. Drop or simplify the map when it harms the shot.
- Use a map only when it earns its reference slot. It is not required for a simple close-up. Retain useful text blocking with or without one.

Optics baked into a location plate are a creator-reported control worth a bounded comparison, not a universal solution. Avoid conflating aspect ratio with optical behavior. Check whether a baked shallow focus or distorted frame hinders reverse angles or focus changes.
Do not import Midjourney-style flags (such as --v or --stylize) into another image tool, or seed-specific absolute output rules into unrelated projects.

For multi-person moving coverage, [The Foy Way](../../film-production-crew/references/foy-way.md#prepare-the-scene) uses an appearance binding for identity, a floor plan for room coordinates, and a blockout for camera route. Beat notes describe changing screen positions, gaze, actions and dialogue. When authorized, run a 3–5 second no-dialogue test through the risky action. First-frame errors point to the map or bindings. Drift after a move points to the camera route or conflicting beat instructions. Check eyelines against the axis when faces and positions hold.
