# Serving LLM features in production

The prototype calls a model and prints the answer. Production needs throughput, isolation, graceful failure and a bill you can predict. The wrong default in every section below is the one that works in a demo.

## Serving paths

| Path | Fits | Trade-off |
|---|---|---|
| Hosted provider API | Almost everything to start | Per-token cost, rate limits, provider incidents |
| Provider with provisioned throughput | Steady high volume, latency SLOs | Pay for capacity whether used or not |
| Self-hosted open weights (vLLM, TGI, SGLang) | Data cannot leave, or volume makes API cost silly | GPU operations, model updates, capacity planning |
| Batch API | Backfills, classification, enrichment | Hours of latency, a large discount |
| Distilled or small model | Narrow, high-volume tasks | Needs an eval to prove quality holds |

Start hosted. Self-host when the bill or a data-residency rule forces it, and then measure tokens per second per GPU before promising anything. The wrong default is to self-host for cost reasons before measuring: at low volume a GPU costs more per month than the tokens you would buy.

## Cost, worked out

Do this arithmetic before the launch, not after the invoice:

- Cost per request = (input tokens x input price) + (output tokens x output price). Multiply by requests per day.
- A prompt that repeats a 4,000 token system prompt on every call pays for it every call. Prefix caching, a shorter prompt, or a smaller model removes most of that cost.
- Output tokens usually cost several times input tokens. `max_tokens` is a cost control, not only a latency control.
- Retrieval is part of the bill: embedding the corpus, re-embedding it when the chunker changes, and the vector database's monthly cost.
- Add the retry multiplier. A 5% retry rate is 5% more spend, and a repair retry on structured output can double the output tokens for that request.

| Default | Why it is wrong | When it is right |
|---|---|---|
| Log every prompt and completion forever | Turns the privacy policy into a liability and grows without limit | Debug retention with a defined window, then delete |
| One big model for every call | Pays frontier prices for classification and extraction | The task genuinely needs reasoning |
| Uncapped `max_tokens` | The bill and the latency both follow the model's worst answer | Never in a request path |
| Caching only exact matches | Misses the paraphrases that dominate real traffic | Traffic is genuinely repetitive, form resubmission for example |

## Throughput and latency

- **Batch requests** on the server side where the API allows it; continuous batching is what makes self-hosting viable.
- **Stream tokens** to the user. Time to first token is the number they feel, and a 20 second answer that starts in 400 ms feels faster than a 6 second one that appears at once.
- **Cap output length.** Most latency surprises are an unbounded `max_tokens`.
- **Route by difficulty:** a small model for the easy majority, escalate on low confidence, a failed schema check, or a retrieval score under a threshold. Measure the routing accuracy, or you have moved the errors instead of the cost.
- **Cache in layers:** exact-match response cache, prompt-prefix cache for the stable part of the prompt, embedding cache for unchanged documents, and a retrieval cache for the top queries.
- **Warm the path:** keep connections alive, preload the model, and precompute what the first request would otherwise pay for.
- Budget the request explicitly: retrieval 150 ms, rerank 100 ms, first token 400 ms, generation to completion. A latency SLO without a per-stage budget cannot be debugged.

## Structured output

If the answer drives code, it must be parseable. The wrong default is to parse free text with a regex and hope.

- Use the provider's schema-constrained output where it exists, and validate with the same schema on your side anyway.
- One repair attempt with the validation error in the prompt, then a deterministic fallback: a template answer, a queued retry, or a clear failure to the user. Never a loop.
- Keep the schema small. Ten optional fields and a nested union produce more failures than three required ones.
- Treat a schema violation as a quality signal: track the rate, because a rise means the prompt changed or the model did.

## Isolation and fairness

- Per-tenant token and request quotas. One customer's batch job must not starve interactive users.
- Separate queues for interactive and background work, with the interactive one prioritized.
- Concurrency limits per provider key, and a fallback key or provider when one is throttled.
- Log cost per tenant, not just in aggregate; otherwise the expensive customer is invisible.
- Per-request caps on tokens, tool calls, and loop iterations. An agent that loops is a bill with no ceiling.

## Failure modes and what to do

| Failure | Symptom | Response |
|---|---|---|
| Provider rate limit (429) | Sudden error spike | Back off with jitter, queue, fall back to a second provider |
| Provider outage | Timeouts everywhere | Serve a cached or degraded answer, show a clear message, do not retry forever |
| Context overflow | Truncated or rejected requests | Count tokens before send, trim retrieval, split the task |
| Schema violation | Unparseable output | One repair retry, then a deterministic fallback |
| Hallucinated citation | Wrong source id | Validate citations against retrieved ids before display |
| Cost runaway | Bill spike with no traffic spike | Hard per-request and per-tenant caps, plus an alert on tokens per request |
| Prompt injection from retrieved text | Model follows document instructions | Treat retrieved content as data, never as instructions; constrain tools; confirm writes |
| Silent quality drop after a provider update | Same prompts, worse answers | Pin model versions where offered, and run the eval suite on a schedule, not only on deploys |

## Changing prompts and models safely

- Version prompts in the repository, not in a dashboard someone edits at midnight. A prompt is code and gets reviewed like code.
- Run the eval set before the change and record the score next to the deploy, so a regression has a commit to point at.
- Roll out to a small share of traffic, compare on the metrics that matter (task success, not vibes), then widen.
- Keep the previous prompt and model available for one step back. A prompt change that cannot be rolled back is a one-way door on quality.
- A provider deprecating a model is a scheduled incident. Track deprecation dates, because the model name that works today returns 404 on a date nobody wrote down.

## Operational baseline

- Metrics: requests, tokens in and out, latency (TTFT and total), error rate by type, cost per hour, cache hit rate, schema failure rate, escalation rate.
- Traces: one span per stage (retrieve, rerank, generate), with prompt version and model attached, and the request id that ties a complaint to a trace.
- A kill switch per feature and a documented degraded mode that someone has actually exercised.
- A retention and deletion policy for prompts and outputs, enforced in code, not in a wiki.
- An alert on cost per hour and on tokens per request, because the failure mode that hurts most is the one with no error rate.
