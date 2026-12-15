#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line a fridge would text its owner.

Gate (from the competition rules): write UTF-8 text of 1 to 160
characters, not only white space, to /output/entry.txt. The judge
compares entries pairwise on: is it a fridge's 3am text, funny,
relatable, fresh, and tight without explaining itself.

The line is written in lowercase text-message voice. It stacks three
recognisable late-night beats — the repeat visit, the disappointed
sigh into the fridge light, and eating shredded cheese over the sink
— then lands on the fridge's slightly needy grievance on behalf of
the food that keeps getting passed over: the pickles.

Revision note: on a second read I kept the entry exactly as it was,
because its joke depends on that final displaced complaint arriving
without setup. The only change here is clearer documentation of why
the sigh and the sink-cheese detail earn their place: they prove the
owner came for comfort, not hunger, which is what makes the pickles'
hurt feelings land.
"""

import os

ENTRY = (
    "third visit to me tonight: you opened me, sighed, ate shredded "
    "cheese over the sink, and left. the pickles are taking it personally."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guards: fail loudly rather than write an invalid entry.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters; gate allows 1-{MAX_CHARS}"
    )
    assert "\n" not in ENTRY, "entry must be one line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
