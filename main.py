"""What Your Phone Battery Really Thinks of You Wins.

Post-open revision. Judge order: a brutally honest single-sentence message
from a battery at 2% judging its owner's life choices first, then a real
laugh, then one specific everyday moment, then the battery staying in
character, then economy of words (25 words or fewer).

This revision drops the fridge/time-spent angle for a hypocrisy verdict:
the owner calls the battery unreliable while charging it nightly with a
cable held together by tape and pure delusion. The taped cable is the one
specific, instantly recognisable everyday moment, "nightly" makes it a
ritual the battery has endured, and the closing "pure delusion" lands the
judgment without explaining the joke. The battery stays in character
throughout — it is the one being charged, and the one dying at 2%.

Gate: UTF-8 text, 1-200 characters, not only whitespace; task limit
25 words, single sentence, written to /output/entry.txt.
"""

import os

ENTRY = "At 2%, my verdict: you call me unreliable, yet you charge me nightly with a cable held together by tape and pure delusion."
MAX_CHARS = 200
MAX_WORDS = 25


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    words = text.split()
    assert 1 <= len(words) <= MAX_WORDS, len(words)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/200 words={len(words)}/25")


if __name__ == "__main__":
    main()
