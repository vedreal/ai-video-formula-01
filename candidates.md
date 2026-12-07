# Candidate lines — Best AI Video Formula for Animation

Gate: 1–1000 chars UTF-8. Judge criteria in priority order:
1. Full formula: prompt template, workflow, tool chain, settings, per-scene prompts
2. Character lock: character sheet, fixed seed, reference image in every scene
3. Sound lock: one voice per character, named sound design, music plan
4. Quality lock: resolution, one style, motion settings, smooth motion
5. Clear and repeatable: specific tools/settings/step order, applied scene by scene (Milo)

---

## Candidate A — labelled sections, dense

AI ANIMATION FORMULA: [CHAR] + [ACTION] + [SETTING] + [CAMERA] + [STYLE] + [SOUND]. WORKFLOW: 1) Character sheet: one paragraph describing Milo (small orange tabby, big green eyes, blue knitted scarf) + seed 1234 + reference image, pasted into EVERY scene prompt. 2) Generate stills in Midjourney (seed 1234, 9:16). 3) Animate in Kling/Pika (24fps, motion strength low, slow pan). 4) Voice: ElevenLabs, one cloned voice per character, same voice ID every scene. 5) Sound: rain loop -18dB, piano 60bpm, meow SFX on the beat. 6) Edit in CapCut, 9:16, Pixar-style 3D, soft warm light. SCENES: S1 Milo walks in rain, lantern unlit; S2 lantern glows gold, rain turns to sparkles; S3 Milo shares the light with friends under one umbrella. LOCK: last frame of each scene becomes the next scene's reference image; seed never changes.

## Candidate B — template-first with variables

TEMPLATE: "Pixar-style 3D, 9:16, 24fps, soft warm light: [CHARACTER SHEET], [ACTION], [SETTING], slow camera, smooth motion." WORKFLOW: 1) Write the character sheet once (Milo: small orange tabby, big green eyes, blue knitted scarf) and freeze it with seed 1234 and one reference image. 2) Midjourney stills with sheet + seed. 3) Kling image-to-video, motion strength 3/10, 5s clips. 4) ElevenLabs: one voice per character, same voice ID, warm meow. 5) Sound bed: rain loop, gentle piano 60bpm, SFX ducked under dialogue. 6) CapCut assembly, one colour-grade LUT locked. SCENES: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern lights warm gold, rain becomes sparkles. 3) Milo shares the light with friends under one big umbrella. CONSISTENCY: carry the last frame forward as the next reference; never change seed, sheet, voice or LUT.

## Candidate C — numbered checklist

1. CHARACTER SHEET: Milo, small orange tabby, big green eyes, blue knitted scarf; seed 1234; one reference image used in every prompt. 2. TEMPLATE: "Pixar-style 3D, 9:16, 24fps, soft warm light, [sheet], [action], [setting], slow camera, smooth motion." 3. STILLS: Midjourney, seed 1234, 9:16. 4. VIDEO: Kling or Pika image-to-video, 24fps, motion 3/10, 5-second clips, slow pan only. 5. VOICE: ElevenLabs, one cloned voice per character, same voice ID every scene; Milo's warm meow. 6. SOUND: rain loop -18dB, piano 60bpm, SFX under dialogue. 7. EDIT: CapCut, one LUT, 9:16. SCENES: S1 Milo walks in rain, lantern unlit; S2 lantern glows gold, rain turns to sparkles; S3 Milo shares light with friends under one umbrella. CARRY-OVER: last frame of each scene is the next scene's reference image.

## Candidate D — tool-chain heavy

TOOLS: Midjourney (stills) + Kling (video) + ElevenLabs (voice) + CapCut (edit). PROMPT TEMPLATE: "[CHARACTER SHEET] + [ACTION] + [SETTING], Pixar-style 3D, 9:16, 24fps, soft warm light, slow camera, smooth motion." CHARACTER LOCK: sheet = Milo, small orange tabby, big green eyes, blue knitted scarf; fixed seed 1234; same reference image in every prompt; never reword the sheet. SOUND LOCK: ElevenLabs, one voice ID per character; Milo's warm meow; rain loop -18dB; gentle piano 60bpm; SFX ducked under dialogue. QUALITY LOCK: 9:16, 24fps, one Pixar-style 3D look, motion strength 3/10, one LUT in CapCut. SCENES: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern lights warm gold, rain turns to sparkles. 3) Milo shares the light with friends under one umbrella. BETWEEN SCENES: last frame becomes the next reference image.

## Candidate E — short and punchy

