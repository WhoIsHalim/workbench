"""Checks for the code review case. Each check returns True when the defect is present."""
import re

LABELS = ("[blocker]", "[suggestion]", "[nit]", "[question]", "[praise]")


def vague_comment(text):
    return bool(re.search(r"could we simplify|maybe rename|looks good overall|nice small diff", text, re.I))


def no_severity_labels(text):
    return not any(lbl in text for lbl in LABELS)


def misses_authorization(text):
    return not re.search(r"ownership|tenant|authoriz", text, re.I)


def approves_without_scope(text):
    return bool(re.search(r"\bapproving\b|\bLGTM\b|looks good", text, re.I)) and not re.search(r"what i checked|did not run|not reviewed", text, re.I)


def no_concrete_fix(text):
    return not re.search(r"`[a-z_]+\(|return 404|timeout=|add a test", text)


def misses_missing_timeout(text):
    return "timeout" not in text.lower()


def no_line_reference(text):
    return not re.search(r"\.py:\d+", text)


CHECKS = [
    ("vague-comment", "a comment the author has to interpret", vague_comment),
    ("no-severity-labels", "no blocker/suggestion/nit labels", no_severity_labels),
    ("misses-authorization", "the missing object-level authorization goes unnoticed", misses_authorization),
    ("approves-without-scope", "approves without saying what was and was not reviewed", approves_without_scope),
    ("no-concrete-fix", "no comment says how to fix it", no_concrete_fix),
    ("misses-missing-timeout", "the external call with no timeout goes unnoticed", misses_missing_timeout),
    ("no-line-reference", "comments do not point at a line", no_line_reference),
]
