# Task: an on-call and incident plan for a payments API

A team of five runs a payments API and is setting up on-call. Both plans below answer that task.
`baseline/` is the plan from the common defaults: a percentage uptime target with no window, alerts
on CPU and memory, an incident process that starts with finding the root cause, and a retrospective
that lists actions nobody owns. `with-skill/` is the same plan under `skills/devops`, following
`references/incident-and-oncall.md`. `checks.py` encodes the rules that reference states.
