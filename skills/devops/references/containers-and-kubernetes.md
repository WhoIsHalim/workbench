# Containers and Kubernetes

Clusters rarely fail because a YAML field was misspelled. They fail because a request was never set, a probe restarts a slow boot, or a shutdown kills requests mid-flight. Every section below names the default that looks reasonable and the condition that makes it wrong.

## The Dockerfile

```dockerfile
# build stage
FROM node:22-alpine@sha256:<digest> AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

# runtime stage
FROM node:22-alpine@sha256:<digest>
ENV NODE_ENV=production
WORKDIR /app
RUN addgroup -S app && adduser -S app -G app
COPY --from=build --chown=app:app /app/node_modules ./node_modules
COPY --from=build --chown=app:app /app/dist ./dist
USER app
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1:3000/healthz || exit 1
CMD ["node", "dist/server.js"]
```

| Default | Why it is wrong | When it is right |
|---|---|---|
| One stage, build tools in the final image | Ships a compiler and the source to production, and the image triples | A throwaway image that never leaves a laptop |
| `FROM node:22` (no digest) | The base moves under you, so two builds of one commit differ | Local development only |
| `COPY . .` before `npm ci` | Every source edit invalidates the dependency layer, so each build reinstalls | Never, and it is the most common slow CI cause |
| `CMD node server.js` (shell form) | Node runs as a child of `/bin/sh`, so SIGTERM never reaches it and the shutdown waits for the kill | A script that must expand a variable, and then `exec` inside it |
| A healthcheck that curls the app | A dependency being down marks a healthy container unhealthy | The check tests only the process itself |

`.dockerignore` for `.git`, `node_modules`, tests, and `.env` files. One process per container, logs to stdout, and no writable layer for anything that matters.

## Image supply chain

- Pin by digest in production, not by tag. Tags are mutable and `latest` is a promise nobody keeps.
- Scan the image in the pipeline (Trivy, Grype) and fail on high severity with a documented exception list.
- Non-root user, read-only root filesystem (`readOnlyRootFilesystem: true`), and no `privileged`, no `hostPath`.
- Generate an SBOM at build time and store it next to the image reference.
- Rebuild on a schedule even with no code change, because the base image and the OS packages keep moving.

## Requests and limits

The wrong default is to leave requests off because the scheduler "seems to figure it out". Without a request the scheduler cannot place pods by capacity, and the pod is first to be evicted under pressure.

- **Memory request** = measured p95 working set. **Memory limit** = about 1.2 times the request, not 10 times it. A limit far above the request means the container can grow past what was planned and then get OOMKilled at a size nobody sized for.
- **CPU request** = average usage. Omit the CPU limit on latency-sensitive services: a CPU limit is a hard throttle at the quota, and throttling adds latency spikes to a service that had spare cores on the node.
- Set a CPU limit when you need a guaranteed ceiling for a noisy neighbour or a batch job that would otherwise eat the node.
- Start from real numbers. `kubectl top pod` for a week, or a load test. Guessing produces requests that are 4x too high and a cluster that costs 4x too much.

## Probes

| Probe | Question it answers | Fails when | Timings that work |
|---|---|---|---|
| Startup | Has the process finished booting? | Slow start (JIT warmup, migrations, cache load) | `failureThreshold` x `periodSeconds` above the p99 boot time |
| Readiness | Should this pod get traffic now? | A dependency is down, or the app is draining | Short period, low threshold |
| Liveness | Is this process wedged? | Only a deadlock or an unrecoverable state | `initialDelaySeconds` above p99 boot, high `failureThreshold` |

The wrong default is one probe used for all three, usually a liveness probe that points at the same endpoint as readiness. Then a database blip restarts every pod in the deployment, in sequence, while the database is still down. Liveness must test the process, never its dependencies. If the app has no state that wedges, omit liveness entirely.

## Shutdown without dropping requests

The sequence matters more than the setting:

