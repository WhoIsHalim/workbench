# Secure coding reference

Most vulnerabilities are a reasonable default applied where it does not hold. Each section names the default, why it fails, the pattern that replaces it, and the case where the default is actually fine. Category names follow the OWASP Top 10; check the current edition before citing it.

## Authorization (the one that keeps costing breaches)

The wrong default is to check the role and forget the object: "is this user an admin?" instead of "is this row theirs?".

```python
# wrong: authentication only
row = db.get_order(order_id)

# right: scope every query to the caller
row = db.get_order(order_id, account_id=current.account_id)
```

- Put the scope in the query, not in an `if` after the fetch. A fetch followed by a check is one forgotten branch away from an exposure.
- Deny by default. A route with no policy is a bug, so make the framework fail closed when a policy is missing.
- Never take `role`, `account_id`, `price`, or `is_admin` from the request body. Take them from the session or the database.
- Test it the way an attacker would: as user A, request user B's id in every endpoint, and run the suite with the role check removed to see what else breaks.

## Injection

Bad: building a query with string concatenation.
```python
cur.execute("SELECT * FROM users WHERE email = '" + email + "'")
```
Good: parameters.
```python
cur.execute("SELECT * FROM users WHERE email = %s", (email,))
```
Same rule for shell (pass argument arrays, never `shell=True` with interpolated input), LDAP, NoSQL operators, and template engines that evaluate expressions.

- An ORM is not automatically safe: raw fragments, `order_by` built from a request field, and `extra()`/`literal()` all reintroduce the problem.
- Sort and filter fields from the client go through an allowlist, because parameters cannot bind a column name.
- Template injection is its own class: never render user text as a template. Render it as data.

## Output encoding and XSS

Encode on output for the exact context: HTML body, attribute, JavaScript string, CSS, URL. The same string needs different escaping in each, and one library call cannot cover all of them.

- Prefer a framework that escapes by default, and treat every escape hatch as a review item: `dangerouslySetInnerHTML`, `v-html`, `|safe`, `Markup()`, `innerHTML`.
- If the product needs user HTML (comments, rich text), sanitize with a maintained allowlist library on the server, then encode on output as well.
- Add a Content-Security-Policy as a second layer. A policy without `unsafe-inline` turns most XSS into a broken script instead of a stolen session.

## Passwords

- Argon2id first, then scrypt, then bcrypt. OWASP's floor for Argon2id is around 19 MiB memory, two iterations, one lane; the practical starting point is 46 to 64 MiB if the hardware allows. bcrypt at a work factor of 10 or higher (12 is a sane default today). Never SHA-256 or MD5, with or without a salt.
- The wrong default is "we hash it, so it is fine" with a fast hash. Fast is exactly what an attacker with a GPU wants.
- Check new passwords against a breached-password list (k-anonymity API or a local list), and cap length at 64 to 128 characters rather than truncating silently.
- Compare in constant time, and make login errors uniform so the response does not reveal whether the account exists.

## Sessions and tokens

- Cookies: `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`), `Path=/`, and a `__Host-` prefix where possible.
- Rotate the session id at login and at privilege change. Invalidate server-side on logout, not just by deleting the cookie.
- Idle and absolute timeouts. OWASP's session guidance suggests an idle timeout of 15 to 30 minutes for low-risk applications and shorter for high-risk; the absolute limit is a business decision, usually 8 to 12 hours.
- JWTs are not sessions. There is no revocation, so keep the lifetime short (minutes), rotate refresh tokens, and keep a server-side record of the refresh token family so a stolen one can be cut off.
- Verify the algorithm explicitly. `alg: none` and algorithm confusion are old bugs that still ship.

## Cryptography

