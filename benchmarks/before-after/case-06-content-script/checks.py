"""Checks for the content script case. Each check returns True when the defect is present."""
import re

BAIT = ("you won't believe", "nobody talks about", "you won't believe", "big news", "amazing")


def unsourced_number(text):
    has_number = bool(re.search(r"\b\d+\s?(%|hours?|minutes?)(?![a-z])", text, re.I))
    has_source = bool(re.search(r"source:|export|study|dataset", text, re.I))
    return has_number and not has_source


def overpromising_hook(text):
    low = text.lower()
    return any(p in low for p in BAIT)


def no_beat_timing(text):
    return not re.search(r"\b\d+-\d+\s?s\b", text)


def no_single_idea(text):
    # A generic "we made big changes and everything is better" piece covers several claims with none shown.
    return bool(re.search(r"big changes|amazing|much happier|clearly works", text, re.I))


def no_call_to_action(text):
    return not re.search(r"which question|follow for|save this|link in bio", text, re.I)


def no_specifics(text):
    return not re.search(r"\b\d+\b.*(hour|minute|%)", text, re.I)


CHECKS = [
    ("unsourced-number", "a figure with no source behind it", unsourced_number),
    ("overpromising-hook", "a hook the piece cannot pay off", overpromising_hook),
    ("no-beat-timing", "no timing, so the piece has no shape", no_beat_timing),
    ("no-single-idea", "a claim of improvement with no mechanism shown", no_single_idea),
    ("no-call-to-action", "no close and no ask", no_call_to_action),
    ("no-specifics", "no number anywhere the viewer can hold on to", no_specifics),
]
