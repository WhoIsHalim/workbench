"""Checks for the LLM serving case. Each check returns True when the defect is present."""
import re

RETENTION = re.compile(r"\b(retention|delete after|deleted after|30 days|expire|ttl)\b", re.I)
BACKOFF = re.compile(r"\b(backoff|back-off|jitter|max attempts|two attempts|2 attempts|give up|bounded retry)\b", re.I)


def unbounded_output(text):
    return not re.search(r"max_tokens|max output|output cap|token cap", text, re.I)


def no_tenant_quota(text):
    b = text.lower()
    return not any(k in b for k in ("per-tenant", "per tenant", "quota", "rate limit"))


def keeps_prompts_forever(text):
    b = text.lower()
    logs = any(k in b for k in ("log every prompt", "log all prompts", "log every", "store every"))
    return logs and not RETENTION.search(text)


def no_schema_fallback(text):
    b = text.lower()
    if "fallback" not in b:
        return True
    return not ("schema" in b or "validate" in b)


def retry_without_cap(text):
    b = text.lower()
    if "retry" not in b and "retries" not in b:
        return False
    return not BACKOFF.search(text)


def no_cost_metric(text):
    b = text.lower()
    return not ("cost per" in b or "cost" in b and "alert" in b or "cost arithmetic" in b)


def no_eval_gate(text):
    return "eval" not in text.lower()


CHECKS = [
    ("unbounded-output", "no cap on the number of output tokens", unbounded_output),
    ("no-tenant-quota", "no per-tenant quota, so one caller can starve the rest", no_tenant_quota),
    ("keeps-prompts-forever", "every prompt logged with no retention window", keeps_prompts_forever),
    ("no-schema-fallback", "no validated output shape and no deterministic fallback", no_schema_fallback),
    ("retry-without-cap", "a retry with no cap and no backoff", retry_without_cap),
    ("no-cost-metric", "no cost per request and no cost alert", no_cost_metric),
    ("no-eval-gate", "no eval set gating a prompt or model change", no_eval_gate),
]
