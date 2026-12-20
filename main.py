"""Alarm text after the fifth snooze.

Second pass (thinking_revised): instead of one frozen string, the line
is assembled from the two lists the joke actually contrasts — last
night's promised morning and what five snoozes downgraded it to — so
each promised item is paired with its collapse (gym -> deodorant,
shower -> a mint over the sink, early start -> an apology to the
9 a.m. meeting) and the pairing is asserted, not assumed. The frame
"Snooze five:" is the clock texting its owner; the meeting apology
stays last, as the concrete consequence. One line, 1-139 characters,
written to /output/entry.txt.
"""

import os

SNOOZE_COUNT_WORD = "five"
PROMISED = ("gym", "shower", "early start")
DOWNGRADED = ("deodorant", "a mint over the sink", "an apology to your 9 a.m. meeting")
CHARACTER_CAP = 139
# Coordinator revision pass: guard the joke's structure explicitly --
# every promised item must have exactly one downgrade, in order, so a
# future edit cannot silently break the pairing the humour depends on.
assert len(PROMISED) == len(DOWNGRADED)


def oxford(items):
    return ", ".join(items[:-1]) + f", and {items[-1]}"


def entry():
    assert len(PROMISED) == len(DOWNGRADED) == 3
    return (
        f"Snooze {SNOOZE_COUNT_WORD}: last night's {oxford(PROMISED)} "
        f"are now {oxford(DOWNGRADED)}."
    )


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
