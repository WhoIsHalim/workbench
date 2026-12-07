# Offline and sync

A mobile app is offline-first by default whether you planned it or not: the network drops in a lift, on a train, in a basement. The design question is what the user sees in that moment, and what happens to the edit they made.

## Contents

1. The four states every screen has
2. Local store choice
3. The sync queue
4. Conflicts, and the three policies
5. Idempotency and resumption
6. What to show while syncing
7. The wrong defaults, in one table
8. Test plan

## 1. The four states every screen has

| State | What the user must see | What breaks without it |
|---|---|---|
| Loading | A skeleton in the shape of the content | A blank screen reads as broken |
| Empty | Why it is empty and the action that fills it | An empty list reads as a bug |
| Error | What failed and a retry that works | A spinner that never resolves |
| Offline | The last known data, marked as such, with the time | Stale data presented as live |

Marking staleness is the part teams skip. A timestamp ("last updated 14:02") costs one line and prevents the support ticket that says "the app is showing the wrong price".

## 2. Local store choice

| Need | Store | Watch out |
|---|---|---|
| Key-value settings, tokens, flags | Platform secure storage / preferences | Never tokens in plain preferences |
| Structured records with queries | SQLite (expo-sqlite, op-sqlite, WatermelonDB) | Migrations on app update, not just on install |
| Large media | File system with a metadata row | Orphaned files after a failed write |
| Simple document cache | JSON files with a version field | Concurrent writes corrupt the file |

The rule that saves a rewrite: the local store is a cache with a schema version, not a mirror of your server. Version it from day one, because a shipped app cannot be migrated by a deploy.

## 3. The sync queue

A mutation is a record: id, entity, operation, payload, attempt count, created_at, and a client-generated idempotency key.

1. Write the mutation to the queue **before** the request, in the same transaction as the local change, or a crash loses the edit it was protecting.
2. Process in order per entity, in parallel across entities.
3. On success, delete the mutation and reconcile the server's version into the local store.
4. On a retryable failure (network, 5xx, 429), back off and keep the mutation.
5. On a permanent failure (400, 409, 403), stop and surface it. Never drop it silently.

## 4. Conflicts, and the three policies

| Policy | Use when | Cost |
|---|---|---|
| Server wins | The server is authoritative (inventory, prices) | The user's edit disappears; say so before it happens |
| Client wins | The user's draft is the point (notes, messages) | Overwrites another device's change |
| Merge or ask | Both sides hold real work (documents, records) | Needs field-level merge or a UI that asks |

Whatever you pick, decide it per entity, write it down, and make the losing case visible. "Last write wins" is a policy, not an absence of one, and it silently discards data.

## 5. Idempotency and resumption

- Generate the idempotency key on the client, per mutation, before the first attempt. A retry after a timeout is the same mutation, not a new one.
- The server stores the key with the result and returns the same result on replay.
- The queue survives app restart: persist it, and resume on launch and on connectivity change.
- Cap the queue and the age of a mutation. An edit from three weeks ago applied now is usually worse than a conflict.

## 6. What to show while syncing

- Per-item state, not one global spinner: a row that says "sending" beats a banner that says "syncing".
- A count of pending items somewhere reachable, so a stuck queue is visible before the user complains.
- Retry is a button, not a hope. A failed mutation stays visible until it is resolved.

## 7. The wrong defaults, in one table

| Default | Why it is wrong | When it is right |
|---|---|---|
| Fetch on every screen mount | Re-fetches, flickers, burns battery | A screen that must show live data and is rarely revisited |
| Last write wins everywhere | Silently discards the other device's edit | Inventory and prices, where the server is authoritative |
| Queue in memory only | A crash loses the edit the queue existed to protect | Never |
| Retry forever with no cap | A permanent failure becomes an infinite loop and a battery drain | Never; cap attempts and surface the failure |
| Optimistic UI with no pending state | The user believes the write landed | Never for writes the user cares about |
| Sync on app foreground only | The queue stalls until the user reopens the app | A background task is impossible on the platform |

## 8. Test plan

- Airplane mode on, edit, kill the app, reopen, restore network: the edit lands once.
- Two devices edit the same record offline: the policy you chose is what happens, and the loser sees why.
- A 400 on sync: the mutation is kept and surfaced, not dropped.
- A slow network: the pending state is visible and the UI stays usable.
- Server returns a newer version: the local store reconciles without a duplicate row.
