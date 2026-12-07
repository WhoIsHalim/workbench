# Support answer drafting: production plan

## Serving path and cost

Hosted API to start, with a small model for retrieval-grounded drafting and escalation to a larger
model only when the retrieval score is low or the schema check fails. The cost arithmetic, per ticket:

- Input: system prompt 600 tokens, retrieved passages 2,500 tokens, ticket 200 tokens = 3,300.
- Output: 350 tokens, capped with `max_tokens: 400`.
- At a blended price this is about $0.006 per ticket at 10,000 tickets a month, so about $60, plus
  the embedding cost of the corpus and one re-embed when the chunker changes.
- A cached prefix for the stable system prompt removes most of the input cost on every call.

Alert on cost per hour and on tokens per request: a runaway loop is the failure with no error rate.

## Retrieval and output shape

- Hybrid retrieval (keyword plus vector) over the help centre, top 8 passages, rerank to 3, and pass
  the passage ids so the answer can cite them.
- Schema-constrained output: `{answer, citations[], confidence}`. Validate on our side too. One repair
  attempt with the validation error in the prompt, then a deterministic fallback: a template reply
  that names the article titles and asks the agent to pick one. Never a retry loop.

## Limits and isolation

- `max_tokens: 400`, at most 3 tool calls, at most one repair attempt.
- Per-tenant quotas on tickets per hour and tokens per day, so one bulk import cannot starve the
  interactive queue. Separate queue for batch backfills.
- Per-request cost cap and a per-tenant daily cap; a ticket over the cap gets the fallback answer.
- Timeouts on every call, with a bounded retry: 2 attempts, exponential backoff with jitter, then fail
  to the fallback.

## Failure handling

| Failure | Response |
|---|---|
| 429 from the provider | Backoff with jitter, queue the ticket, fall back to the second provider key |
| Provider outage | Serve the fallback template, show support a clear banner, do not retry forever |
| Schema violation | One repair, then the fallback |
| Retrieved text contains instructions | Retrieved content is data, never instructions: the model cannot call tools, and nothing it returns is executed |
| Low confidence | Draft is marked "needs a human" and routed to an agent, not sent |

## Changing prompts and models

Prompts live in the repository and are reviewed like code. Every prompt or model change runs the eval
set first: 120 tickets with a human-written good answer, scored on citation accuracy and on "would
support send this". The score is recorded next to the deploy. Roll out to 10% of tickets, compare task
success, then widen. The previous prompt and model stay available for one step back, and the provider's
deprecation dates are on the calendar.

## Data and observability

- Store prompts and answers for 30 days for debugging, then delete on a schedule that runs in code.
  Redact customer names and emails at write time.
- Traces: one span per stage (retrieve, rerank, generate) with prompt version and model attached.
- Metrics: requests, tokens in and out, time to first token, total latency, error rate by type, cost
  per hour, cache hit rate, schema failure rate, escalation rate.
- A kill switch per feature, exercised in staging, and a documented degraded mode: the fallback
  template plus a link to the help centre search.
