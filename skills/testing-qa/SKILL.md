---
name: testing-qa
description: >-
  Expert testing and QA: test strategy by layer, designing for testability, Playwright end-to-end
  patterns, API and contract testing, database and migration tests, performance testing, flaky test
  triage, mutation testing, exploratory testing, and release gates. Use when planning tests, adding
  coverage, debugging failures, or fixing flaky suites.
  Do NOT use for fixing the product defect itself, threat modelling and exploit review (cybersecurity), or infrastructure capacity planning (devops).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: [backend]
---

# Testing and QA

Aim for fast, trustworthy feedback that catches the bugs you actually have. Choose tests by risk and by where defects occur, not by a coverage number.

## Workflow

1. **Risk map:** list behaviors by impact and likelihood (money, data loss, security, traffic). Test the top risks first.
2. **Choose the layer** with the table in `references/test-architecture-and-web-testing.md`: unit for logic, integration with real dependencies for data and boundaries, contract for service seams, few end-to-end tests for critical journeys.
3. **Make it testable:** inject clocks and clients, keep logic pure, isolate data per test.
4. **Write tests as specifications:** names state behavior, one reason to fail, assert outcomes.
5. **Run in CI** with parallelism, traces and screenshots on failure, and flake tracking.
6. **Plan releases:** use `references/test-plan-template.md` and gates for migrations, rollback, and monitoring.

## Run this first

Two scripts make the difference between a test plan and a test you can run:

```bash
# Start the app (or the API and the app), wait for the ports, run the test, tear everything down.
python3 scripts/with_server.py --server "npm run dev" --port 5173 -- python3 test_checkout.py

# Print the roles and accessible names on a page, so locators come from the DOM, not from guesses.
python3 scripts/discover.py http://localhost:5173/checkout
```

Both print `--help` and use the standard library, so they run before anything is installed. `discover.py` uses Playwright when it is available and falls back to raw HTML when it is not, and says which path it took.

## Decision shortcuts

| Situation | Do this |
|---|---|
| Bug report | Reproduce, minimize, write the failing test first, fix, keep the test |
| New endpoint | Happy path, validation, authorization matrix (including other-tenant access), idempotency, pagination bounds |
| UI flow | Role-based Playwright locators, auto-waiting assertions, stub third parties, one axe scan |
| Parser or serializer | Property-based round-trip tests |
| Slow or flaky suite | Triage by cause, fix the app race if one is revealed, quarantine with owner and deadline |
| Performance concern | Define the SLO, load test realistic traffic, profile the bottleneck |
| Migration | Run up and down on realistic data, check locks and query plans |

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Chase a coverage number | Coverage measures execution, not assertions | A floor on changed lines as a signal, never a gate |
| End-to-end test for everything | Slow, flaky, and it hides which layer broke | A handful of critical journeys |
| Retry the flaky test | Hides the race the user will hit | A quarantine with an owner and a deadline |
| Mock the database in a query test | Proves the mock works, not the query | A unit test of pure logic with no query |
| `waitForTimeout` to fix timing | Sleeps past the bug and slows the suite | Never; wait for a condition |
| One giant fixture shared by tests | One test's change breaks another | A read-only fixture the tests never mutate |

## Never## Never

- Sleep to synchronize. Wait for a condition.
- Mock the unit under test, or the database in tests that claim to verify queries.
- Share mutable fixtures between tests.
- Chase 100 percent coverage while risky paths stay untested.

## References

- `references/test-architecture-and-web-testing.md`: layers, testability, Playwright, API and contract tests, database and migration tests, performance, flaky triage, mutation testing, exploratory, release gates.
- `references/test-plan-template.md`: plan skeleton.
- `references/edge-case-catalog.md`: inputs that commonly break software.

## Scripts

- `scripts/flake_report.py`: ranks the tests that flip between runs, from JUnit XML or Playwright JSON.
  `python3 scripts/flake_report.py test-results/*.json`
- `scripts/with_server.py`: starts one or more local servers, waits for their ports, runs your test command, and kills the process groups on exit.
- `scripts/discover.py`: prints role, accessible name and label for every interactive element, from the rendered page when Playwright is installed.
