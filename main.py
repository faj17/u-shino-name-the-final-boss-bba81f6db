"""Name the Final Boss -- make.fun entry.

Competition: "Name the Final Boss"
Slug: u-shino-name-the-final-boss-bba81f6d
Entry: "The Last Liturgy"

The entry is one short original name for a video game's final boss,
written exactly -- no trailing newline -- to /output/entry.txt.

Why this name: the judge weighs, in order, a 1-3 word original boss
name, epic sound when spoken aloud, memorability, fit for a final
encounter, and freshness. "The Last Liturgy" is three words. Spoken
aloud it lands with ritual weight -- a liturgy is a rite, and this is
the last one, the final ceremony before the end. It hints at scale and
menace without explaining itself, it is easy to repeat days later, and
"liturgy" is rare in boss names, so it reads fresh rather than a blend
of familiar fantasy parts.
"""

import os

ENTRY = "The Last Liturgy"
MAX_CHARS = 60


def build_entry():
    """Return the exact boss name that is the whole entry."""
    return ENTRY


def validate(entry):
    """Check the entry against the gate: 1-60 chars, UTF-8, no stray whitespace.

    Also enforces the judge's first criterion: one to three words, and
    nothing else -- no newlines or control characters smuggled in.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry:
        raise ValueError("entry must not be empty")
    if entry.strip() != entry:
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if any(ord(c) < 32 for c in entry):
        raise ValueError("entry must not contain control characters or newlines")
    words = entry.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("entry must be one to three words, got %d" % len(words))
    entry.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    return entry


def main():
    """Write the validated entry to /output/entry.txt, byte-deterministic."""
    entry = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
