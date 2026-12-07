# Review checklist

Work top to bottom; stop and comment when a box fails. Each line is a question with a wrong answer that ships, not a box to tick from memory.

## Correctness

- [ ] Empty, null, minimum, maximum and duplicate inputs handled
- [ ] Off-by-one and boundary conditions checked
- [ ] Errors handled or deliberately propagated, never swallowed silently
- [ ] Concurrency: shared state, races, ordering, idempotency
- [ ] Time: time zones, DST, clock skew, expiry
- [ ] Resources closed: files, connections, locks
- [ ] Partial failure leaves consistent state (the write and its side effect either both happen or neither)

## Security

- [ ] All external input validated and encoded for its destination
- [ ] Queries parameterized; no string-built SQL, shell, or HTML
- [ ] Authorization checked per object, not only per route
- [ ] Identity comes from the session, never from the request body
- [ ] No secrets, tokens or personal data in code or logs
- [ ] Failure paths do not leak internals to the caller

## Data and migrations

- [ ] Migration compatible with the code currently running (expand, migrate, contract)
- [ ] No lock taken on a large table during business hours
- [ ] Backfill batched, resumable and throttled
- [ ] Rollback does not require a restore
- [ ] Index added for the new access pattern, and the query plan checked

## Performance

- [ ] No N+1 query on a path that runs per request
- [ ] Pagination on anything that can grow
- [ ] No unbounded loop, queue or in-memory collection
- [ ] Caching has an invalidation story, and per-user data is not under a shared key
- [ ] A measured number behind any claim that this is faster

## API and contract

- [ ] Additive changes only, or a version and a deprecation path
- [ ] Errors follow the existing shape, with a machine-readable code
- [ ] Idempotency on anything a client may retry
- [ ] Timeouts on every external call, shorter than the caller's budget

## Observability and operations

- [ ] New failure mode has a log, a metric or an alert that would catch it
- [ ] No log line that will flood on a loop
- [ ] Config and secrets come from the environment, not the code
- [ ] Feature flag or kill switch for anything risky, with an owner

## Tests

- [ ] Tests assert behavior, and would fail if the change were reverted
- [ ] Edge cases from the first section appear in the tests
- [ ] No sleeps, no shared mutable fixtures, no dependence on test order
- [ ] New public behavior has a test a reviewer can read as a specification

## Naming, comments, docs

- [ ] Names say what, not how
- [ ] Comments say why; the code says what
- [ ] Docs and examples updated where behavior changed
- [ ] No commented-out code, no TODO without an owner

## UI (when the diff touches it)

- [ ] Screenshots at 375, 768 and 1280 px
- [ ] Keyboard reachable, focus visible
- [ ] Empty, loading, error and offline states exist
- [ ] Text does not overflow at the longest realistic label
