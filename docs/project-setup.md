# Use the crew with a new project

## Prepare the project packet

Keep a `production/` area in the project workspace and fill the [project packet fields](../skills/film-production-crew/references/project-packet.md). Name the approved source and revision, delivery surface, language, art direction, fixed canon, approved ending, and exactly what may be changed. Record the hub commit used.

Maintain the asset registry and Voice Bible with that project. Give each recurring character, location and prop a stable key; record image versions and actual platform media bindings. A script tag is not proof of an attached image.

Use the project’s production area as the crew’s second brain. Link the current script, scene decisions, approved reference versions, shot briefs and reviewed takes. Keep each accepted change with the revision it affects. Start with one scene card and expand as the production uses it. [The Foy Way scene record](../skills/film-production-crew/references/foy-way.md#keep-one-scene-record)

## Start a pass

Example request, with the brackets replaced:

> Use film-production-crew from [hub checkout] for [project workspace]. Read [approved source] and [project packet]. Prepare [episode or sequence] for [verified provider/model]. Preserve the approved story and exact dialogue unless this request permits adaptation. Edit [specified surface] directly, then read back and audit the actual saved prompts, references and settings. [State whether rendering is authorized and any spending limit.] Record unresolved issues and the next handoff in the project.

## Work through the handoffs

Approved source and beat map -> approved references -> shot specifications and voice identity -> model-specific prompts -> actual platform bindings -> saved readback -> QA -> authorized generation -> reviewed takes -> early rough cut -> finishing.

Ask editorial to [review the rough cut](../skills/film-production-crew/references/foy-way.md#early-rough-cut-review) once the scene plays with available takes and marked placeholders. Record any pickups, timing changes or repairs on the scene card before polishing.

For development work, run the optional [Gemini story pass](../skills/film-production-crew/references/story-editing.md) before approving the beat map. Apply the directing and diagnostic steps in [The Foy Way](../skills/film-production-crew/references/foy-way.md) to scenes where performance or geography needs extra control. Log the selected in/out range and any continuity repair in the edit handoff.

Use the roles that help the task. Delegation depends on user authorization and available tools; these files do not start background agents. If one agent performs every pass, identify the QA as self-review.

## Keep reuse clean

Put general methods and verified provider lessons in this hub. Keep story facts, character biographies, media, URLs/IDs, budgets and review evidence in the individual project. Do not copy a previous project's look or cast into a new brief by default.

Clone the repository and provide its complete `skills/` set to the agent environment. Preserve all sibling directories and reference files. To refresh an existing installation, follow that environment’s skill-installation process and use the same revision for all twelve folders. Verify that the installed `film-production-crew/references/` contains `foy-way-playbook.md` and that the coordinator links to it. Updating a source checkout does not refresh files copied into a separate installation.
