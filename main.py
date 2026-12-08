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
LOCKS verbatim M:8mo orange tabby,cream muzzle/paws,3 brow stripes,L-ear notch,amber eyes,teal collar+brass bell,cream tail-tip,head:body1:1.4,storybook3D L:hex brass lantern,red tassel,2700K flame V:wet#5B6B7A amber#FFB347 overcast,DOF
PROMPT M+L+action+cam+V+"same cat,same markings" NEG morph,limbs+,mark change,flicker,warped face,size drift
CHAIN 1MJ6.1 sheet+expr --s250 --seed4177 hero 2keys F/L --cref hero --cw100 --sref look --sw80 seed4177+n 3Kling2.1 i2v F/L 5s creat.35 relev.8 4Topaz Proteus1080p 5Resolve1LUT+glow
SCENES dying→bright,L→R S1 wide:rain st,finds lantern S2 track:carries,puddle refs S3 gust:shields it S4 steps:bell,flame steadies S5 porch CU:glow wet fur,rain eases S6 pullback:curls by glow
SOUND rain-18LUFS all;hum110+220Hz-30dB up S3-6;piano E-G-B 72bpm S2+;1 meow pitch-only;bell sync S4;no voice;12f xfade;master-14LUFS
QC overlay hero:marks/notch/collar/bell exact,reject morph/flicker/size drift;glow10→70%;≤3 takes,1 var(seed>cam>action)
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
