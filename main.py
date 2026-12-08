#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula entry program.

Writes the final scene-locked animation formula to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output). Standard
library only.
Competition: u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""

import os
import sys

ENTRY_TEXT = (
    'LOCK, verbatim every prompt: "Milo, small orange tabby, cream '
    "chest/paws, amber stripes, torn left ear, green eyes, red "
    'collar+brass bell, 2D watercolor". Ref sheet (4 views) as '
    "character reference.\n"
    "SCENES: S1 wide rainy alley dusk: wet Milo, unlit lantern; low "
    "push-in. S2 medium: drags lantern to awning, paw-tap flicker; "
    "rack focus. S3 gust: Milo curls shielding lantern, flicker "
    "holds; sway. S4 lantern blooms amber, rims fur, puddles glow; "
    "dolly out. S5 wide dawn: trots home, lantern swinging; "
    "tracking, freeze on glow.\n"
    "SOUND: rain -18dB unbroken; 220Hz hum: S2 faint, S3-5 swelling; "
    "piano E-G-B S2/S4/S5; meow sample S2+S5; thunder S1+S3; no VO.\n"
    "TOOLS: ComfyUI SDXL+IP-Adapter 0.8+ControlNet depth 0.6, "
    "1344x768, CFG6.5, seed4242; neg morphing face,extra limbs. "
    "Video Gen-4 References/Kling i2v, stills=first/last frames, "
    "24fps, 5s, low motion, same seed. Grade teal/amber, 1 LUT.\n"
    "CHECK: LOCK complete, collar+bell seen, rain direction same, "
    "hum per scene, palette same; fail=regen seed+1."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def gate_errors(text):
    """Return a list of gate violations for text; empty list means valid."""
    errors = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("text is not encodable as UTF-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        errors.append(
            "character count %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        errors.append("text is blank or whitespace only")
    return errors


def write_entry(target, text):
    """Write text to target as UTF-8 bytes with mode 0644."""
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)


def output_dir():
    """Resolve the output directory.

    MAKEFUN_OUTPUT_DIR wins when set (the scoring harness points it at
    the writable output mount). Otherwise fall back to /output, the
    path the competition gate reads. The module directory is never
    used for output: the scoring sandbox mounts the program read-only.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def entry_path():
    """Absolute path of the entry file inside the output directory."""
    return os.path.join(output_dir(), "entry.txt")


def main():
    target = entry_path()
    problems = gate_errors(ENTRY_TEXT)
    write_entry(target, ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate check failed: " + problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
