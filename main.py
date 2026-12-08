"""Scene-Locked: The Milo Animation Formula.

Writes the entry formula to /output/entry.txt for the make.fun judge.
The text is capped at 1000 characters by the competition gate, so the
formula is written in compact production shorthand: verbatim character,
lantern and look locks, a reusable prompt template, a concrete tool
chain with settings, a six-scene application, a sound lock, and a QC
gate that rejects drift before editing.
"""

import os

ENTRY = """MILO 6x5s 16:9 24fps
LOCKS verbatim M:8mo orange tabby,cream muzzle/paws,3 brow stripes,L-ear notch,amber eyes,teal collar+brass bell,cream tail-tip,head:body1:1.4,3D L:hex brass lantern,red tassel,2700K flame V:wet#5B6B7A amber#FFB347 DOF
PROMPT M::1.5+L+action+cam+V+"identical cat" NEG morph,limbs+,mark change,flicker,warped face,size drift
CHAIN 1MJ6.1 sheet --s250 --seed4177 F/L --cref hero --cw100 --sref look --sw80 seed4177+n 3Kling2.1 i2v5s creativity.35 rel.8 4inpaint/RIFE drift 5Topaz Proteus1080p 6Resolve1LUT+glow
SCENES dying→bright, L→R. S1 Wide: Milo finds lantern, rain, dying. S2 Track: carries it, puddles. S3 MS: shields it, gust. S4 MCU steps: bell rings, it steadies. S5 CU: glow wet fur, rain eases. S6 Pullback: curls by glow.
SOUND rain loop-18LUFS;hum110+220Hz-30dB up S3-6;piano E-G-B72bpm S2+;meow pitch-only;bell@S4;no voice;12f xfade;master-14LUFS
QC overlay:stripes,notch,collar,bell exact;reject morph,flicker,size drift;glow10→70%;≤3 takes,1 var(seed>cam>action)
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
