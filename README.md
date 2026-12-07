# Workbench

A curated library of skills for AI coding and writing agents. Each skill is a folder with a `SKILL.md` (instructions an agent loads when the task matches) plus reference files with checklists and examples.

The skills are written from scratch. Each one combines what several public sources agree on, adds what a single source leaves out (for example, performance and search basics next to visual design), and cross-checks the facts against their sources. Where a skill was written from practice without re-reading the source that day, [CREDITS.md](CREDITS.md) says so.

## Proof, not a claim

[`benchmarks/before-after`](benchmarks/before-after) answers eleven benign tasks twice, one per skill: once from the common defaults, once under the skill. Each check encodes a rule the skill states, and the same command gates CI.

| Case | Baseline | With the skill |
|---|---|---|
| A flaky Playwright checkout test (testing-qa) | 8 of 8 checks fire | 0 of 8 |
| An MCP server over an orders API (backend) | 10 of 10 checks fire | 0 of 10 |
| A week of posts for one account (social-media) | 4 of 7 checks fire | 0 of 7 |
| One edit delivered to three placements (video-editing) | 7 of 7 checks fire | 0 of 7 |
| A 40-line diff adding invoice routes (code-review) | 7 of 7 checks fire | 0 of 7 |
| A 30-second script about a support metric (content-creation) | 4 of 6 checks fire | 0 of 6 |
| An on-call and incident plan for a payments API (devops) | 7 of 7 checks fire | 0 of 7 |
| A security review of a checkout route (cybersecurity) | 6 of 7 checks fire | 0 of 7 |
| A production plan for an LLM support feature (data-ai) | 7 of 7 checks fire | 0 of 7 |
| A landing page plan to review (web-design) | 8 of 8 checks fire | 0 of 8 |
| A release plan for a React Native app (mobile) | 7 of 7 checks fire | 0 of 7 |

```bash
python3 benchmarks/before-after/run.py
```

Both answers were written by the author, not two model runs: it measures the defects the guidance prevents, and you can drop your own model's output into either folder and rerun.

## Install

In Claude Code, one line (2.1.275 or later):

```bash
/plugin install workbench --marketplace WhoIsHalim/workbench
```

Or the two-step form, which works on older builds:

```bash
/plugin marketplace add WhoIsHalim/workbench
/plugin install workbench@workbench
```

Both were run against this repository with Claude Code 2.1.337: the marketplace resolved from GitHub, the plugin installed and enabled, and `claude plugin details` lists all eleven skills at about 1,500 always-on tokens. `claude plugin validate . --strict` passes with nothing to report. Nothing here is listed in a public marketplace directory; the install reads this repository directly.

For other agents, point the agent at one skill folder rather than at the whole repo: eleven descriptions in context is noise. [INSTALL.md](INSTALL.md) has the entry point for Codex CLI, Cursor, Gemini CLI and anything else.

## Skills

| Skill | What it covers |
|---|---|
| [web-design](skills/web-design) | Library selection (components, animation), buttons and controls, motion and interaction patterns, responsive layout, accessibility, performance, SEO integration |
| [backend](skills/backend) | API design and logic, database design at scale (indexing, migrations, caching, partitioning), auth, reliability, MCP servers |
| [content-creation](skills/content-creation) | Retention scripting, sourcing and fact logs, voice and dialect, platform mechanics, measurement |
| [code-review](skills/code-review) | Approval standard, risk-based depth, large and AI-generated changes, comment craft, automation |
| [testing-qa](skills/testing-qa) | Test architecture, Playwright patterns, contract and performance testing, flaky triage, release gates |
| [cybersecurity](skills/cybersecurity) | OWASP Top 10:2025 playbook, pipeline security testing, incident response, cloud hardening, AI agent security |
| [mobile](skills/mobile) | Stack choice, React Native patterns, offline sync, store release and staged rollout, crash and startup budgets |
| [devops](skills/devops) | CI/CD pipelines, artifact promotion, deploy and rollback, containers and Kubernetes, observability, cost |
| [data-ai](skills/data-ai) | Prompt vs RAG vs fine-tune, hybrid retrieval and reranking, eval harness and regression gates, cost and latency |
| [video-editing](skills/video-editing) | Beat structure, cut rhythm, captions, audio levels, colour, export and per-platform deliverables |
| [social-media](skills/social-media) | Platform and format choice, hooks and captions, cadence, cross-posting, community, measurement |

## Examples

Every skill ships runnable code in [`examples/`](examples) so the guidance can be checked instead of believed: eleven skills, eleven folders, each with a README that says what to run first and what the example deliberately leaves out.

| Example | Runs with |
|---|---|
| [web-design](examples/web-design) | open `index.html` in a browser |
| [backend](examples/backend) | `python3 server.py` |
| [testing-qa](examples/testing-qa) | `python3 -m unittest` and `npx playwright test` |
| [code-review](examples/code-review) | `git diff \| python3 review-lint.py` |
| [cybersecurity](examples/cybersecurity) | `python3 secrets_scan.py .` |
| [content-creation](examples/content-creation) | `python3 script_timing.py script.txt` |
| [devops](examples/devops) | `docker build -t api:test .` and `kubectl apply --dry-run=server -f deployment.yaml` |
| [data-ai](examples/data-ai) | `python3 rag_eval.py corpus.json --k 3` |
| [mobile](examples/mobile) | `npx --yes -p typescript@5 tsc --noEmit --strict --jsx react-jsx FeedList.tsx syncQueue.ts` |
| [video-editing](examples/video-editing) | `./deliver.sh master.mp4 captions.srt out/` |
| [social-media](examples/social-media) | `python3 validate_plan.py plan.json` |

Six of the eleven run on the Python standard library alone: backend, code-review, content-creation, cybersecurity, data-ai, social-media. web-design needs a browser; testing-qa needs Playwright and Node for the spec; mobile needs TypeScript; devops needs Docker and kubectl; video-editing needs ffmpeg. The table above says which command each one runs.

## Library catalog

[`catalog/libraries.md`](catalog/libraries.md) maps each job in a category to the libraries that do it, with a "choose when" column. Backend, observability, front end, mobile, devops, data and AI, content and video.

## Roadmap

docs-writing, research, product-management, seo-marketing.

## Using a skill

Copy a skill folder into your agent's skills directory (for example `.claude/skills/` for Claude Code, or the equivalent for your tool), or point your agent at the folder. The `description` line in each `SKILL.md` tells the agent when to use it.

## Skill layout

```
skills/<name>/
  SKILL.md            instructions with name and description front matter
  references/         checklists, examples, longer detail
examples/<name>/      runnable code that shows the decisions in that skill
catalog/              library choices by job, across every category
```

## Contributing

Open an issue or pull request. Cite a source for any factual claim, write in your own words, and add the source to CREDITS.md.

## License

MIT. See [LICENSE](LICENSE).
