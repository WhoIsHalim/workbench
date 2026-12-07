# CI/CD pipeline

The pipeline is the only path to production, or it is decoration. Everything below serves a boring deploy and a fast, honest recovery.

## Contents

1. Shape of the pipeline
2. Build caching and test sharding
3. Artifact promotion
4. Gates that earn their place
5. Secrets in CI
6. Time budgets
7. The wrong defaults, in one table

## 1. Shape of the pipeline

| Stage | Runs on | Fails the pipeline |
|---|---|---|
| Lint, format, type check | Every push | Yes, in seconds |
| Unit tests | Every push | Yes |
| Build the artifact | Every push to a branch that can deploy | Yes |
| Integration tests | Every push, against real dependencies | Yes |
| Security and dependency scan | Every push, blocking on new high findings | Yes |
| Deploy to staging, smoke test | Merge to main | Yes |
| Deploy to production | Tag or manual approval | Yes, with automatic rollback |

One command runs the same steps locally. If a developer cannot reproduce a failure without pushing, the pipeline is a slot machine.

## 2. Build caching and test sharding

- Cache dependency downloads keyed on the lockfile hash, and build outputs keyed on the source hash. A cache keyed on the branch is a cache that never hits.
- Shard tests by measured duration, not by file count, or one shard becomes the critical path.
- Run the slow suite in parallel with the fast one and fail fast on the fast one.
- Never cache anything that contains a secret or an environment-specific value.

## 3. Artifact promotion

Build once. The image or bundle that passed the tests is the one that reaches production, promoted by reference (digest), not rebuilt per environment.

| Promotion | Correct | Wrong |
|---|---|---|
| Staging to production | Same digest, different config | Rebuild from the same commit |
| Config | Environment variables and a secret manager | A build per environment |
| Rollback | Re-deploy the previous digest | Rebuild the previous commit |

Rebuilding between stages invalidates every test you ran, because the artifact you tested is not the artifact you shipped.

## 4. Gates that earn their place

| Gate | Keep it if | Drop it if |
|---|---|---|
| Required review | The change is risky or public-facing | It is a bot bump with a green build |
| Coverage on changed lines | It catches untested branches | It is a global percentage |
| Security scan | It blocks on new high findings | It reports a thousand old ones and everyone ignores it |
| Performance budget | The product is latency-sensitive | Nobody looks at the number |
| Manual approval for production | Regulated or high-blast-radius deploys | It is clicked without reading, which is worse than none |

## 5. Secrets in CI

- Secret store, injected at runtime, scoped per environment, never in the repo or the image.
- Fork pull requests get no secrets. A workflow that runs untrusted code with secrets is a credential exfiltration path.
- Short-lived tokens minted per job beat long-lived keys.
- Rotate on a schedule and after any suspected exposure, and check the logs before assuming a key was unused.

## 6. Time budgets

- Common path under about ten minutes, because slow pipelines get bypassed.
- A pipeline that takes an hour is a pipeline whose failures are investigated the next day.
- Publish the duration per stage; the stage that grows quietly is the one to fix.

## 7. The wrong defaults, in one table

| Default | Why it is wrong | When it is right |
|---|---|---|
| Rebuild per environment | The tested artifact is not the shipped one | Never |
| Cache keyed on branch | Never hits, so it only adds complexity | A long-lived branch with its own dependency set |
| Run everything on every push | Slow feedback, so people push and walk away | A monorepo with path filters you have not set up yet |
| Secrets available to all jobs | Any job, action or fork can read them | Never |
| Auto-deploy every green build | No human judgement on risk | A small team with excellent rollback and monitoring |
| Skip tests on the release branch | The release is the least tested code | Never |
