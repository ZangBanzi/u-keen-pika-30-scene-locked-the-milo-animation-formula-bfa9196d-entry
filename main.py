"""Scene-locked Milo animation formula — a make.fun text entry.

The formula keeps one small canon block byte-identical in every prompt
(the cat's markings, the lantern's colour), then varies only the action
and light state per scene. Reference sheets, a fixed seed and a single
LUT pass are what stop the character drifting across thirty scenes.
"""

import os
import sys
from pathlib import Path

TEXT = "MILO & THE RAIN LANTERN — SCENE-LOCKED FORMULA: CANON (verbatim in every prompt): Milo, orange tabby, green eyes, torn left ear, blue collar, brass bell; Rain Lantern, amber paper, brass frame, glow #FFB84D; rainy dusk street, wet cobblestones, 2.5D storybook, 16:9. TEMPLATE: 'Still: [ACTION]. Milo (canon) by the Rain Lantern (canon), [LIGHT STATE], consistent design, never restyle.' WORKFLOW: 1) Sheets: Milo (4 angles) + lantern; attach as references to all shots. 2) Keyframe/scene from template. 3) Image-to-video, motion-only prompts (verbs only). 4) One LUT + grain over all shots. SETTINGS: ref-lock 0.85, seed 4217, CFG 7; 24fps, motion 4/10; warm LUT, grain 8%. SOUND: same rain loop + bell chime every scene; solo piano 72 BPM D major; rain -18dB, music -12dB. SCENES: S1 lost, lantern dark. S2 nudge, first flicker. S3 glow steadies, he follows its light. S4 doorstep, warm window, full glow. QC: regenerate (same seed) any shot where ear, collar, bell or lantern colour drift."


def output_dir() -> Path:
    # Resolution order: explicit --output flag, then the environment
    # variable the grader sets, then the container's /output default.
    args = sys.argv[1:]
    if "--output" in args:
        return Path(args[args.index("--output") + 1])
    for a in args:
        if a.startswith("--output="):
            return Path(a.split("=", 1)[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # The gate accepts at most 1000 characters; fail loudly here rather
    # than writing an entry the checker would reject.
    if len(TEXT) > 1000:
        raise SystemExit(f"formula is {len(TEXT)} characters, over the 1000 limit")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


main()
