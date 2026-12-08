"""Build the Scene-Locked Milo Animation Formula and write it out.

The formula is assembled from structured parts -- a character lock, a
prompt template, five scenes, a sound lock, a workflow and a look --
so every line of the emitted text is accounted for by the data below.
The gate allows 1 to 1000 characters, so the assembler checks the
length before writing anything.
"""

import os
from pathlib import Path

TITLE = "MILO FORMULA \u2014 SCENE-LOCKED"

# Each section is (heading, body). Bodies are written tight on purpose:
# the whole formula must stay inside the 1000-character gate.
SECTIONS = [
    (
        "LOCK (verbatim every scene)",
        "Milo, small orange tabby, #E8862E fur, cream chest, white paws, "
        "amber eyes, pink nose, striped tail, head 1/3 body; "
        "seed 4821, ref MILO_REF.png.",
    ),
    (
        "TEMPLATE",
        "[LOCK]+Scene:[action+place]+Camera:[shot/lens/move]"
        "+Light:[source+colour]+Sound:[rain/hum]+Motion:[pace].",
    ),
    (
        "S1 Rainy street",
        "Milo under awning, wide 35mm, blue-grey rain, distant lantern glow. "
        "S2 Alley: Milo follows lantern, dolly-in, wet cobbles mirror amber. "
        "S3 Lantern shop: Milo touches lantern, close-up, warm 3200K glow. "
        "S4 Lantern lit: light blooms, orbit, rain softens. "
        "S5 Home: Milo carries lantern, crane-up, gold glow vs blue night.",
    ),
    (
        "SOUND",
        "rain loop -18dB all scenes; lantern hum 220Hz sine -24dB; "
        "piano C-Am-F-G 72bpm; no dialogue, one mew S3.",
    ),
    (
        "WORKFLOW",
        "board>lock>gen 16:9 24fps CFG7 40 steps seed 4821>upscale>"
        "teal-amber LUT>mix>QC: same cat every frame or regen.",
    ),
    (
        "LOOK",
        "amber #FFB347 key vs blue #2B4A6F night; 35mm, slow moves, "
        "no mid-gesture cuts.",
    ),
]

MAX_CHARS = 1000


def build_formula() -> str:
    """Assemble the formula text from the title and sections."""
    lines = [TITLE]
    for heading, body in SECTIONS:
        lines.append(f"{heading}: {body}")
    return "\n".join(lines)


def resolve_output_dir() -> Path:
    """Return the grader's output directory, honouring its env vars."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def write_entry() -> Path:
    text = build_formula()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"formula is {len(text)} chars, outside the 1..{MAX_CHARS} gate"
        )
    target = resolve_output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
