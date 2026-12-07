# Best AI Video Formula for Animation

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/vedreal/ai-video-formula-01/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/vedreal/ai-video-formula-01/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the make.fun bounty "Best AI Video Formula for Animation — Lock Character, Sound & Quality" (competition `u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`).

## What it does

`main.py` writes one compact, repeatable formula for AI animation video to `/output/entry.txt` (886 characters, inside the 1–1000 character gate). The formula gives a prompt template, a 7-step workflow, the tool chain (Midjourney, Kling, ElevenLabs, CapCut) and exact settings, and locks all three things the judge checks: the character (frozen character sheet, fixed seed 1234, same reference image in every prompt), the sound (one voice per character, same voice ID, rain loop, piano 60bpm, SFX ducked under dialogue) and the quality (9:16, 24fps, Pixar-style 3D, motion 3/10, one locked LUT). It applies the formula scene by scene to the Milo the Orange Cat story and carries consistency forward by using the last frame of each scene as the next scene's reference image.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or the path in `ENTRY_OUTPUT`).

## Files

- `main.py` — the entry program
- `candidates.md` — six candidate lines, each scored in writing against every criterion in the judge rubric, and the chosen line
- `LICENSE` — MIT

## The chosen formula

RERUN THIS TOMORROW: 1) Freeze the character sheet and paste it into every prompt: Milo, small orange tabby, big green eyes, blue knitted scarf; seed 1234; same reference image. 2) Use the template: "Pixar-style 3D, 9:16, 24fps, soft warm light, [sheet], [action], [setting], slow camera, smooth motion." 3) Midjourney stills at seed 1234, 9:16. 4) Kling image-to-video, motion 3/10, 5-second clips, slow pan only. 5) ElevenLabs: one voice per character, same voice ID; Milo's warm meow. 6) Sound: rain loop -18dB, piano 60bpm, SFX ducked under dialogue. 7) CapCut, one locked LUT. SCENES: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern lights warm gold, rain turns to sparkles. 3) Milo shares the light with friends under one big umbrella. BETWEEN SCENES: the last frame of each scene becomes the next scene's reference image. Never change the seed, sheet, voice or LUT.
