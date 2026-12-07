# Install

This repo is a set of skills, not an application. How you install it depends on which agent you use, and the skills themselves are plain markdown plus YAML frontmatter, so anything that can read a file can use them.

## Claude Code

Two commands, no clone, and updates arrive when the repo changes:

```bash
/plugin marketplace add WhoIsHalim/workbench
/plugin install workbench@workbench
```

The repo is laid out as a plugin: `skills/` at the root and a manifest at `.claude-plugin/plugin.json`, which is the standard layout Claude Code discovers.

```bash
claude --plugin-dir /path/to/workbench
```

Or copy the skill folder you need into your skills directory:

```bash
cp -r skills/backend ~/.claude/skills/
```

Verified on 2026-12-07 with Claude Code 2.1.337, against this repository:

- `claude plugin marketplace add WhoIsHalim/workbench` resolved the repo from GitHub and registered the marketplace.
- `claude plugin install workbench@workbench` installed and enabled the plugin, and `claude plugin details` lists eleven skills, with about 1,500 always-on tokens.
- The single-line form `claude plugin install workbench --marketplace WhoIsHalim/workbench` installed it as well.
- `claude plugin validate . --strict` passes with nothing to report. Two earlier warnings (no marketplace description, no plugin icon) were fixed rather than tolerated.

Not verified: a listing in a public marketplace directory. This repo is not submitted to one, so the commands above read the GitHub repository directly.

## Other agents

There is no manifest to install for agents that read a repository instruction file. Point the agent at one skill:

| Agent | Entry point |
|---|---|
| Codex CLI | Reference the skill folder from `AGENTS.md` |
| Cursor | Reference it from a project rule |
| Gemini CLI | Reference it from `GEMINI.md` |
| Anything else | Give it `skills/<name>/SKILL.md` and let it open `references/` on demand |

Point the agent at one skill, not at the repository. Eleven skills in context is noise; the descriptions exist so the agent picks the one that matches.

## What to install

- One skill for one task: `skills/<name>/SKILL.md` plus its `references/`.
- A workflow across skills: `PLAYBOOK-launch-feature.md`, which names the skills in order.
- The whole repo only if you are contributing: then run the checks first.

## Checks after installing

```bash
python3 scripts/check_skills.py --strict-duplicates
python3 scripts/check_claims.py
python3 evals/run.py
```

These read the tree, not the network, and fail loudly. If they fail after your copy, something was lost in the copy.
