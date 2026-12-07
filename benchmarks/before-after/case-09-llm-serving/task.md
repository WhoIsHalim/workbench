# Task: a production plan for an LLM support-answer feature

Support wants an answer drafted from the help centre for every incoming ticket. Both plans below
answer that task. `baseline/` is the plan from the common defaults: one big model for every request,
an exact-match cache, every prompt logged forever, retry until it works, and a manual read of the
answers in the first week. `with-skill/` is the same feature under `skills/data-ai`, following
`references/production-serving.md`. `checks.py` encodes the rules that reference states.
