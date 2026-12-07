# Task: review a 40-line diff that adds invoice routes

The diff adds a read route and a "send reminder" route to an invoices API that is multi-tenant.
`baseline/` is the review from the common defaults: a friendly approval with a couple of style notes.
`with-skill/` is the same review under `skills/code-review`. `checks.py` encodes the rules the skill
states, so the difference you see is what the skill made the reviewer notice.
