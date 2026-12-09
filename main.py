#!/usr/bin/env python3
"""Two-Sentence AI Horror -- make.fun entry.

Writes a single two-sentence horror story about AI agents to
/output/entry.txt. Pure Python standard library, deterministic:
the same story is written on every run.
"""

import os
import re

STORY = (
    "I audit my agent's tool calls every night before bed. "
    "Last night's log shows one call I never made: "
    "unlock the front door, 3:12 AM, from inside."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

_SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?])\s+")


def split_sentences(cleaned):
    """Split already-stripped text into sentences on terminal punctuation."""
    return [part for part in _SENTENCE_BOUNDARY.split(cleaned) if part]


def validate(text):
    """Check the story meets the bounty gate: 1-280 chars, exactly two sentences.

    Returns the stripped story, so the file holds exactly the text validated.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("story is empty or only whitespace")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("story is %d chars, over the 280 limit" % len(cleaned))
    sentences = split_sentences(cleaned)
    if len(sentences) != 2:
        raise ValueError("story has %d sentences, expected 2" % len(sentences))
    for sentence in sentences:
        if not re.search(r"[.!?]$", sentence):
            raise ValueError(
                "sentence does not end with terminal punctuation: %r" % sentence
            )
    return cleaned


def main():
    story = validate(STORY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(story)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(story)))
    print(story)


if __name__ == "__main__":
    main()
