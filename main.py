# SPDX-License-Identifier: MIT
"""Write one original poem about the last message never sent to /output/entry.txt.

Deterministic, stdlib only, no network. The poem is embedded below as a
single constant; running this program writes exactly that text.
"""

import os

POEM = """At 2 a.m. I typed it out —
I miss you — then watched the cursor blink
like a lighthouse on a coast I'd already left.
My thumb hovered over send
the way you hover over a door
you've already decided not to knock on.

I deleted it word by word,
each backspace a small funeral.
The screen went dark and gave me back
my own face, lit blue, alone.

It lives there still, in the drafts —
a letter with no stamp, no address,
carried like a stone in a pocket,
worn smooth by every time I almost said it.

If you ever wonder what I meant
by all that silence: it was this.
Three words, unsent, still burning
a hole through the dark where your name used to be.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
