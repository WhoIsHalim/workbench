"""Checks for the mobile release case. Each check returns True when the defect is present."""


def ships_to_all_at_once(text):
    b = text.lower()
    if "100%" not in b:
        return False
    return not any(k in b for k in ("staged", "rollout", "5%", "phased"))


def permissions_at_launch(text):
    for line in text.splitlines():
        b = line.lower()
        if "at first launch" not in b and "at launch" not in b:
            continue
        if any(k in b for k in ("moment of need", "in context", "not on first launch", "after the first order")):
            continue
        return True
    return False


def ota_without_scope(text):
    b = text.lower()
    if "over the air" not in b and "ota" not in b and "codepush" not in b:
        return False
    return not any(k in b for k in ("js and assets only", "native module", "runtimeversion", "sign the updates"))


def no_crash_free_metric(text):
    b = text.lower()
    return "crash-free" not in b and "crash free" not in b


def no_offline_plan(text):
    b = text.lower()
    if "spinner" in b and not any(k in b for k in ("cache", "queue", "last known")):
        return True
    return "offline" not in b and "cache" not in b


def no_kill_switch(text):
    b = text.lower()
    return not any(k in b for k in ("kill switch", "feature flag", "server-side switch", "pause the staged rollout", "pause the rollout"))


def secret_in_bundle(text):
    b = text.lower()
    if "api key" not in b and "api-key" not in b:
        return False
    return not any(k in b for k in ("lives on the server", "goes through our api", "no key", "nothing shipped"))


CHECKS = [
    ("ships-to-all-at-once", "a release to 100% on day one with no staged rollout", ships_to_all_at_once),
    ("permissions-at-launch", "permission prompts fired at first launch", permissions_at_launch),
    ("ota-without-scope", "over-the-air updates with no limit to JS or signing", ota_without_scope),
    ("no-crash-free-metric", "no crash-free session metric and no alert", no_crash_free_metric),
    ("no-offline-plan", "offline handled by a spinner with no cache or queue", no_offline_plan),
    ("no-kill-switch", "no way to stop a bad release without a store review", no_kill_switch),
    ("secret-in-bundle", "an API key shipped inside the app", secret_in_bundle),
]
