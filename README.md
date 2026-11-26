# Famous Last Words: The Funniest Epitaph

Competition: `u-riidzhsn-famous-last-words-the-funniest-epitaph-ff177406` (make.fun)

Final line:

> His last words were 'Relax, I've watched a video on this' — the video, it turns out, was about exactly this accident.

Character count: 117 of the 150-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 150-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
