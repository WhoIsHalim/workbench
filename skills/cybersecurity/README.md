# Cybersecurity skill card

Defensive security for systems you own or are authorized to assess: what can be attacked, what control stops it, and how you would know it happened.

## When to use

- Threat modelling a feature, a service or an AI agent.
- Reviewing code or configuration against a known weakness class.
- Supply chain, secrets, pipeline and dependency risk.
- Preparing for or responding to an incident.

## When not to use

- Systems you do not own or lack written authorization to test.
- Maintainability and style review: `code-review`.
- Compliance paperwork with no engineering decision in it.

## Inputs you need

The architecture and trust boundaries, who can reach what, what data is sensitive, the deployment shape, the authorization model, and what the system already logs.

## Outputs to expect

A threat list with the control for each and the residual risk you accept, concrete code or configuration changes, the detection you would need to notice abuse, and the first three actions if it happens.

## Files in this skill

| File | Use it for |
|---|---|
| `references/owasp-top10-2025-playbook.md` | The current category list, the check per category, and where the list misleads |
| `references/secure-coding.md` | The pattern that replaces each common default, with code, plus a review checklist |
| `references/incident-response-and-ai-security.md` | Response sequence, and prompt injection against agents |

## Limits

Static review finds classes of bug, not every bug. Anything that depends on a live exploit needs a real test in an environment you control. Severity calls here are engineering judgement, not a compliance ruling.

## Right and wrong

**Wrong:** "Sanitize the input."
**Why:** it does not say which sink, and sanitizing for HTML does nothing for a SQL sink.
**Right:** "Parameterize the query in `orders.py:88`; the value reaches string concatenation. Also cap `limit` at 100 server-side, because the client controls it."

**Wrong:** "The agent has a system prompt that says not to reveal secrets."
**Why:** instructions are not a control; content the agent reads can override them.
**Right:** "The agent never holds a credential it can print: secrets stay in the tool layer, tools allowlist the operations, and every tool call is authorized per user."

## Verification

- Semgrep or the language's linter in CI, with the rules in `examples/cybersecurity/`.
- A test per authorization boundary: call every new route as a user who must not reach it.
- Secrets scan on the repo and on the built image.
