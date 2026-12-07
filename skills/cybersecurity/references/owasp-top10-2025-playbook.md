# OWASP Top 10:2025 playbook

The current OWASP Top 10 release is the 2025 edition (owasp.org/Top10/2025). Categories below match its published list. For each: how it appears in code, what to check, and the fix pattern.

| # | Category | Typical failure | Check | Fix pattern |
|---|---|---|---|---|
| A01 | Broken Access Control | Missing object-level checks, IDOR, privilege escalation via parameters, forced browsing, CORS misconfig | Try user A reading user B's id. Remove role checks in tests. Replay admin requests as a normal user | Central policy layer, deny by default, ownership in every query, server-side role checks, signed or unguessable ids as defense in depth |
| A02 | Security Misconfiguration | Default credentials, verbose errors, open cloud buckets, permissive CORS, missing headers, debug mode in production | Scan configs and IaC (Checkov, tfsec, Trivy), CIS benchmarks, header scanners | Hardened baselines as code, minimal images, separate environments, automated config drift detection |
| A03 | Software Supply Chain Failures | Malicious or vulnerable dependencies, typosquatting, compromised CI, unpinned actions, unsigned artifacts | SBOM, `npm audit`/`pip-audit`/OSV-Scanner, dependency review on PRs, check lockfile integrity | Pin and lock, verify provenance (Sigstore, SLSA), minimal dependencies, least-privilege CI tokens, pin CI actions by commit SHA, private registry with allowlist |
| A04 | Cryptographic Failures | Plaintext sensitive data, weak hashing, hard-coded keys, no TLS, bad randomness | Search for MD5/SHA1 on passwords, custom crypto, `Math.random` for tokens | TLS everywhere with HSTS, AEAD encryption (AES-GCM, ChaCha20-Poly1305), Argon2id for passwords, KMS-managed keys with rotation, CSPRNG for tokens |
| A05 | Injection | SQL, NoSQL, OS command, LDAP, template, XSS built from untrusted input | Static analysis (Semgrep, CodeQL), fuzzing, grep for string-built queries and `eval`/`exec` | Parameterized queries, allowlist validation, contextual output encoding, no shell (pass arg arrays), CSP |
| A06 | Insecure Design | Missing rate limits, no abuse-case thinking, business-logic flaws (coupon stacking, race conditions) | Threat model, abuse cases, review of critical flows | Threat modeling in design, secure design patterns, limits and quotas, security requirements in user stories, tests for abuse cases |
| A07 | Authentication Failures | Credential stuffing, weak recovery, session fixation, missing MFA | Test lockout, reset flow, session rotation | MFA or passkeys, breached-password checks, rate limits, secure session handling, uniform error messages |
| A08 | Software or Data Integrity Failures | Insecure deserialization, unsigned updates, CI/CD pipeline tampering, trusting data from untrusted sources | Search for `pickle`, Java native serialization, YAML unsafe load, auto-update without signature | Signed artifacts and updates, safe data formats with schema validation, protected pipelines with reviews |
| A09 | Security Logging and Alerting Failures | No logs for auth or access control events, logs not monitored, no alerting | Simulate an attack and see whether anyone is alerted | Log auth events, authorization failures, input validation failures, admin actions with correlation ids. Central log store, alerts, tested response runbooks, no secrets in logs |
| A10 | Mishandling of Exceptional Conditions | Fail-open logic, unhandled exceptions leaking data, inconsistent error handling, resource exhaustion on error paths | Fuzz error paths, kill dependencies, send malformed input | Fail closed, central error handling, consistent safe messages, timeouts and limits, tests for failure modes |

Verify the category names against the live OWASP page before citing them, since editions change.

## When the list misleads you

The wrong default is to treat the Top 10 as a checklist to work through in order, or as a coverage map of your own system. It is neither: it ranks the classes of failure that keep appearing in real breaches, weighted toward what is observable and testable at scale.

- **A01 to A05 cover most of what actually happens.** A team that spends a quarter on A08 and A10 while object-level authorization is unchecked has polished the wrong thing.
- **It is not exhaustive.** Platform configuration you inherit, third-party SaaS you integrate, your own business logic (coupon stacking, refund abuse, seat limits), and the humans who can be persuaded are all underweighted or absent.
- **Editions change.** Category names and membership move between releases, so an audit should state the edition it was measured against. A finding that cites a category from a different edition cannot be compared.
- **Use it for communication and prioritisation, ASVS for coverage.** The Top 10 tells you what to fix first and gives you words a non-specialist recognises; ASVS gives you the requirements list to verify against.
- **The fix pattern column is a direction, not a design.** "Parameterized queries" does not tell you how to handle the dynamic sort column that a parameter cannot bind, which is the case that ships the bug.

## Companion lists
- OWASP API Security Top 10 (2023): object-level authorization (BOLA), broken authentication, object property level authorization, unrestricted resource consumption, function-level authorization, sensitive business flows, SSRF, misconfiguration, improper inventory, unsafe consumption of APIs.
- OWASP Top 10 for LLM Applications: prompt injection, sensitive information disclosure, supply chain, data and model poisoning, improper output handling, excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation, unbounded consumption.
- OWASP ASVS (Application Security Verification Standard): use as a requirements checklist, pick level 1, 2, or 3 by risk.
- OWASP Cheat Sheet Series: task-focused guidance (Authentication, Session Management, Password Storage, CSRF, XSS Prevention, SQL Injection Prevention, Secrets Management, Logging).

## Security testing in the pipeline
| Stage | Tools | Catches |
|---|---|---|
| Pre-commit | gitleaks, detect-secrets | Committed secrets |
| Pull request | Semgrep, CodeQL, dependency review | Injection patterns, vulnerable dependencies |
| Build | Trivy, Grype, OSV-Scanner, SBOM (Syft, CycloneDX) | Container and library vulnerabilities |
| Infrastructure | Checkov, tfsec, kube-linter | Misconfiguration |
| Staging | OWASP ZAP, Nuclei, authenticated DAST, fuzzers | Runtime flaws |
| Production | WAF, runtime detection (Falco), bug bounty or VDP | Live attacks, unknown flaws |
Fail builds on high-severity findings with a documented exception process. Triage by exploitability and exposure, not score alone (use CVSS plus EPSS and CISA KEV for prioritization).
