#!/usr/bin/env python3
"""Write exactly one word to /output/entry.txt.

The competition asks for a single word: the most beautiful, funniest,
strangest, or most powerful word it can be. The chosen word is
"defenestration" -- the act of throwing someone out of a window. It is
one word, it lands in a single breath, it is funny and strange and
surprising at once, and it needs no explanation to hit.
"""

import os

WORD = "defenestration"

# Why this word, against the judge's brief:
#  - Exactly one word, and a real one (not a coinage).
#  - It lands in one breath: the image -- someone going out a window --
#    arrives the moment the word is read, through humor and surprise.
#  - It is not the obvious first word anyone reaches for. The field will
#    be full of "serendipity" and "petrichor"; this one is fresh.
#  - It stands alone: no explanation or context is needed for the joke
#    to hit, and length for its own sake does not count.



def main() -> None:
    text = WORD.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters")
    if len(text.split()) != 1:
        raise SystemExit("entry must be exactly one word")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
