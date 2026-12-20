"""Alarm text after the fifth snooze, v2.

Second pass (thinking_revised): v1 was a three-item downgrade
list, which reads as a narrator's report rather than the clock
texting (judge criterion 5), and it fell from 65th to 608th.
The v2 line is assembled from the three beats the joke actually
escalates through, so each beat can be checked against the
criterion it carries: the snooze count and last night's promise
(C1/C3, "5 a.m. or bust"), the present-tense blanket scene with
the twist that bust itself is winning (C2/C4), and the 9 a.m.
meeting as the next victim, kept last as the concrete
consequence (C3). The frame is the clock's own live report.
One line, 1-139 characters, written to /output/entry.txt.
"""

import os
from pathlib import Path

# Beat 1: the fifth snooze, addressed as a text, plus the
# promise made last night that the clock is holding him to.
PROMISE = "Snooze five: last night's '5 a.m. or bust'"
# Beat 2: where that promise physically is now, and the twist:
# bust is not a failure state, it is the winning side.
SCENE = "is still under the blanket, bust is winning"
# Beat 3: the deadline that pays for it, last on purpose.
CONSEQUENCE = "and your 9 a.m. meeting is next"
CHARACTER_CAP = 139


def validate(text):
    """Gate-check the assembled line; raise (not assert, so the
    checks survive `python -O`) on any rule the bounty states."""
    if not 1 <= len(text) <= CHARACTER_CAP:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{CHARACTER_CAP}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding white space")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("must stay one line")
    if "  " in text:
        raise ValueError("no double spaces")
    if not text.startswith("Snooze five:"):
        raise ValueError("the clock texts after the fifth snooze")
    if "blanket" not in text or "9 a.m. meeting" not in text:
        raise ValueError("concrete morning detail must stay in")
    if "bust is winning" not in text:
        raise ValueError("the twist is bust winning, not merely bust")
    if not text.endswith("is next."):
        raise ValueError("the meeting consequence lands last")
    return text


def entry():
    for beat in (PROMISE, SCENE, CONSEQUENCE):
        if not beat or beat != beat.strip():
            raise ValueError(f"malformed beat: {beat!r}")
    return validate(f"{PROMISE} {SCENE}, {CONSEQUENCE}.")


def main():
    text = entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_bytes(text.encode("utf-8"))
    os.replace(tmp, target)
    print(len(text), text)


if __name__ == "__main__":
    main()
