---
name: devops
description: >-
  Expert guidance for shipping and operating services: CI/CD pipeline design, build caching and test
  sharding, artifact promotion across environments, deploy and rollback strategies, containers and
  Kubernetes, infrastructure as code, secrets, observability, on-call and cost. Use when setting up or
  fixing a pipeline, containerising a service, deploying to cloud or Kubernetes, or making a system
  operable.
  Do NOT use for application code and API design (backend), the service's own test strategy (testing-qa), or interface design (web-design).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: [backend]
---

# DevOps

The job is a boring deploy and a fast, honest recovery. Everything here serves those two.

## Workflow

1. **Make the pipeline the only path to production.** If a human can deploy from a laptop, the pipeline is decoration. One command, same steps locally and in CI.
2. **Build once, promote the artifact** (`references/ci-cd-pipeline.md`). The image or bundle that passed tests is the one that reaches production; rebuilding between stages invalidates every test you ran.
3. **Make the deploy reversible before making it fast.** Know the rollback command, and whether the migration allows it.
4. **Containerise deliberately** (`references/containers-and-kubernetes.md`): small image, non-root, health checks, resource requests and limits, graceful shutdown.
5. **Instrument the four signals** (latency, traffic, errors, saturation) and alert on symptoms users feel, not on CPU.
6. **Run it like an on-call team** (`references/incident-and-oncall.md`): SLOs, error budgets, alerts that mean something, incident roles, blameless reviews.
7. **Practise the failure.** Run a rollback in staging, kill a pod, exhaust a connection pool. An untested runbook is a guess.

## Deploy strategies

| Strategy | How | Use when | Cost |
|---|---|---|---|
| Rolling | Replace instances gradually | Stateless services, compatible schema | Two versions run at once |
| Blue/green | Full second environment, switch traffic | Instant rollback matters, state can be shared | Double capacity during deploy |
| Canary | Route a small % to the new version | You can measure success per cohort | Needs traffic splitting and good metrics |
| Feature flag | Deploy dark, enable by flag | Decoupling release from deploy | Flag debt if not cleaned up |

The schema is the hard part. The migration sequence itself is owned by the `backend` skill (`skills/backend/references/database-at-scale.md`); from the deploy side the only rule you add is that no migration ships unless the previous binary can run against the new schema.

## Operability defaults

- **Every service has** a health endpoint that means "can serve traffic", a metrics endpoint, structured logs with a request id, and a dashboard someone has actually looked at.
- **Every deploy has** an owner, a version marker visible in the running process, and a rollback that does not require a database restore.
- **Every alert has** a runbook link, a threshold with a reason, and a human who knows what to do. Alerts without action are noise that trains people to ignore alerts.
- **Secrets** live in a secret manager and reach the process at runtime. Never in the image, the repo, or a build log.
- **Config** is environment-specific and versioned; code is not.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Rebuild the image per environment | The tested artifact is not the deployed one | Never for the same commit |
| `latest` tag in production | You cannot say what is running | Never in production |
| Migrate and deploy in one step | The old binary cannot run against the new schema | The migration is additive and the old code ignores it |
| Alert on CPU and memory | Users feel latency and errors, not CPU | Capacity planning dashboards, not pages |
| Long-lived CI secrets readable by every job | A fork PR or a compromised action reads them | A scoped, short-lived token minted per job |
| Rollback by restoring a backup | Slow, lossy, and it loses the writes since the backup | Data corruption with no other recovery |
| A runbook nobody has executed | It is a guess with formatting | Never; practise it in staging first |

## Anti-patterns to flag## Anti-patterns to flag

- Tests that only run after merge, or a deploy that skips them with a flag nobody audits.
- `latest` tags in production, or an image built separately for each environment.
- Migrations that lock a large table during business hours.
- Alerts on CPU and memory only, with nothing on error rate or latency.
- A runbook that has never been executed.
- Secrets in CI variables that every job can read, including jobs that only run tests on forks.
- A rollback plan that depends on a person who is asleep.

## Done means

- A change goes from merge to production without a manual step, and back out with one command.
- Pipeline time under about ten minutes for the common path, with caching and sharding, because slow pipelines get bypassed.
- The on-call engineer can answer "what changed?" and "is it healthy?" in under a minute.
- Cost per environment is visible, and someone owns it.
