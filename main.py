"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the chosen formula (886 chars, under the 1000-char gate) to
/output/entry.txt. The formula is stored as one constant so the output is
byte-stable across runs.
"""

import os

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
ENTRY = (
    "RERUN THIS TOMORROW: 1) Freeze the character sheet and paste it into "
    "every prompt: Milo, small orange tabby, big green eyes, blue knitted "
    "scarf; seed 1234; same reference image. 2) Use the template: "
    '"Pixar-style 3D, 9:16, 24fps, soft warm light, [sheet], [action], '
    '[setting], slow camera, smooth motion." 3) Midjourney stills at seed '
    "1234, 9:16. 4) Kling image-to-video, motion 3/10, 5-second clips, "
    "slow pan only. 5) ElevenLabs: one voice per character, same voice ID; "
    "Milo's warm meow. 6) Sound: rain loop -18dB, piano 60bpm, SFX ducked "
    "under dialogue. 7) CapCut, one locked LUT. SCENES: 1) Milo walks alone "
    "in gentle rain, lantern unlit. 2) Lantern lights warm gold, rain turns "
    "to sparkles. 3) Milo shares the light with friends under one big "
    "umbrella. BETWEEN SCENES: the last frame of each scene becomes the "
    "next scene's reference image. Never change the seed, sheet, voice or LUT."
)


def main() -> str:
    """Write the formula to OUTPUT_PATH and return it (verifying the write)."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"
    return written


if __name__ == "__main__":
    print(f"wrote {len(main())} chars to {OUTPUT_PATH}")
