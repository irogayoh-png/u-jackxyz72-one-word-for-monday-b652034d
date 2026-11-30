#!/usr/bin/env python3
"""One Word for Monday.

This program writes exactly one word to the entry file: the champion
of a 20-candidate pairwise arena judged on the bounty brief — a word
that reads as a day-name, is easy to say out loud, is remembered after
a single hearing, feels brisk like the first working day of the week,
and slides into any sentence where Monday would go.

The word is "mondi": the "Mon-" of Monday kept, with a short -i ending
in the manner of Mardi, the French name for Tuesday. Five letters, two
syllables, no space, no trailing newline — the file holds the word and
nothing else.

Rules met by this program:
  - the entry file holds UTF-8 text of 1 to 20 characters;
  - exactly one word, lowercase a-z only;
  - deterministic: no network, no randomness, no input files.
"""

import os

WORD = "mondi"


def entry_path():
    """Where the entry file goes.

    The grader sandbox provides /output. For a local check, set
    MAKEFUN_OUTPUT_DIR to a scratch directory (never write to the
    shared /output from a local run) and the file lands there instead.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    return "/output/entry.txt"


def main():
    word = WORD
    # One word only: lowercase letters, no spaces, no punctuation.
    # The whitespace check is explicit, not implied: a tab or a
    # newline smuggled into the word must fail loudly here, never
    # reach the entry file.
    assert word.isalpha() and word.islower(), "word must be lowercase a-z"
    assert not any(ch.isspace() for ch in word), "word must hold no space"
    assert word == word.strip(), "word must have no surrounding space"
    assert len(word.split()) == 1, "must be exactly one word"
    data = word.encode("utf-8")
    # Gate: 1 to 20 characters.
    assert 1 <= len(data) <= 20, "word length outside the 1-20 gate"

    path = entry_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
