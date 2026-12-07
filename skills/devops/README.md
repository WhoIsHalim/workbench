# DevOps skill card

Getting a change from a merge to production safely, and knowing within minutes when it is not.

## When to use

- Pipeline design, build caching, test sharding, artifact promotion.
- Deploy and rollback strategy, containers, Kubernetes.
- Infrastructure as code, secrets, observability, on-call, cost.

## When not to use

- Application code, API design and migrations: `backend`.
- Test strategy inside the service: `testing-qa`.
- Interface work: `web-design`.

## Inputs you need

How the service runs today, its deploy cadence, the environments, the database migration process, the SLO, who is on call, and the cloud bill.

## Outputs to expect

A pipeline with explicit stages and gates, a deploy strategy with a tested rollback, container and resource limits that match measured usage, alerts tied to the SLO, and a runbook for the first response.

## Files in this skill

| File | Use it for |
|---|---|
| `references/ci-cd-pipeline.md` | Stages, caching, sharding, promotion, rollback |
| `references/containers-and-kubernetes.md` | Image supply chain, probes, requests and limits, shutdown order, autoscaling, debugging loop |
| `references/incident-and-oncall.md` | SLO arithmetic, burn-rate alerts, severity tests, roles, comms, runbooks, postmortems, on-call health |

## Limits

Cloud pricing and Kubernetes defaults move; anything numeric here is dated in `CLAIMS.md`. Cluster-specific advice needs the actual manifests. Rollback is only real once it has been executed in a staging environment.

## Right and wrong

**Wrong:** "Add a liveness probe that hits `/health` which checks the database."
**Why:** a database blip restarts every pod at once and turns a slowdown into an outage.
**Right:** "Liveness checks only the process; readiness checks the database and dependency health, so pods leave rotation without being killed."

**Wrong:** "Deploy with `kubectl set image`, it is faster."
**Why:** no history, no rollback, no diff, and nobody knows what is running.
**Right:** every change through the pipeline with an immutable tag, so rollback is a redeploy of the previous tag.

## Verification

- Run the rollback in staging and time it.
- Kill a pod under load and confirm no user-visible errors.
- Confirm an alert fires for the failure you care about, and that it reaches a person.
