"""Scene-Locked: The Milo Animation Formula.

Writes the entry formula to /output/entry.txt for the make.fun judge.
The text is capped at 1000 characters by the competition gate, so the
formula is written in compact production shorthand: verbatim character,
lantern and look locks, a reusable prompt template, a concrete tool
chain with settings, a six-scene application, a sound lock, and a QC
gate that rejects drift before editing.
"""

import os

ENTRY = """Despair→warmth, 6x5s 16:9.
LOCKS Milo: 8mo orange tabby, cream muzzle/paws, exactly 3 brow stripes, L-ear notch, amber eyes, teal collar+brass bell, cream tail-tip, head:body1:1.4; hex brass lantern, red tassel, 2700K; look wet slate #5B6B7A, lantern glow #FFB347.
PROMPT locks+action+camera+look+'identical cat'. NEG morph, limbs+, mark change, flicker, warped face, size drift.
CHAIN MJ6.1 s250 seed4177; F/L --cref hero --cw100 --sref look --sw80 seed4177+scene; Kling2.1 i2v creativity.35 relevance.8; inpaint/RIFE; Topaz Proteus1080p; Resolve1LUT+glow.
SCENES L→R S1 Wide: finds lantern, dying S2 Track: carries, puddles. S3 MS: gust, shields flame. S4 MCU steps: bell, breath relights wick. S5 CU porch: warmth, rain stops. S6 Pullback: curls by glow.
SOUND rain-18LUFS fade S5-6;hum110+220Hz-30dB S3+;piano E-G-B72bpm S2+;meow pitch-only;bell@S4;no voice;12f fade;master-14LUFS.
QC overlay: marks/notch/collar/bell exact; reject morph/flicker/size drift; ≤3 takes, 1 var(seed>camera>action).
"""


def validated_entry() -> str:
    """Return the entry text, refusing anything the gate would reject."""
    text = ENTRY.strip("\n")
    if not text.strip():
        raise ValueError("entry text is blank")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} chars, gate allows at most 1000")
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return text


def main() -> None:
    text = validated_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
