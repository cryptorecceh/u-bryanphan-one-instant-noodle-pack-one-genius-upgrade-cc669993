#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — entry writer (V4).

One sentence, one upgrade, one arc. The sachet oil is bloomed first
in a screaming-hot pan and becomes the frying medium: an egg cracked
straight into it crisps at the edges, then the whole panful is tipped
over the noodles still sitting in their broth, so the yolk breaks and
bleeds gold through the soup. Nothing is drained; the broth is the
payoff, not the thing to escape from.

Run it with ``python3 main.py``. It writes the sentence to
``entry.txt`` inside /output (or OUTPUT_DIR when set), with no
trailing newline, then reads the file back and compares both the text
and its SHA-256 digest against the validated entry. Python 3 standard
library only, deterministic: identical bytes on every run, no network,
no clock, no randomness.
"""

import hashlib
import os
import sys
# Standard library only: digest, environment, interpreter exit code.

ENTRY = (
    "Bloom the oil sachet in a screaming-hot pan, crack an egg into it "
    "till the edges crisp, then tip it over the noodles so the yolk "
    "breaks and bleeds gold through the broth."
)
LIMIT = 180
DEFAULT_DIR = "/output"
FILENAME = "entry.txt"


def _is_text(value):
    return isinstance(value, str)


def _not_blank(value):
    return bool(value.strip())


def _no_edge_space(value):
    return value == value.strip()


def _single_line(value):
    return "\n" not in value and "\r" not in value


def _within_limit(value):
    return 1 <= len(value) <= LIMIT


def _one_sentence(value):
    return value.count(".") == 1 and value.endswith(".")


def _utf8(value):
    try:
        value.encode("utf-8")
        return True
    except UnicodeEncodeError:
        return False


RULES = [
    ("entry is not text", lambda v: _is_text(v)),
    ("entry is blank", lambda v: _not_blank(v)),
    ("entry has leading or trailing space", lambda v: _no_edge_space(v)),
    ("entry spans more than one line", lambda v: _single_line(v)),
    ("entry is outside 1-180 characters", lambda v: _within_limit(v)),
    ("entry is not exactly one sentence", lambda v: _one_sentence(v)),
    ("entry is not valid UTF-8", lambda v: _utf8(v)),
]


def failures(entry):
    """Every broken rule, as messages; [] means the entry passes."""
    return [msg for msg, holds in RULES if not holds(entry)]


def target_dir():
    """Output folder from OUTPUT_DIR, refusing a plain file as the path."""
    folder = os.environ.get("OUTPUT_DIR") or DEFAULT_DIR
    if os.path.isfile(folder):
        raise ValueError("OUTPUT_DIR %r is a file, not a folder" % folder)
    return folder


def save(entry, folder):
    """Write entry with no trailing newline, then prove the bytes match."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != entry.encode("utf-8"):
        raise ValueError("entry.txt on disk differs from the entry")
    return path, hashlib.sha256(raw).hexdigest()

# Entry point: validate the entry, write it, report where it landed.
def main():
    bad = failures(ENTRY)
    if bad:
        for item in bad:
            print("invalid entry: " + item, file=sys.stderr)
        return 1
    path, digest = save(ENTRY, target_dir())
    print("wrote %s (%d characters, sha256 %s)"
          % (path, len(ENTRY), digest))
    return 0

# Direct execution only: importing this module writes nothing.
if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as problem:
        print("entry writer failed: %s" % problem, file=sys.stderr)
        raise SystemExit(1)
