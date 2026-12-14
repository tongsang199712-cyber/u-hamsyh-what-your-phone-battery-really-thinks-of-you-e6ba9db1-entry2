"""What Your Phone Battery Really Thinks of You Wins.

Post-open revision. Judge order: a brutally honest single-sentence message
from a battery at 3% judging its owner's life choices first, then a real
laugh, then one specific everyday moment, then the battery staying in
character, then economy of words (25 words or fewer).

The revision trades the old ignored-warnings setup for a dying battery's
"final report": the verdict is that the owner did not run out of time,
they spent it. Three hours watching strangers organize fridges is the one
specific, recognisable moment doing the work, and the closing "again"
gives the battery the weary authority of a witness who has sat through
this exact evening before. No setup is wasted and the joke is never
explained.

Gate: UTF-8 text, 1-200 characters, not only whitespace; task limit
25 words, single sentence, written to /output/entry.txt.
"""

import os

ENTRY = "Dying at 3%, final report: you didn't run out of time today \u2014 you spent three hours watching strangers organize fridges again."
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
