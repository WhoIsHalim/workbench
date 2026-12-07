---
name: data-ai
description: >-
  Expert guidance for building LLM and ML features in a product: choosing between prompting, retrieval
  and fine-tuning, RAG architecture with hybrid search and reranking, evaluation harnesses and
  regression gates, cost and latency budgets, caching, streaming, guardrails and data privacy. Use
  when adding an AI feature, improving answer quality, or reviewing an LLM application.
  Do NOT use for dashboards and BI over warehouse data, application code and data models (backend), or social content writing (content-creation).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: [backend]
---

# Data and AI features

Most AI features fail for boring reasons: the retrieval was wrong, nobody measured quality, or the cost per user was never calculated. Fix those first; model choice is the last variable, not the first.

## Workflow

1. **Write the task as a contract:** input, expected output, what "good" means, and the cost per call you can afford. If you cannot state the failure mode in one sentence, the feature is not ready.
2. **Try the cheapest approach that could work**, in this order: prompt with better context, then retrieval, then fine-tuning, then a custom model.
3. **Build the evaluation set before the feature** (`references/llm-evaluation-and-cost.md`): 50-200 real examples with expected outcomes, including the nasty ones. No eval, no iteration; you will otherwise ship regressions you cannot see.
4. **Get retrieval right before touching the prompt** (`references/rag-and-retrieval.md`). A perfect prompt over the wrong chunks produces confident nonsense.
5. **Budget latency and cost per request**, then enforce it: token caps, model tiering, caching, streaming, and a hard stop.
6. **Serve it properly** (`references/production-serving.md`): throughput and batching, isolation and quotas, caching, the failure modes and what to do about each.
7. **Guard the edges:** input validation, output schema validation, permission checks on retrieved data, and a fallback when the model fails.

## Approach decision

| Need | Approach | Note |
|---|---|---|
| Answer from your own documents | RAG | Cheaper and fresher than fine-tuning; retrieval quality is the whole game |
| Fixed behaviour, style, format, or a narrow domain vocabulary | Fine-tune (or a small model with examples) | Needs 100s-1000s of examples and a held-out set |
| Structured output from messy input | Schema-constrained generation plus validation | Retry on schema failure, then fall back to a human path |
| Classification over a known label set | Small model or classic ML | Often beats an LLM on cost and latency |
| Agent that takes actions | Tool calling with allowlisted tools and confirmation for writes | Every tool is an attack surface; see the cybersecurity skill |

## Principles

- **Measure quality on a fixed set, every change.** A prompt edit is a code change and needs the same gate.
- **Ground claims in retrieved text, and cite it.** An uncited answer cannot be checked, and users stop trusting it after one wrong answer.
- **Put the model behind an interface.** Provider, model and prompt version are configuration; swapping them should not touch product code.
- **Cache what is stable.** System prompts, embeddings of unchanged documents, and identical requests. Caching is the largest cost lever after model choice.
- **Log the full request context** (prompt version, retrieved ids, model, tokens, latency) with a retention policy. Without it you cannot debug a bad answer.
- **Treat retrieved content as untrusted input.** A document can contain instructions; the model should never obey them. See prompt injection in the cybersecurity skill.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Upgrade the model first | Model choice is the last variable, not the first | Retrieval and the eval set are already good and the task is reasoning-bound |
| Fixed-size chunking | Splits tables, code and headings mid-thought | Uniform prose with no structure |
| Stuff the whole document in the prompt | Works until the corpus grows, then fails silently | One document per request, under the context budget |
| Fine-tune to add knowledge | Knowledge changes; weights do not | Style, format and a narrow vocabulary, with 100s-1000s of examples |
| Benchmark score as the quality signal | It measures a different task than yours | Orientation only, never as the gate |
| Log everything, keep it forever | Turns a privacy policy into a liability | Debug retention with a defined window and deletion |

## Anti-patterns to flag## Anti-patterns to flag

- No evaluation set, or one that only contains easy examples.
- Chunking by fixed character count with no overlap strategy and no metadata.
- Retrieval that ignores permissions, so one tenant's document leaks into another's answer.
- Unbounded context: stuffing the whole document into the prompt because it fits today.
- Retry loops with no cap, or a fallback that silently returns a worse answer without telling anyone.
- Storing user prompts and outputs without a retention or deletion policy.
- Treating a benchmark score as a substitute for the product's own eval.

## Done means

- An eval set with a pass rate, tracked per change, and a regression gate in CI.
- p50 and p95 latency, tokens per request, and cost per 1000 requests written down and monitored.
- Every answer that makes a factual claim cites a source, or the UI says it is unverified.
- A named fallback for model failure, rate limits and timeouts.
- A data flow diagram showing what leaves your system, where it is stored, and how it is deleted.

## Scripts

- `scripts/retrieval_eval.py`: recall@k, precision@k and MRR over a judged case set, with a failure exit below your threshold. Use it before blaming the model.
  `python3 scripts/retrieval_eval.py cases.json --k 10 --min-recall 0.85`
