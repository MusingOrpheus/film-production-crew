# The Foy Way

Use this playbook from [$film-production-crew](../SKILL.md). The repository integration is tracked in [draft PR #1](https://github.com/MusingOrpheus/film-production-crew/pull/1).

| What you need | Crew reference |
| --- | --- |
| Apply the workflow to a scene | [Crew workflow](foy-way.md) · [Project packet](project-packet.md) |
| Edit the story | [Gemini story-editing guide](story-editing.md) |
| Direct performance and staging | [Creator methods](../../film-performance-director/references/creator-methods.md) · [Blocking and optics](../../film-cinematographer/references/blocking-and-optics.md) |
| Prepare a shot from a storyboard | [Shot brief and storyboard reference rule](../../film-cinematographer/references/shot-brief.md#storyboard-references) |
| Review a cut or compare approaches | [Early rough-cut review](foy-way.md#early-rough-cut-review) · [Experiment protocol](experiment-protocol.md) |
| Read the supporting research | [Foyege source review](../../../research/foyege-source-review.md) · [Web source manifest](../../../research/foyege-source-manifest.json) |

If your installation contains only the `skills/` folders, open the repository’s research files from [PR #1’s Files changed tab](https://github.com/MusingOrpheus/film-production-crew/pull/1/files).

**The Foy Way** is our working title for a crew workflow inspired by Foyege’s public teaching and production interviews. The crew decides what changes in the scene, how the actors show it, and what coverage will make it legible. Gemini helps review the story. The production second brain stores the approved choices and gives everyone the same script, references, and take history. [Foyege’s course](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials) · [Theoretically Studio production record](https://theoreticallymedia.com/films/planet-hell-one-bullet/)

## Six lessons to bring into production

### 1. Make the opening happen to someone

Foyege checks whether the opening gives a character an immediate objective, an obstacle, and a reason delay has a cost. An unusual event gets attention. A choice under pressure earns the next beat. Reveal background when it changes what a character can do. A readable clue, gesture, or sound can carry a turn that would otherwise take several lines of explanation. Build the shot list from what the audience needs to learn or feel at each beat. Read the dialogue aloud to check that the actions and lines fit the runtime. [Story beats lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=c2110831-d8ac-4f23-a742-a8ff4d3758d0)

**Crew exercise.** Take one scene with a slow opening. Write what the protagonist wants in one sentence and identify the first action that shows it. Remove one piece of exposition and see whether the choices still make sense. Add a reaction shot only if it changes what the audience understands.

### 2. Test a face before giving it a performance

Foyege starts with a neutral character still and checks identity, skin, and light before directing an expression. He looks for believable differences across the face and a clear relationship between the light source and the highlights. A slow turn can reveal texture flicker, changes in facial structure, or highlights that follow the face incorrectly. In the series, he also described adding face or hairstyle references when a new look changed the character’s appearance. [Skin and lighting lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=c0464f49-3fa5-44fe-84a1-23ca900e37b1) · [Phoenix Tech interview](https://original.ifeng.com/c/8yKwxTVO2B3)

**Crew exercise.** Art approves a neutral reference and a matching side angle when needed. Give wardrobe and hair variants their own version labels. Test one slow turn with the lighting held steady. Check the still first, then compare the start, midpoint, and end of the turn before approving the reference set.

### 3. Direct a change the camera can catch

Start with what the person is trying to get, what just happened, and what they are trying to conceal. Decide what triggers a change and choose visible or audible behavior that expresses it. A failed start, a shift in gaze, or half a step back can make a reaction readable. Plan when it begins, peaks, and settles, and frame the part of the body the audience needs to see. Foyege presents facial action units as an optional calibration tool after plain language direction. He also says that heavy facial instructions can make restrained performances look exaggerated, so he often gives more context and leaves room for the model to interpret the reading. [Acting lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=8c865b0a-6ec9-4e11-ba08-8eaabacb1396) · [The Paper interview](https://www.thepaper.cn/newsDetail_forward_34602429) · [FoST interview on restrained acting](https://www.21jingji.com/article/20261116/herald/72d81952e56a603bae6bf9dc684b77a9.html)

**Crew exercise.** Keep one close-up framed the same way. Try the dramatic context and one or two cues first. Add a more specific cue only if the emotional turn is hard to read. Record the exact beat that improves or gets worse.

### 4. Direct the listener and the space between lines

Foyege breaks dialogue into speaking turns. Decide who holds the floor, what word or action makes the other actor react, and how the first person finishes or gives up the line. An interruption, silence, repeated word, and change of subject each serve a different intention. A listener can react while the speaker continues offscreen. Carry the breath, tail of the line, and emotional state through the cut. Foyege reviews the audio first, then checks that mouths, gaze, breath, and the cut support what he hears. [Dialogue lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=13f284fc-2e03-43d8-ac5b-4abd67ab1a59)

**Crew exercise.** Keep the lines fixed. Try a clean handoff and a second version with a motivated interruption or pause. Listen first. Then watch whether the listener changes only after the trigger and whether the reaction carries into the next shot.

### 5. Establish identity, room geography, and camera route

For a moving shot with multiple people, Foyege prepares character images tied to stable IDs, an overhead plan with positions and obstacles, and a rough 3D blockout that shows the camera path. Use the same IDs in the shot card, map, and actual reference attachments. The floor plan owns the initial position of people and furniture. The blocking preview shows what the camera can see and when. Timecoded direction describes changes during the shot, including movement, eyelines, reveals, and dialogue. In a moving shot, check the beginning, the reveal or occlusion, and the end. In a reverse angle, check where both actors look relative to the dialogue axis. [Multi-person camera blocking lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=d02dc077-58d5-4c05-973b-5072630cfcee) · [Group continuity lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=256bf560-2463-4245-aae7-6af460ba1263)

**Crew exercise.** Draw the room and block two people around a piece of furniture. Run a 3–5 second test without dialogue. Choose a move that actually exposes the risk, such as bringing the second person into frame after an occlusion. Look for identity, position, cast count, and eyeline errors. When the shot moves into a substantially different space, give the next segment its own map and match the entry state to the previous exit.

### 6. Diagnose the first error and cut for the scene

If the first frame is wrong, check the asset binding and map. If the room breaks when the camera moves, check the camera path and competing instructions in the beat notes. If the positions are right and the eyeline is wrong, check body orientation, screen direction, and the dialogue axis. When just the tail is broken, see whether a trim, insert, composite, or local replacement preserves the good part. A replacement needs matching entry and exit states, including pose, prop position, sightline, or line delivery. [Group continuity lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=256bf560-2463-4245-aae7-6af460ba1263) · [Local repair in the blocking lesson](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials/learn?lesson=d02dc077-58d5-4c05-973b-5072630cfcee)

In interviews, Foyege describes keeping a prompt fixed to audition different readings and changing it when the model misreads the direction. He sometimes keeps only two or three seconds of a ten-second result. He also describes using After Effects when generation does not give him a specific visual effect. The edit determines what to keep and whether a reaction or music cue lands in context. [Phoenix Tech interview](https://original.ifeng.com/c/8yKwxTVO2B3) · [The Paper interview](https://www.thepaper.cn/newsDetail_forward_34602429)

## What the crew keeps in the second brain

Use one scene card linked to one current script version. Store rejected takes and notes beside the scene when they can explain a later decision. The producer or coordinator maintains the record, the writer or director approves story changes, and editorial records the selected footage and its purpose.

| Record | What to capture |
| --- | --- |
| Scene and story | Scene ID, script version, what each person wants and hides, trigger, audience takeaway, unresolved question, approved changes |
| Character and space | Character IDs and reference versions, wardrobe and prop continuity, set or backplate, overhead plan, axis and camera path |
| Shot | Shot ID, beat served, framing, duration, visual and audio cues, adjacent shot entry and exit states, references actually attached |
| Take | Take ID, prompt version, model and settings, variable changed, attempt purpose, first problem and timecode, credits, usable in and out, decision |
| Handoff | Selected take, timeline location, remaining fixes, owner, next decision |

Reporting on Foyege’s LibTV workflow describes checking position and focus in stills, linking reusable cast and location references to shot nodes, and returning to generation when the edit exposes a missing reaction. One example has the listener’s shoulder soft in the foreground while the other character’s face stays sharp. The frame lets the audience see the reaction and who is watching it. The crew can use that pattern in the tracker and generator it already uses. For research into the actual production interface, reports mention future public canvases and a LibTV masterclass. Treat those as leads until a public project or course is available. [Report on the production canvas](https://c.m.163.com/news/a/LBN5E09G0531KHEM.html) · [Yangtze Evening News interview](https://www.yzwb.net/news/wy/202611/t20261128_417320.html)

## Gemini 4 story editor

For the first pass, open Gemini in Google and select **Gemini 4 Argon** if the account offers it. Google announced Gemini app access for Google AI Pro and Ultra. Start with a manual handoff. Use the current scene, a short creative brief, the relevant approved story and character facts, and one editorial question. Copy accepted decisions back into the second brain before preparing shot direction. [Open Gemini](https://gemini.google.com/) · [Google’s model availability notice](https://blog.google/innovation-and-ai/products/gemini-app/gemini-4-argon-availability/)

**Copy into Gemini**

> Act as the story editor for this scene. Use the attached script version and approved story facts. Keep the intended tone and character logic. Identify the scene’s immediate objective, obstacle, consequence, emotional turn, and what the audience can see or hear that makes the turn clear. Cite the scene ID and line or action that supports each note. Flag missing or conflicting information as a question. Give up to three issues in priority order. For each, explain the audience effect and suggest the smallest revision. Identify one beat worth preserving and one decision for the writer or director. Keep your edits at the story level unless I request new dialogue or coverage.

**Example handoff.** In an original scene, Mara needs Eli to sign a station transfer before the desk closes. Eli slides the unsigned form back. When he says someone already packed her locker, she stops asking him to sign and checks the name on the form. An editorial pass should establish what new fact changes her aim. The director can then decide whether the audience needs a readable insert of the name, Mara’s reaction, or both. Log that decision with the script version.

### Example scene card

This is a worked planning example for the original station scene. Timing is a starting point for a table read.

| Field | Example |
| --- | --- |
| Scene and intent | S01, script v01. Mara needs Eli’s signature before the last transfer closes. Eli wants Mara to see who approved the paperwork. She arrives asking for a favor and leaves suspicious of a decision already made. |
| Identity and room | C01 Mara, front of the desk by the entrance. C02 Eli, behind the desk beside the terminal. The form starts flat at the center and ends under Mara’s fingertips. Attach the approved version of both references to each relevant shot. |
| First coverage | Open in a two-shot on one side of the desk axis. Get a reverse on Mara for the reaction and an insert for the printed name. Keep screen direction consistent. |
| Performance | Eli slides the form back and says, “They already packed your locker.” On “packed,” Mara stops reaching for the pen. Her hand goes still, then she lowers her gaze to the form. Eli waits for her to look up. |
| Space test | Test the slide and one cut across coverage without dialogue. At the beginning, check who is on which side. After the slide, check the hand and paper. On the reverse, verify Mara’s gaze lands on the form. |
| Edit handoff | Let “locker” finish over Mara’s reaction if the timing supports it. Check whether the name insert clarifies the turn. Record the usable range and where the next shot picks up her gaze and hand position. |

### Copyable shot brief

Fill this in from the approved scene card. Attach the actual image or video references in the generator and verify which ID each one resolves to.

```text
Scene, shot, and approved script version
What changes for the audience in this shot
Character IDs and exact reference versions
Room plan and camera route, when needed
Framing, eyeline, and the opening image
Starting position and state of hands, props, and voices
Beat timings and exact lines
For each beat, record the actor’s objective, trigger, visible action,
voice or breath, listener response, and what the camera can see
Closing image and the state that must carry into the next shot
```

For each attempt, save the take ID, what changed, the earliest issue and its timecode, and the usable stretch. A correct but weak reading can get another take with the same direction. A misunderstood cue needs one clear change. A strong take with a narrow flaw gets an edit or repair check.

## First crew trial

Use a 15–25 second original scene with two characters, one shared prop, one emotional turn, and one edit or camera move that tests geography. Compare both production approaches using the same approved script, core character references, model, footage target, and overall generation budget. Record any Gemini-driven story revision separately. Evaluate it in the script pass, then use the same revised scene for both production arms.

1. **Record the baseline.** Use the crew’s current prompting and review workflow. Log preparation time, attempts, credit cost, and usable footage.

2. **Run the Foy Way version.** Use the approved beat brief, verify the attached references, map movement and eyelines, and run the short blocking test. Then generate the same coverage with specific performance direction.

3. **Review the cuts.** If feasible, show the two edits without labeling the approaches. Ask where the relationship changes and what caused it. Check identity, eyelines, geography, sound and reaction timing, and whether the takes cut together.

4. **Log what earned its place.** Compare total crew time, cost, attempts, usable seconds in the cut, and the editor’s repair time. Use the better performing steps on the next scene. When attributing an improvement, repeat the shot with just one change, such as the overhead reference or the listener cue.

The motion control tool discussed earlier adds a separate test when a shot needs an exact body action. Try a phone rehearsal or pose/depth reference alongside the existing input and score the same continuity and edit criteria. For a fixed two-person dialogue scene, the map and reaction timing can be tested first. [TheoreticallyMotion Control](https://theoreticallymedia.com/tools/theoretically-motion-control/)

## Viewing and source notes

**Start with Foyege’s own tutorials.** The free collection includes six written lessons, image examples, short demonstrations, and links to full lesson videos. On his Bilibili channel, the most relevant entries are [story beats (6:58)](https://www.bilibili.com/video/BV1Re8q6zEqQ/), [skin texture (5:25)](https://www.bilibili.com/video/BV1NnhP6PEaR/), [acting detail and facial movement (7:22)](https://www.bilibili.com/video/BV1Tnum6qEB5/), [dialogue timing and interruptions (5:40)](https://www.bilibili.com/video/BV1jLug6LEgp/), [multi-person blocking (5:58)](https://www.bilibili.com/video/BV1XggH63EeM/), and [Blender blockout examples (10:38)](https://www.bilibili.com/video/BV1GPYj6nEo3/). There is also a [38-second camera movement demo](https://www.bilibili.com/video/BV1Hhb56JE4P/). [Free collection](https://vibeshot.club/courses/foyege-ai-filmmaking-tutorials) · [Foyege’s Bilibili channel](https://space.bilibili.com/1383971575)

**Study two kinds of finished work.** The independent series index collects Foyege’s installments and links to creator posts. Look at a brief exchange and log what the reaction shot changes. Then compare with his original short *Xinsheng* (新生), for which his upload credits rough blockouts on about 80% of the film. Watch where camera geography reveals the next piece of information. The percentage is the creator’s own description. [Series index](https://malfoid.me/creators/foyege) · [Original short](https://www.bilibili.com/video/BV18kaS6zEt5/)

**Use the interviews for production context.** Foyege told Phoenix Tech he used Seedance 2.5 throughout the series and estimated roughly ¥500–1,600 in generation credits per episode. He had a LibTV contract and platform support, and described substantial time spent selecting takes. Use the credit estimate as context for his production. Budget our labor and iteration separately. His interviews also explain how he studies live-action performances and brings sound and music into the edit. One crew exercise is to watch a short live-action exchange twice, first for the face and body, then for where the cut and music change its meaning. Log the timing, camera position, and behavior you want to learn from. [Phoenix Tech](https://original.ifeng.com/c/8yKwxTVO2B3) · [The Paper](https://www.thepaper.cn/newsDetail_forward_34602429) · [FoST interview hosted by 21st Century Business Herald](https://www.21jingji.com/article/20261116/herald/72d81952e56a603bae6bf9dc684b77a9.html) · [Elephant News interview](https://c.m.163.com/news/a/LCR4NN8Q0550B6IS.html)

**Source coverage.** The methods above come from the six written lessons and published interviews. The Bilibili entries were confirmed from creator metadata. The linked third-party video was identified by title and publisher, and its full transcript and the companion video playback were unavailable for review. [Third-party video](https://youtu.be/HWnYgPags8A)
