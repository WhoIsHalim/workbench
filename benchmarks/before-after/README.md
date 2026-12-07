# Before / after

The repo's claim is that these skills change what an agent produces. This directory measures that instead of asserting it.

Each case is one benign engineering task answered twice:

- `baseline/` is the answer a competent engineer writes from the common defaults.
- `with-skill/` is the same task answered under the skill named in the case's `task.md`.
- `checks.py` encodes the rules the skill states, one function per rule, returning `True` when the defect is present.

```bash
python3 benchmarks/before-after/run.py
```

The output is a table of which checks fire on which answer, written to `results/latest.md`. Exit code is 1 if a with-skill answer still trips a check, so the same command can gate a pull request.

## Cases

| Case | Skill | What the baseline does wrong |
|---|---|---|
| case-01-playwright-flake | testing-qa | sleeps instead of waiting, locates by CSS class, shares state between tests, drives the third-party payment form, keeps no trace |
| case-02-mcp-server | backend | vague tool names, no field descriptions, a closed set typed as a free string, raw throws, a list tool with no cursor, no annotations, no per-call auth, no timeouts |
| case-03-social-plan | social-media | one asset for three platforms, a hook that teases, a figure with no source, engagement bait, no first frame |
| case-04-video-delivery | video-editing | one export for every placement, thin light captions, music to fix pacing, no safe-area check |
| case-05-code-review | code-review | approves a diff that changes an auth path, style nits as blockers, no test for the new branch, no rollback note |
| case-06-content-script | content-creation | buries the point, hedges an unverified number, three calls to action, a title that does not match the body |
| case-07-oncall-plan | devops | an uptime target with no window, alerts on CPU and memory, root-cause hunting before rollback, actions nobody owns, no runbook |
| case-08-secure-review | cybersecurity | validates input and adds helmet, but checks no object ownership, trusts the amount from the body, logs the request body, no idempotency on the charge |
| case-09-llm-serving | data-ai | no output cap, no tenant quota, every prompt kept forever, retry with no backoff, no cost metric, no eval gate |
| case-10-web-design | web-design | endorses a desktop hamburger, entrance motion on every section, a display font for body copy, dark mode by inversion, an autoplaying carousel, no contrast or Core Web Vitals budget |
| case-11-mobile-release | mobile | ships to 100% on day one, asks for permissions at first launch, pushes every fix over the air with no runtime pinning, reads the store reviews for crashes, ships an API key |

## What this does and does not show

It shows the specific defects the guidance prevents, and gives anyone a way to check the claim in one command. The checks are heuristics that encode the skill's own rules, so they measure conformance to those rules, not general code quality.

Both answers in each case were written by me: the baseline deliberately using the common defaults, the other following the skill. They are not two model runs, and this is not a benchmark of model quality. If you want that comparison, put your own model's output in `baseline/` or `with-skill/` and rerun: the harness scores whatever files are there. That is the honest way to use it, and it is why the artifacts are plain files rather than transcripts.

## Adding a case

1. `case-NN-name/task.md` states the task and names the skill.
2. `baseline/` and `with-skill/` hold the two answers, any language.
3. `checks.py` exposes `CHECKS = [(id, description, fn)]`, where `fn(text)` returns `True` when the defect is present.

Keep every check tied to a sentence in the skill. A check the skill does not state is an opinion, and opinions belong in a review, not here.
