# Reviewing at expert level

## 1. The standard

Approve a change once it definitely improves the overall health of the code, even if it is not perfect. There is no perfect code, only better code. Block only for changes that worsen code health, add unwanted features, or carry real risk. Technical facts and data outrank opinions. On style, the style guide decides, and what it does not cover is personal preference. Design is judged on principles, not taste. Prefix minor polish with "Nit:".

The wrong default: approving to be polite, or blocking to be thorough. Both are the same failure, which is a verdict that does not match the risk of the diff. The condition that makes a soft approval right: the change is small, reversible, and the worst case is a cosmetic bug.

## 2. What to look for, in priority order

1. **Design:** right place, right abstraction, fits the system, does not pre-build for imagined needs.
2. **Functionality:** does it do what the author intended, and is that good for users? Think about edge cases, concurrency, and failure.
3. **Complexity:** could another engineer understand it quickly and change it safely? Over-engineering counts as a defect.
4. **Tests:** present, meaningful, would fail when the code breaks.
5. **Naming, comments, documentation:** names say what, comments say why, docs updated.
6. **Consistency and style:** follow existing patterns.
7. **Every line:** read every human-written line. Skim generated or data files, but know what they are.
8. **Context:** view the change in the file and the system, not only the diff.

## 3. Risk-based depth

| Change type | Review focus |
|---|---|
| Auth, payments, permissions | Authorization paths, input validation, logging, rollback, second reviewer |
| Database migration | Locks, backfill size, compatibility with old code, rollback, index builds |
| Concurrency or caching | Races, ordering, invalidation, idempotency |
| Public API | Compatibility, naming, errors, docs, versioning |
| Dependency update | Changelog, license, transitive changes, lockfile diff |
| Config or infrastructure | Blast radius, environment differences, secrets |
| Refactor | Behavior unchanged, tests unchanged, small steps |
| UI | Screenshots at several sizes, keyboard and screen reader behavior |

The wrong default: reviewing everything at the same depth. A 30-line permission change and a 30-line copy change are not the same review, and treating them alike is how the permission change gets a skim. The condition that makes a uniform skim right: generated files, lockfiles and vendored code, where you check provenance rather than content.

## 4. Reviewing large or messy changes

- Ask to split: refactor separate from behavior, mechanical moves separate from logic.
- Review in layers: tests first (they state the intent), then interfaces, then implementation.
- Say which part you reviewed and which you did not. "Reviewed the migration, not the UI" is an honest review; a blanket approval of 900 unread lines is not.
- If the change cannot be split, review it in the order the risk sits, not the order the files appear.

## 5. Reviewing AI-generated code

Treat it as a draft from a confident author who has not run it.

| Check | Why it fails specifically for generated code |
|---|---|
| Does every API, method and flag exist, with that signature? | Plausible-looking calls to functions that were never written |
| Does it run? | Code that reads correctly and throws on the first real input |
| Do the tests assert behavior, or the implementation? | Tests written to match the code rather than the requirement |
| Are error paths real, or a `try/catch` that logs and continues? | Silent failure dressed as resilience |
| Are the dependencies real, current, and licensed as expected? | Hallucinated packages, or the wrong one of two similar names |
| Is the diff the size the task needed? | Broad rewrites where a targeted change was asked for |

The wrong default: reviewing generated code by reading it, because it reads well. Generated code is optimized to read well. The condition that makes reading enough: a pure rename or a mechanical change with a test that fails without it.

## 6. Comment craft

| Weak comment | Why it fails | Better |
|---|---|---|
| "This is wrong." | The author has to guess what you know | "[blocker] orders.py:88: the discount comes from the request body, so any caller can set 100%. Compute it from the account record and add a test for a client-supplied value." |
| "Can we simplify?" | An opinion with no target | "[suggestion] The retry block repeats the timeout logic three times; extracting `withRetry()` would remove about 20 lines." |
| "Nit: rename this." | Fine, but say why if it matters | "[nit] `data` is three different shapes in this file; `ordersPage` would read better." |
| "Why?" | Reads as an objection | "[question] Is this called on the request path or only from the worker? It changes whether the 2 s timeout is safe." |
| Silence on the good part | The author learns nothing about what to repeat | "[praise] The migration guard here is the reason this will not page anyone." |

Rules that make comments land: one comment per issue, the label first, the line reference exact, the fix concrete, and the reasoning attached. Never make a reviewer's preference look like a requirement; never make a requirement look optional.

## 7. Speed

- Read the description and the tests before the diff. Ten minutes there saves an hour in the diff.
- Batch comments: one review pass with all findings beats six notifications.
- Timebox the first pass to the risk areas, then decide whether the rest needs a second pass.
- A review that takes longer than the change took to write is usually a sign the change should be split, not that the reviewer is slow.

## 8. What a reviewer must not do

- Approve code they did not read.
- Request a rewrite to their own style when the guide is silent.
- Hold a change for a concern that belongs in a follow-up, without saying so.
- Block on a hypothetical future requirement the change does not claim to meet.
- Leave a blocker as a question mark in a chat message instead of the review.

## 9. Automation earns its place only here

Automate what a machine decides better than a person: formatting, lint, type checks, test execution, dependency and license scanning, secret scanning, coverage of changed lines as a signal (not a gate). Everything above in this file is a judgment call and belongs to a human.

The wrong default: adding a linter rule for every review comment. It converts a one-time judgment into a permanent gate that nobody remembers the reason for.

## 10. Author-side checklist, before requesting review

- The description states the problem, the approach, and what you did not do.
- The diff is the smallest one that solves it.
- Tests fail without the change.
- You ran it, not only the tests.
- Screenshots for UI changes, at the sizes the reviewer will care about.
- Risky parts are called out, with the rollback plan.
