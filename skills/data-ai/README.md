# Data and AI features skill card

Building an LLM or ML feature that holds up: retrieval that finds the right thing, a measurement that catches regressions, and a cost per user that was calculated before launch.

## When to use

- Adding an AI feature, or improving answer quality on an existing one.
- Choosing between prompting, retrieval and fine-tuning.
- Building an evaluation set and a regression gate.
- Cost, latency, caching, streaming and guardrails.

## When not to use

- Dashboards and BI over warehouse data.
- Application code, schema and APIs: `backend`.
- Writing the user-facing content: `content-creation`.

## Inputs you need

The task and what a wrong answer costs, real example inputs, the documents or data the answer must come from, the latency budget, the per-request budget, and who reviews quality.

## Outputs to expect

An architecture decision with the reason (retrieval, prompting or fine-tuning), a retrieval design, an evaluation set with a scoring rubric and a baseline, a cost and latency estimate per request, and the guardrails.

## Files in this skill

| File | Use it for |
|---|---|
| `references/rag-and-retrieval.md` | Chunking, hybrid search, reranking, citation |
| `references/llm-evaluation-and-cost.md` | Eval sets, rubrics, regression gates, token and cost math |
| `references/production-serving.md` | Serving path and cost arithmetic, caching, structured output, quotas, failure modes, prompt versioning, privacy |

## Limits

No quality claim without a measured baseline. Model names, prices and context limits change monthly; they carry a date in `CLAIMS.md`. Evaluation with a judge model needs its agreement with human labels measured before you trust it.

## Right and wrong

**Wrong:** "Switch to a bigger model, the answers are bad."
**Why:** if retrieval misses the source document, a bigger model answers more confidently from nothing.
**Right:** "Retrieval recall@10 is 0.62 on our eval set; the failures are tables split across chunks. Fix chunking first, then re-measure before touching the model."

**Wrong:** shipping with an eval of five hand-picked examples.
**Why:** it measures nothing you will not see again.
**Right:** 100+ cases sampled from real usage, including the failures, a rubric, and a gate in CI that blocks a drop over the threshold.

## Verification

- Run the eval set before and after a change; the delta is the claim.
- Log per-request token cost and p95 latency in production from day one.
- A refusal and a prompt-injection case in the eval set from the start.
