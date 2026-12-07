"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the winning formula (variant C, "Director's Lockfile") to
/output/entry.txt. Python 3.13, standard library only.
"""

from pathlib import Path

ENTRY = """THE MILO LOCKFILE — AI ANIMATION FORMULA
LOCK 1 CHARACTER: "Milo, small orange tabby cat, big green eyes, blue knitted scarf, Pixar-style 3D fur." Seed 424242. milo_sheet.png as first frame of every scene (0.85). Same words, seed, image — or it is not Milo.
LOCK 2 SOUND: one voice per character. Milo = ElevenLabs "Milo-warm" (0.55/0.80) for every meow and line. Rain -18dB bed, piano 72bpm C major loop. Friends: one fixed voice each.
LOCK 3 QUALITY: 9:16, 24fps, Pixar-style 3D, warm light, motion 4/10, 5s clips, no text.
TEMPLATE: [MILO] + [action] + [light] + [camera] + 9:16, 24fps, Pixar 3D, warm light.
WORKFLOW: sheet > still > img2vid (Kling 1.6) > voice > mix (CapCut) > checklist.
SCENES: 1) Milo walks alone, gentle rain, lantern unlit, cold grey-blue. 2) Lantern lights warm gold, rain turns to sparkles, slow push-in. 3) Milo shares light with friends under one big umbrella, warm on all faces.
GATE: export only when scarf, eyes, seed, voice, fps, aspect match in all 3 scenes."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"entry length {len(text.strip())}"
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
