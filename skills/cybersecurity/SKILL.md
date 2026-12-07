---
name: cybersecurity
description: >-
  Defensive security for applications, cloud, and AI systems: threat modeling, OWASP Top 10:2025
  review, secure coding patterns, supply chain controls, pipeline security testing, hardening,
  incident response, and securing LLM agents against prompt injection. Use when reviewing
  security, fixing a vulnerability, designing a secure system, or preparing for an incident. Only for systems you
  own or are authorized to assess.
  Do NOT use for testing systems you do not own or lack written authorization to assess, maintainability and style review (code-review), or compliance paperwork with no engineering decision in it.
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: []
---

# Cybersecurity (defensive)

Scope: protect systems you own or are explicitly authorized to assess. Do not assist attacks on systems without authorization.

## Workflow

1. **Scope and assets:** what data and actions matter, who the adversaries are, which trust boundaries exist.
2. **Threat model:** data-flow diagram, STRIDE per boundary, abuse cases for business flows. Record risk, decision, owner.
3. **Review against the standard:** go through `references/owasp-top10-2025-playbook.md` category by category, then the API and LLM lists it links.
4. **Code-level patterns:** `references/secure-coding.md` for injection, XSS, access control, crypto, deserialization, files, SSRF.
5. **Automate:** add the pipeline checks listed in the playbook (secrets, SAST, dependency, container, IaC, DAST).
6. **Prepare to respond:** `references/incident-response-and-ai-security.md` for the runbook, cloud and container hardening, and agent security.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Sanitize the input instead of removing the sink | Every new caller has to remember | A legacy sink you cannot remove yet, with a test per caller |
| WAF rule as the fix | Blocks a pattern, not the vulnerability | Buying time while the code fix ships |
| Rotate the key and move on | A leaked key was already used | The leak is confirmed unused, and you checked the logs |
| CVSS score decides priority | Reachability and exposure decide risk | Communicating severity to people who need one number |
| Deny-list of bad inputs | Always incomplete | A second layer behind an allowlist |
| "We are too small to be a target" | Automated scanning does not check size | Never |

## Prioritization## Prioritization

Rank findings by exploitability times impact times exposure. A reachable, unauthenticated flaw on sensitive data beats a theoretical flaw behind admin login. Use CVSS for communication, add EPSS and CISA KEV to decide what to fix first.

## Heuristics for reviewers

- Follow untrusted data from entry to sink. Name each sink: query, command, template, file path, URL fetch, deserializer, HTML output, LLM prompt.
- At each object access ask: where is ownership checked?
- At each secret ask: where is it stored, who can read it, how is it rotated?
- At each dependency ask: who maintains it, how is it pinned and verified?
- At each failure path ask: does it fail closed, and does it leak?
- At each AI integration ask: what untrusted text reaches the model, and what can the model do with tools?

## Output format for findings

Title, severity with reasoning, affected component and version, reproduction steps (authorized target only), impact, fix with code or config, and a regression test. Report privately and allow time to fix.

## Do not

- Run scans or exploits against systems without written authorization.
- Store or paste real secrets in reports or tickets.
- Invent your own cryptography or hide weak controls behind obscurity.

## Scripts

- `scripts/semgrep-rules.yml`: rules for injection sinks, unsafe execution, untrusted deserialization, hardcoded secrets and model output reaching a shell or a query. Each finding names the fix.
  `semgrep --config scripts/semgrep-rules.yml --error`
