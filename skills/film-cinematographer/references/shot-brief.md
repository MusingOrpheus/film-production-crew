# Model-neutral shot brief

Adapted from the user's supplied Oneiric beat example and CINEDANCE archives. This is an editable production specification, not a mandatory literal payload for every model.

## Production record (outside generation prompt)
Project/episode/scene/shot and revision; approved source range/hash; estimated duration; aspect/model/provider/mode settings; reference IDs and roles; Voice Bible versions; review state; outstanding decisions. Mark proposals clearly here, never as draft chatter in the visual description.

## SCENE CONTEXT
One or two sentences: current visible action and emotional purpose. Include enough present circumstances to stand alone without narrating the whole plot.

## ACTIVE REFERENCES
For each actually visible character, location and necessary prop: exact platform handle, approved variant, role and only essential anchors. Identify offscreen voices separately from image requirements. Maintain an input ledger linking handles to actual media. A location plate need not dictate camera composition.

### Storyboard references

When a storyboard image is attached, bind it as a storyboard reference for shot planning. Use a separate approved still if the shot needs a first or last frame. Include this instruction in the generation prompt:

```text
Use <<<attached storyboard image>>> only as a storyboard reference. Do not use it as an actual video frame or directly reproduce the storyboard grid/cells.
```

When the provider supplies an attachment mention, replace the full placeholder with that mention and keep the rest of the wording intact.

## LOCATION MAP AND EYELINES
Camera side and axis; stable landmarks; foreground/midground/background; screen positions; body orientation and gaze targets; anatomical hand/prop states. If the camera crosses the axis intentionally, state the new mapping.

## FIRST FRAME / FORMAT
What is already visible and doing what at entry? Single continuous take or specified cuts? Do not add an opening wide to every close-up. A half-second insert can be too brief to orient the viewer and consumes model capacity.

## SEGMENTS
Use causal stages by default; add approximate intervals for precise cuts or speech. Per segment: framing, camera/focus outcome, action, actor task, listening response, state carried into the next segment.
The total must fit the requested clip, including reactions and edit handles. Do not duplicate the full dialogue in every block.

For the [Foy Way handoff](../../film-production-crew/references/foy-way.md#keep-one-scene-record), give each important response a specific trigger, visible or audible change and outgoing state. Link the overhead plan or blockout when it helps. Keep fixed world positions in the map so this section can focus on what changes during the shot.

## DIALOGUE
One canonical speaker/line list with on/offscreen status, delivery and time window when needed. An interruption must actually overlap the previous interval; if the desired effect is a reply after a beat, say so.
Spoken duration comes from performance, not line count. Separate overlapping action from additional silence to avoid double counting.
Record the outgoing speaker’s tail, what prompts the listener to enter and which breath, gaze or sound must carry through the cut when that handoff matters.

## AUDIO LOCKS AND SOUND
Load exact approved Voice Bible blocks for speakers. Separate scene delivery from vocal identity. Record room tone, causal effects and score if requested. Native syntax belongs to the model adapter.

## PHYSICS / LIGHTING / LOOK
Only relevant contact, weight, material and light-source behavior. Name exposure priority and intended visible optics. If the light source is extinguished, the illumination must change with it. Reference appearance can help anchor look but may constrain changing angles or focus.

## EXIT / CONTINUITY LOCKS
Record concrete last positions, hand states and emotional carryover. Prefer a few relevant constraints to repeated contradictory instructions. A close-up is not proof that a named background actor left the room.

## Compilation
Wan: use its current provider reference mentions and prompt conventions.
Seedance 2.5 on Topview: read the installed model reference for dialogue/music/subtitle syntax and mode semantics.
Seedance 2.0 Mini: check its own adapter; do not inherit 2.5 limits.
H3: translate this brief into the official base or full-reference field structure.
Preserve dialogue and voice-block contents through that translation.

## Review lessons from the supplied example
Sam is described as interrupting Rudy, but the listed 3.8s start follows Rudy's 3.6s end: choose an actual overlap or remove the interruption claim. The instruction that every nonspeaker's mouth stays closed conflicts with Sam chewing. Differentiate speech from visible eating. Written timing and natural-language action must agree.