- Use AES-GCM or ChaCha20-Poly1305 for encryption, with a library-managed key. Never reuse a nonce with the same key; that single mistake breaks GCM completely.
- Keys come from a KMS or a secret manager with rotation, not from a config file in the repo.
- Randomness: `secrets` in Python, `crypto.randomBytes` in Node, `SecureRandom` in Java. `Math.random()` and `rand()` are not random enough for anything security-relevant.
- Do not invent a scheme. If the design needs a diagram with arrows between keys, it needs a review.

## SSRF

The wrong default is to fetch whatever URL the user supplies.

- Allowlist schemes and hosts. Block `127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16` (the cloud metadata endpoint lives here), and IPv6 equivalents.
- Resolve the name, check the address, then connect to that address. A separate check-then-fetch is vulnerable to DNS rebinding.
- Disable redirects or re-validate every hop.
- Where possible, fetch through a proxy with no route to internal networks.

## Files and paths

- Never join user input into a path. Generate the stored name (UUID plus a validated extension) and keep the original name as metadata.
- Check type by content, not by the `Content-Type` header or the extension. Re-encode images to strip embedded payloads.
- Store outside the web root, serve through an application route that checks authorization, and set `Content-Disposition` for downloads.
- Cap size before reading the whole body, and cap decompressed size for archives (zip bombs).

## Deserialization and parsers

- Do not deserialize untrusted data with formats that can construct objects or run code: Python `pickle`, Java native serialization, Ruby `Marshal`, .NET `BinaryFormatter`.
- YAML: `safe_load`, never `load`. XML: disable external entities and DTDs (XXE) in every parser, which is a one-line setting people forget in the second parser they add.
- JSON is safe to parse but not safe to trust: validate the schema, and treat every field as hostile input.

## Race conditions and money

- Check-then-act is the bug: two requests pass the "balance is enough" check and both spend it. Use a database constraint, a conditional update (`UPDATE ... WHERE balance >= ?`), or a row lock.
- For anything that creates a charge, an order, or an email, accept an idempotency key and store the result against it.
- Unique constraints catch the duplicate a distributed lock forgets.

## Secrets

- No secrets in code, tests, fixtures, or CI logs. Load from the environment or a mounted file.
- Run a secret scanner in pre-commit (gitleaks, detect-secrets) because the leak usually happens on a laptop.
- A secret that reached a git history is compromised. Rotate it, then clean history. Cleaning alone is not enough.

## Errors, logging, and failing closed

- Fail closed. An exception in an authorization check must deny, not allow. The wrong default is a broad `except` that returns success.
- One error handler for the API: a stable public message plus a correlation id. Stack traces, SQL, and internal hostnames stay in the logs.
- Log authentication events, authorization failures, admin actions, and input validation failures, with who, what, when, and the correlation id.
- Never log passwords, tokens, session ids, full card numbers, or the whole request body of an auth endpoint. Redact at the logger, not at the call site.
- Neutralize newlines in logged user input, or an attacker writes fake log lines.

## Dependencies and build

Lock versions, verify integrity, review new packages before adding them (age, maintainers, download counts, whether the name is a near-miss of a popular one), and update on a schedule. CI tokens get the least privilege that builds; a workflow that can push to production from a pull request is a supply chain incident waiting for a typo.

## Review checklist

Run this over a diff that touches auth, input, or money:

1. Does every object access scope to the caller in the query?
2. Is every query parameterized, and every dynamic column allowlisted?
3. Is every escape hatch for HTML output justified?
4. Are cookies `HttpOnly`/`Secure`/`SameSite`, and is the session rotated at login?
5. Is any secret, key, or token in the diff?
6. Does every outbound fetch from user input go through an allowlist?
7. Do the failure paths deny rather than allow?
8. Do the new logs contain anything that would be a problem in a breach report?
9. Does the money path have a constraint or idempotency key?
10. Does the test suite contain at least one test that tries the abuse case?

The wrong default for this list is to run it once, at the end, on the whole application. Run it on every diff that touches these areas, because that is when the context is fresh and the fix is cheap.
