"""What Your Phone Battery Really Thinks of You Wins.

Revision after blind round 6 (ranked 1550/4757). Judge order: a brutally
honest single-sentence message from a battery at 3% judging its owner's
life choices first, then a real laugh, then one specific everyday moment,
then the battery staying in character, then economy of words (25 or fewer).

This revision drops the taped-cable angle (and fixes the charge to the
judge's 3% premise) for an escalation verdict: the owner ignored the
battery at 20%, ignored it at 10%, and now acts shocked at 3% — exactly
how they handle every red flag in their life. Ignoring low-battery
warnings is the one specific, instantly recognisable everyday moment; the
20/10/3 countdown gives the battery a deadpan witness's timeline, and the
red-flag parallel turns a phone habit into a verdict on the owner's whole
approach to warning signs, landing the laugh in the final clause without
explaining it. The battery stays in character throughout — it issued
every warning and is now delivering the verdict at 3%.

Gate: UTF-8 text, 1-200 characters, not only whitespace; task limit
25 words, single sentence, written to /output/entry.txt.
"""

import os

ENTRY = "You ignored me at 20%, ignored me at 10%, and now act shocked at 3%—exactly how you handle every red flag in your life."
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