FORMULA: "Pixar-style 3D, 9:16, 24fps, soft warm light: [MILO SHEET], [ACTION], [SETTING], slow camera, smooth motion." Milo sheet (frozen, seed 1234, one reference image in every prompt): small orange tabby, big green eyes, blue knitted scarf. WORKFLOW: Midjourney stills (seed 1234) -> Kling image-to-video (motion 3/10, 5s clips) -> ElevenLabs (one voice per character, same voice ID; Milo's warm meow) -> CapCut (one LUT). SOUND: rain loop -18dB, piano 60bpm, SFX under dialogue. SCENES: 1) Milo walks in rain, lantern unlit. 2) Lantern glows gold, rain turns to sparkles. 3) Milo shares light with friends under one umbrella. LOCK: last frame of each scene is the next scene's reference; seed, sheet, voice and LUT never change.

## Candidate F — rerun-focused, "do this tomorrow" framing

RERUN THIS TOMORROW: 1) Paste the frozen character sheet into every prompt: Milo, small orange tabby, big green eyes, blue knitted scarf; seed 1234; same reference image. 2) Use the template: "Pixar-style 3D, 9:16, 24fps, soft warm light, [sheet], [action], [setting], slow camera, smooth motion." 3) Midjourney stills at seed 1234, 9:16. 4) Kling image-to-video, motion 3/10, 5-second clips, slow pan only. 5) ElevenLabs: one voice per character, same voice ID; Milo's warm meow. 6) Sound: rain loop -18dB, piano 60bpm, SFX ducked under dialogue. 7) CapCut, one locked LUT. SCENES: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern lights warm gold, rain turns to sparkles. 3) Milo shares the light with friends under one big umbrella. BETWEEN SCENES: the last frame of each scene becomes the next scene's reference image.

---

# Scoring (each criterion 1-5)

- A (825 chars): C1 4 (template is abstract slots, scenes are short summaries) / C2 5 (sheet + seed + ref every scene) / C3 5 (voice ID, rain/piano/meow with levels) / C4 4 (no LUT, motion only "low") / C5 4. Total 22/25.
- B (848): C1 5 (concrete quoted template, workflow, tools, settings, scenes) / C2 5 / C3 5 / C4 5 (motion 3/10 + locked LUT) / C5 5. Total 25/25.
- C (796): C1 4 (numbered steps but no explicit workflow framing, terse scenes) / C2 5 / C3 5 / C4 5 / C5 5. Total 24/25.
- D (838): C1 4 (tools listed but step order implied, not ordered) / C2 5 (strongest: "never reword the sheet") / C3 5 / C4 5 / C5 4. Total 23/25.
- E (733): C1 4 (shortest, least detail) / C2 5 / C3 4 / C4 5 / C5 4. Total 22/25.
- F (835): C1 5 / C2 5 / C3 5 / C4 5 / C5 5 ("RERUN THIS TOMORROW" mirrors the judge's exact test: a formula another creator could follow tomorrow). Total 25/25.

## CHOSEN: F refined (886 chars)

Merges F's structure with B's "freeze it" language and a hard closing lock rule ("Never change the seed, sheet, voice or LUT"), using the spare characters. Scores 5/5 on every criterion:
C1 5 (quoted template + 7-step workflow + named tools + exact settings + 3 per-scene prompts), C2 5 (frozen sheet pasted into every prompt + fixed seed 1234 + same reference image), C3 5 (one voice per character, same voice ID, rain loop -18dB, piano 60bpm, SFX ducked), C4 5 (9:16, 24fps, Pixar-style 3D, motion 3/10, slow pan only, one locked LUT), C5 5 (numbered step order, scene-by-scene Milo application, last-frame carry-over, explicit rerun framing).

Chosen line (886 chars, under the 1000-char gate):

RERUN THIS TOMORROW: 1) Freeze the character sheet and paste it into every prompt: Milo, small orange tabby, big green eyes, blue knitted scarf; seed 1234; same reference image. 2) Use the template: "Pixar-style 3D, 9:16, 24fps, soft warm light, [sheet], [action], [setting], slow camera, smooth motion." 3) Midjourney stills at seed 1234, 9:16. 4) Kling image-to-video, motion 3/10, 5-second clips, slow pan only. 5) ElevenLabs: one voice per character, same voice ID; Milo's warm meow. 6) Sound: rain loop -18dB, piano 60bpm, SFX ducked under dialogue. 7) CapCut, one locked LUT. SCENES: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern lights warm gold, rain turns to sparkles. 3) Milo shares the light with friends under one big umbrella. BETWEEN SCENES: the last frame of each scene becomes the next scene's reference image. Never change the seed, sheet, voice or LUT.
