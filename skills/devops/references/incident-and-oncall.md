# Incidents, SLOs and on-call

Reliability is a budget you spend, not a state you reach. The job is to notice fast, decide with authority, and learn without blame.

## SLOs and error budgets

- Pick the user-visible signal: availability (successful requests / total), latency (share under a threshold), freshness (data age), or correctness.
- Write it as a target over a window: "99.9% of requests succeed over 28 days". Do the arithmetic once so the argument has numbers:

| Target | Budget over 30 days | Budget over 7 days |
|---|---|---|
| 99% | 7 h 12 m | 1 h 41 m |
| 99.5% | 3 h 36 m | 50 m |
| 99.9% | 43 m 12 s | 10 m 5 s |
| 99.95% | 21 m 36 s | 5 m 2 s |
| 99.99% | 4 m 19 s | 1 m |

- Measure at the edge (load balancer, gateway) where the user's experience happens, not inside one service. A service can be green while the edge returns 502s.
- Define what counts as a bad event before the incident, not during it. "Is this an outage?" argued at 3 AM with no definition is how an incident gets declared 40 minutes late.
- The error budget drives the argument: while budget remains, ship features; when it is exhausted, reliability work takes priority. That conversation is the point of the SLO. The wrong default is to keep the SLO in a dashboard nobody reads and argue about reliability from feeling.

## Alerting on burn rate

Alert on how fast the budget is being spent, not on how bad a single metric looks. Two windows catch most of what matters:

| Alert | Condition | Meaning |
|---|---|---|
| Fast burn | 14.4x burn over 1 hour (2% of a 30-day budget) | Page now; this exhausts the month in about two days |
| Slow burn | 6x burn over 6 hours (5% of the budget) | Page or ticket; this is a persistent leak |
| Ticket | 1x to 3x burn over 3 days | It is eating the budget, nobody is watching |

| Alert on | Not on |
|---|---|
| Burn rate against the SLO | Raw CPU or memory |
| Error rate above threshold for 5+ minutes | A single failed request |
| p99 latency above the user-facing budget | Average latency |
| Queue depth growing for 15+ minutes | Queue depth at an instant |
| Certificate or credential expiry within 14 days | Nothing until it breaks |

Every alert needs: what it means, a link to the runbook, the dashboard, and the owner. An alert that fires without a human action within a week is deleted or fixed. Track pages per shift; a rising page count with flat traffic is a monitoring defect, not diligence.

## Severity, decided in advance

| Level | Test | Response |
|---|---|---|
| SEV1 | Most users cannot use the product, or data is being lost or exposed | Page immediately, incident channel, status page, executive informed |
| SEV2 | A core flow is degraded or a subset of users is blocked | Page, incident channel, status page if it lasts |
| SEV3 | A non-core feature is broken, or performance is worse with a workaround | Ticket in hours, no page |
| SEV4 | Cosmetic, single user, or a question | Normal queue |

Write the test as a sentence someone can answer in ten seconds without judgement. The wrong default is a severity scale based on how scared the responder feels, which produces two people calling the same outage SEV1 and SEV3.

## During an incident

1. **Declare it.** One person says "this is an incident", opens a channel, and states the user impact in one sentence. Declaring early and standing down costs minutes; declaring late costs the incident.
2. **Assign roles:** incident commander (decides), communications (updates status and stakeholders), and operators (change things). The commander does not debug. On a small team one person can hold commander and operator, but then nobody is writing the timeline.
3. **Stabilise first.** Roll back, fail over, disable the feature, scale up. Understanding comes after the bleeding stops. The wrong default, and the one engineers reach for under pressure, is to read code and add logging while users are down.
4. **Keep a timestamped timeline** as you go. Memory rewrites itself within an hour, and the postmortem is only as good as the timeline.
5. **Update on a cadence** (every 30 minutes) even when there is nothing new, so people stop asking and can plan.
6. **Close deliberately:** confirm recovery with the same signal that detected the failure, then say it is resolved, then keep watching for one burn window.

## Authority before the incident

Decide these while things are calm, or they get argued during the outage:

- Who can roll back, restart, or fail over without asking. Default: whoever is on call.
- Who can turn a feature off, and where that switch lives.
- Who can spend money to fix it (bigger instances, a paid failover) and up to what amount.
- Who talks to customers, and who is allowed to say "it is fixed".

## Communication

Three audiences, three messages. Keep them short and repeat them on the cadence.

- **Internal, first message:** what is broken for users, who is commanding, what is being tried, when the next update comes.
- **Internal, updates:** what changed since the last one, current impact, next step. Two lines is enough.
- **Customer status:** what is affected, what still works, when the next update comes. No cause speculation, no blame, no estimated fix time you cannot defend. Say "we will update at 14:30" instead of "soon".

The wrong default is to stay quiet until you have a cause. Users do not need the cause; they need to know you know.

## After

- A blameless review within a week: what happened, what made it worse, what made it better, and what changes. Blameless means the review assumes people acted reasonably given what they knew, and then asks what made the wrong action look reasonable.
- Every action item gets an owner and a date, and is tracked like any other work. Postmortems with unowned actions are theatre; the same incident recurs in about a quarter and everyone recognises the meeting.
- Look for the class, not the instance: if a missing timeout caused it, find every missing timeout. If a missing alert delayed detection, fix the alert, not just the service.
- Feed the result back into a new alert, a runbook step, a test, or a guardrail in the pipeline. An action item that lives only in a document is not a fix.
- Record the detection time separately from the fix time. Detection and mitigation are the two numbers you can actually improve.

## Runbooks

A runbook is a procedure someone can follow at 3 AM while tired. The wrong default is a page of architecture description that explains the system and never says what to do.

- One page per alert, named after the alert.
- First line: what the user is experiencing.
- Then: how to confirm it is this and not something else (the exact query or dashboard).
- Then: the mitigations in order, cheapest and most reversible first, with the command.
- Then: who to escalate to, and what to hand them.
- Practise it in staging once. A runbook that has never been executed is a guess with formatting.

## On-call that does not burn people out

- Rotate weekly, hand over with a written summary of open issues and fragile areas.
- Page only for user-visible impact; everything else is a ticket.
- Cap the number of pages per shift and treat hitting the cap as a reliability bug. Two interruptions in a night is the usual pain threshold; more than that and the person is not sleeping, which is when the second mistake happens.
- Give the on-call authority to roll back and to disable features without asking.
- Track toil: the share of on-call time spent on repeated manual work. Automate the top item each month.
- Compensate the time, and let people swap shifts without friction.

## Small-team version

If there is one engineer: define three SLOs, two burn-rate alerts (fast and slow), one runbook page per alert, a written rollback procedure, and one scheduled hour a week for reliability work. That is the minimum that turns "it is down and nobody knows" into a process.
