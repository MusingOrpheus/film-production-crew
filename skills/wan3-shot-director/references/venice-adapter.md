# Venice adapter notes — Wan 3.0

Source: [Venice prompt tips](https://venice.ai/blog/wan-3-0-prompt-tips), published 2026-08-23; read 2026-10-19. Provider guidance with examples, not a controlled benchmark. No local render test performed.

The article recommends clear reference duties, an intentional camera instruction, quoted speech, and settings chosen before generation. These inform the skill's final prompt pass; they do not establish a universal limit on creative complexity.

## Venice-specific claims to recheck in its current UI/API

- Up to 20 mixed references in reference-to-video; image, video and audio labels follow attachment order within each type.
- Durations of 3, 5, 10, 15 or 30 seconds, plus intelligent duration.
- Main prompt below 5,000 characters; separate negative prompt and prompt expansion controls.
- Reference video below 15 seconds; combined input/output duration within 30 seconds.
- Document/page inputs depend on reference-to-video mode.

These claims describe Venice. Do not populate Topview settings or assume matching modes, limits, resolution choices, token syntax or negative-prompt support from this list. Verify the exact destination and keep its capability evidence with the project.
