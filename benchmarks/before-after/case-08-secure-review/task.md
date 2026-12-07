# Task: a security review of a checkout route

A route takes a cart, charges the card, and writes an order. Both files below review it.
`baseline/` is the review from the common defaults: validate the input, add helmet, log the request,
add a test for the happy path. `with-skill/` is the same route reviewed under `skills/cybersecurity`,
following `references/secure-coding.md`. `checks.py` encodes the rules that reference states.
