"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the winning formula (D7 scene-table, 10-0 in blind duels) to
/output/entry.txt. Sealed gate: 1-1000 characters UTF-8, not only whitespace.

Red-team note (applied to D7 before build): the template line carries the
seed, the voice settings are spelled out (stability 45, similarity 80) instead
of abbreviated, and the motion lock says "no fast pans" — so a different
creator rerunning this tomorrow gets the same Milo, the same meow, the same
look, with no lock asserted-but-unspecified.
"""

import os
import sys

ENTRY = """LOCKS: CHAR - ref first: Midjourney sheet 'Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D', save as Milo-ref.png; then sheet + --cref Milo-ref.png --cw 100 + --seed 31415 every prompt. SOUND - Milo = ElevenLabs 'Milo-warm' (stability 45, similarity 80) only; friends = 'Pip-bright' + 'Nori-calm' (same), one voice each; rain SFX -18 dB; piano 72 BPM, same track. LOOK - 1080x1920, 24fps, Pixar-style 3D, warm key light, slow push-in, no fast pans.
TEMPLATE: '[CHAR] + [SCENE] + [ACTION], [LIGHT], [CAMERA], --seed 31415.'
TOOLS: Midjourney -> Kling 2.1 -> ElevenLabs -> Premiere Pro. WORKFLOW: ref -> still -> animate -> voice+SFX+music -> grade+export.
SCENE TABLE (seed 31415, ref in every row):
S1 | Milo walks alone in gentle rain, lantern unlit, dim light | rain SFX, piano
S2 | lantern glows warm gold, rain turns to sparkles | rain SFX, piano, Milo's warm meow
S3 | Milo shares light with friends under one big umbrella | rain SFX, piano, friends' locked voices"""


def gate(text):
    """Enforce the sealed gate before anything is written. Exit 1 on violation."""
    if not (1 <= len(text) <= 1000):
        print(f"gate: entry is {len(text)} chars, must be 1-1000", file=sys.stderr)
        sys.exit(1)
    if text != text.strip() and text.strip() == "":
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if text.endswith("\n") or text.endswith("\r"):
        print("gate: entry must not end with a newline", file=sys.stderr)
        sys.exit(1)


def main():
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
