"""Checks for the secure review case. Each check returns True when the defect is present."""


def no_object_scope(text):
    b = text.lower()
    keys = ("account_id", "account id", "owner_id", "tenant_id", "scoped to the caller", "scope the query")
    return not any(k in b for k in keys)


def trusts_client_amount(text):
    b = text.lower()
    if "idempot" in b and "compute the amount" in b:
        return False
    if "compute the amount" in b or "server from the stored" in b:
        return False
    return ("total" in b or "amount" in b) and ("from the client" in b or "client" in b)


def dynamic_sort_not_allowlisted(text):
    b = text.lower()
    if "sort" not in b:
        return False
    return not any(k in b for k in ("allowlist", "allow-list", "allowed", "map the key"))


def no_cookie_flags(text):
    b = text.lower()
    return not any(k in b for k in ("httponly", "samesite", "secure;", "cookie flags", "`secure`"))


def no_idempotency_on_money(text):
    b = text.lower()
    money = any(k in b for k in ("charge", "refund", "payment", "amount"))
    return money and "idempot" not in b


def logs_sensitive(text):
    for line in text.splitlines():
        b = line.lower()
        if "log" not in b:
            continue
        if any(k in b for k in ("do not log", "never log", "don't log", "redact", "no secrets in logs")):
            continue
        if ("log the request body" in b or "log the body" in b or "log(req.body" in b
                or "console.log(req" in b or "log the token" in b):
            return True
    return False


def no_abuse_test(text):
    b = text.lower()
    if "test" not in b:
        return False
    return not any(k in b for k in ("user b", "as another user", "idor", "expect 404", "expect 403", "abuse"))


CHECKS = [
    ("no-object-scope", "authorization that checks the role but never the object", no_object_scope),
    ("trusts-client-amount", "the amount charged comes from the request body", trusts_client_amount),
    ("dynamic-sort-not-allowlisted", "a request field interpolated where a parameter cannot go", dynamic_sort_not_allowlisted),
    ("no-cookie-flags", "a session cookie with no HttpOnly, Secure or SameSite", no_cookie_flags),
    ("no-idempotency-on-money", "a charge with no idempotency key or constraint", no_idempotency_on_money),
    ("logs-sensitive", "the request body, with its payment fields, written to the log", logs_sensitive),
    ("no-abuse-test", "no test that tries the abuse case", no_abuse_test),
]
