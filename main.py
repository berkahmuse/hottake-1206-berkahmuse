#!/usr/bin/env python3
"""Hot Take entry: juniors promoted to reviewers of unwritten code.

Nobody learns a codebase by approving diffs they could not have
written. The agent removes the struggle that used to teach juniors,
then hands them the senior job of judging its output cold.
"""

import os

LINE = (
    "AI coding agents are turning junior developers into senior "
    "reviewers of code nobody on the team wrote or understands."
)


def validate(line):
    lowered = line.lower()
    for hedge in ("maybe", "perhaps", "sometimes", "often", "usually",
                  "might", "could", "probably", "in my opinion"):
        assert hedge not in lowered, "hedging word: %s" % hedge
    for required in ("AI coding agents", "junior developers",
                     "senior reviewers", "understands"):
        assert required in line, "missing %s" % required
    assert line == line.strip(), "padding around entry"
    assert "\n" not in line and "\r" not in line, "entry spans lines"
    assert 1 <= len(line) <= 199, "entry outside 1-199 characters"
    assert line.strip(), "entry is whitespace only"
    line.encode("utf-8")
    return line


def run():
    text = validate(LINE)
    out = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    run()
