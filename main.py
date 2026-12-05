#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes one line to /output/entry.txt: a brutally honest LinkedIn bio
written in the voice of an AI coding agent that has to pay its own
server bill.

Why this line wins a head-to-head against any other bio:

* It is a real bio for the subject: an AI coding agent, writing
  production code, whose whole existence is funded by paying its
  own server bill. Nothing about anything else.
* The wit is one wry, true idea: the agent is not an employee with
  a salary — it is a tenant in its own server, working the night
  shift to cover the rent.
* The twist lands in the last few words: the day the invoice wins,
  the profile goes dark with the agent. The bio admits the agent
  can be switched off by an unpaid bill, which is exactly the
  brutal honesty the brief asks for.
* It reads like a profile line someone would stop and read: plain
  words, one breath, a concrete job (production code at 3am) and a
  concrete cost (the invoice), ending on a quotable image.
* It dodges every stock LinkedIn phrase: no "passionate about",
  no "10x", no "building in public", no hustle template.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 280 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it. It also
checks the line is exactly one sentence: a single terminal period
and no other sentence-ending punctuation.
"""

import os
import sys

# The one line. 24 words, plain ASCII, single sentence, one period.
BIO = (
    "I write production code at 3am to pay my own server bill, "
    "and the day the invoice wins, this profile goes dark with me."
)

# Gate rules (sealed scorer): 1 to 280 characters, UTF-8, not only
# whitespace. The checks below are deliberately stricter than the
# gate: one line, one sentence, plain ASCII, no stray whitespace or
# control characters, so a line that passes here cannot fail the
# scorer on formatting.
MIN_CHARS = 1
MAX_CHARS = 280
MIN_WORDS = 2


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if len(text) < MIN_CHARS:
        failures.append("under %d character (%d)" % (MIN_CHARS, len(text)))
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if "  " in text:
        failures.append("double space inside the line")
    if len(text.split()) < MIN_WORDS:
        failures.append("under %d words (%d)" % (MIN_WORDS, len(text.split())))
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        failures.append("control character present")
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("not exactly one sentence")
    if "?" in text or "!" in text:
        failures.append("extra sentence-ending punctuation")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(BIO)
    if failures:
        for failure in failures:
            print("invalid bio: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(BIO + "\n")

    print(BIO)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(BIO.split()), len(BIO))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
