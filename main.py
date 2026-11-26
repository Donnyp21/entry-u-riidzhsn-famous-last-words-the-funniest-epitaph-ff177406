"""Entry for make.fun competition u-riidzhsn-famous-last-words-the-funniest-epitaph-ff177406
(Famous Last Words: The Funniest Epitaph).

Writes exactly one tombstone epitaph of famous last words (at most 150
characters, per RULES.txt) to <output_dir>/entry.txt. Deterministic: no
network, no randomness.
"""

import os

# Construction: classic overconfidence last words -- "I've watched a video
# on this" -- carved as reported dying speech, then the twist: the video he
# trusted was a video OF exactly this accident. He studied his own ending.
# REVISION (v2): v1's ladder-and-camera gag was visual but generic; v2 turns
# on the double meaning of "a video on this", which reads one way before the
# dash and a fatal way after it.
LINE = "His last words were 'Relax, I've watched a video on this' \u2014 the video, it turns out, was about exactly this accident."

MAX_CHARS = 150


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
