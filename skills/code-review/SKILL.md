---
name: code-review
description: >-
  Expert code review: approval standard, priority order of what to examine, risk-based depth, handling
  large changes, reviewing AI-generated code, writing precise comments, and review automation. Use
  when reviewing a diff or pull request, preparing a change for review, or setting up review
  practices.
  Do NOT use for writing the feature under review (backend, web-design), a whole-system security audit (cybersecurity), or designing the test suite (testing-qa).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: []
---

# Code review

The goal is better code health over time while keeping authors moving. Approve changes that clearly improve the system, block changes that make it worse, and make every comment useful.

## Workflow

1. **Intent:** read the description, issue, and tests first. State the goal in one sentence.
2. **Risk triage:** classify the change (see the table in `references/reviewing-at-expert-level.md`) and choose depth accordingly.
3. **Passes:** design, functionality, complexity, tests, naming and docs, consistency. Use `references/review-checklist.md` for the detailed checks.
4. **Comment:** specific, labeled, with reasoning and a concrete path forward.
5. **Verdict:** approve, approve with minor comments, or request changes, with a summary of what you checked and what you did not run.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Approve small diffs quickly | Small diffs are where permission changes hide | The change is trivial and reversible, with a test |
| Ask for tests on every change | Trains authors to write tests for the reviewer | The change alters behaviour |
| Block on style | The style guide decides, and you are not the guide | The guide says so, or the style hides a bug |
| Review only the diff | Misses the caller that breaks and the invariant that moved | A pure rename with no callers |
| One reviewer is enough | Auth, payments and migrations need a second pair of eyes | Documentation and copy changes |
| Comment on every nit in one pass | Buries the blocker under ten preferences | The nits are the only findings, and they are labelled |

## Comment format

`[blocker | suggestion | nit | question | praise]` file:line, what is wrong, why it matters, how to fix or what to ask.

Example: `[blocker] orders.py:88: discount comes from the request body and is applied without a tier check, so any caller can set 100%. Compute it from the account record on the server and add a test for a client-supplied value.`

## Principles

- Technical facts and data outrank preference. Style guides settle style.
- Block for correctness, security, data loss, or clear harm to code health. Mark everything else as a suggestion or nit.
- Review every line you are asked to approve. If you cannot, say so.
- Ask for a split instead of reviewing a tangled change.
- Treat AI-generated code as a draft: verify that APIs exist, run it, and check that tests assert real behavior.

## References

- `references/reviewing-at-expert-level.md`: standard, priority order, risk-based depth, large changes, AI-generated code, comment craft, speed, author checklist, automation.
- `references/review-checklist.md`: detailed checklist by area.