1. Pod is marked terminating and removed from the Service endpoints.
2. `preStop` hook runs (a `sleep 5` to 10, or a drain call).
3. `SIGTERM` reaches PID 1, which must be your process (exec form, or `tini`).
4. The app stops accepting connections, finishes in-flight requests, exits.
5. `terminationGracePeriodSeconds` expires and SIGKILL ends anything left.

Set `terminationGracePeriodSeconds` above `preStop` plus your longest request. The wrong default is the 30 second default with a request that can take 45. Load balancers and ingress controllers keep sending to a pod for a few seconds after it is marked, which is what the `preStop` sleep covers.

## Rollouts and disruption

- `maxUnavailable: 0` and `maxSurge: 1` for a rolling update that keeps capacity flat.
- `minReadySeconds` so a pod must stay ready before the rollout continues; without it a crash-on-start pod counts as healthy.
- `progressDeadlineSeconds` so a stuck rollout fails loudly instead of sitting there.
- A PodDisruptionBudget (`minAvailable: 1` or `maxUnavailable: 1`) so a node drain cannot take the last replica.
- At least two replicas across zones. One replica plus a rolling update equals downtime, and one replica with a PDB blocks every drain.
- `kubectl rollout undo` only works while the previous ReplicaSet exists. Keep `revisionHistoryLimit` above zero, and know that an undo of a schema migration is not a code rollback.

## Autoscaling

- HPA on CPU is the wrong default for anything IO-bound: a service waiting on a database shows low CPU while its latency climbs. Scale on a signal closer to load, a requests-per-second or queue-depth metric exposed by your app.
- Pods take 30 to 90 seconds to become useful, so an HPA reacting to a one-minute spike scales after the spike. Keep headroom for the ramp, or scale on a leading indicator.
- Cluster autoscaler adds nodes after the HPA asks for pods, so a scale-up is two waits. Provision a buffer or use a faster node pool for latency-critical services.
- Scale to zero only for work that can tolerate a cold start; a first request that takes 40 seconds is a bad first impression.

## Config, secrets, state

- ConfigMaps for non-secret config; a change to a mounted ConfigMap does not restart pods, so annotate the deployment with a checksum and let the rollout do it.
- Secrets are base64, not encryption. Use an external secret manager (External Secrets Operator, Vault, SOPS with age) plus encryption at rest on etcd.
- Mount secrets as files where the app supports it, so they do not appear in `kubectl describe`, crash dumps, or child process environments.
- Persistent volumes: know the reclaim policy. `Delete` plus a StatefulSet removed by mistake is data loss. Test a restore, not just a backup.

## Network and isolation

- Default-deny NetworkPolicy per namespace, then allow what is needed. Without it every pod can reach every pod, including the database.
- Egress rules too: an SSRF or a compromised dependency reaches the metadata endpoint unless egress is restricted.
- Namespace per environment with ResourceQuota and LimitRange, so a runaway job cannot starve production.

## The debugging loop

Run these in order. Each answers a different question, and skipping to the logs is why people debug the same pod twice.

```bash
kubectl get pods -o wide            # state, restarts, node, age
kubectl describe pod <name>         # events, Last State (OOMKilled?), probes, limits
kubectl logs <name> --previous      # the run that died, not the restarted one
kubectl get events --sort-by=.lastTimestamp
kubectl exec -it <name> -- sh       # is DNS working? is the env what you think?
kubectl port-forward <name> 8080:3000
```

| Symptom | Usual cause |
|---|---|
| `CrashLoopBackOff` | App exits on start: missing env, failed migration, bad config. `describe` shows the exit code and Last State |
| `OOMKilled` (exit 137) | Memory limit below the real working set, or a leak |
| `ImagePullBackOff` | Wrong tag, private registry without `imagePullSecrets`, or a digest that was never pushed |
| `Pending` | No node fits the request, taints, or an unbound PVC |
| `Evicted` | Node under memory pressure because requests were never set |
| 502 right after a deploy | Readiness too permissive, or shutdown that drops in-flight requests |

## Cost

Over-requested memory is the largest avoidable cloud bill in most clusters. Right-size from measured usage, keep a namespace cost breakdown by label, delete idle preview environments automatically, and treat a service with no owner as a candidate for deletion.
