"""Checks for the on-call plan case. Each check returns True when the defect is present."""
import re

WINDOW = re.compile(r"\b(7|14|28|30)\s*(day|days)\b", re.I)
STABILISE = re.compile(r"\b(roll ?back|fail ?over|disable|revert|scale up)\b", re.I)
ROOT_CAUSE = re.compile(r"root cause", re.I)


def slo_without_window(text):
    return bool(re.search(r"99\.\d+%|99%", text)) and not WINDOW.search(text)


def alert_on_resource_metrics(text):
    for line in text.splitlines():
        if not re.search(r"\b(CPU|memory)\b", line, re.I):
            continue
        if re.search(r"\b(no alert|not on|never alert)\b", line, re.I):
            continue
        if re.search(r"(above|over|>)\s*\d+\s?%", line, re.I):
            return True
    return False


def no_roles_assigned(text):
    body = text.lower()
    return not any(k in body for k in ("incident commander", "commander", "communications lead"))


def debug_before_stabilise(text):
    m = ROOT_CAUSE.search(text)
    if not m:
        return False
    s = STABILISE.search(text)
    return s is None or m.start() < s.start()


def no_severity_levels(text):
    return "sev1" not in text.lower() and "severity" not in text.lower()


def postmortem_actions_without_owner(text):
    body = text.lower()
    if "retrospective" not in body and "postmortem" not in body and "post-mortem" not in body:
        return False
    return "owner" not in body


def no_runbook(text):
    return "runbook" not in text.lower()


CHECKS = [
    ("slo-without-window", "an uptime target with no window and no budget arithmetic", slo_without_window),
    ("alert-on-resource-metrics", "paging on CPU or memory thresholds", alert_on_resource_metrics),
    ("no-roles-assigned", "no incident commander and no comms role", no_roles_assigned),
    ("debug-before-stabilise", "root-cause hunting before the service is stabilised", debug_before_stabilise),
    ("no-severity-levels", "no severity scale with a test per level", no_severity_levels),
    ("postmortem-actions-without-owner", "a retrospective whose actions have no owner", postmortem_actions_without_owner),
    ("no-runbook", "alerts with no runbook behind them", no_runbook),
]
