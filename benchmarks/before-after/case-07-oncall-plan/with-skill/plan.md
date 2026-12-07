# On-call plan: payments API

## SLOs and the error budget

| Service | Signal | Target | Window | Budget |
|---|---|---|---|---|
| Payments API | share of requests that are not 5xx, measured at the load balancer | 99.9% | 30 days | 43 minutes of full failure |
| Payments API | share of requests under 800 ms | 99% | 30 days | 7 hours 12 minutes of slow responses |

Measured at the edge, not inside a service, so a gateway 502 counts. While budget remains we ship
features; when it is exhausted, reliability work comes first. A bad event is defined before an
incident: any 5xx at the edge, or a checkout that fails twice in a row for one user.

## Alerts

| Alert | Condition | Action |
|---|---|---|
| Fast burn | 14.4x burn over 1 hour (2% of the monthly budget) | Page the on-call |
| Slow burn | 6x burn over 6 hours (5% of the budget) | Page during hours, ticket overnight |
| Payment provider errors | error rate above 2% for 10 minutes | Page, it is user-visible |
| Certificate expiry | within 14 days | Ticket to the owner |

No alert on CPU or memory: a saturated node with healthy requests is not an incident. Every alert
links its runbook, its dashboard, and its owner, and an alert that fires without a human action in a
week is deleted or fixed.

## Severity, decided now

| Level | Test | Response |
|---|---|---|
| SEV1 | Most checkouts fail, or card data may be exposed | Page, incident channel, status page, founder informed |
| SEV2 | One payment method or one region is failing | Page, incident channel, status page if over 30 minutes |
| SEV3 | A report is wrong or a non-core endpoint is down | Ticket in hours |
| SEV4 | A single merchant question | Normal queue |

## Roles

- Incident commander: decides, does not debug. Default: the on-call engineer.
- Communications: status page and stakeholder updates, every 30 minutes.
- Operators: make the changes. On a team of five the commander can operate, but then the timeline
  is written by someone else.

## During an incident

1. Declare it in `#inc-payments`, state the user impact in one sentence, assign the roles.
2. Stabilise first: roll back the last deploy, fail over the provider, or disable the affected method.
   Understanding the root cause comes after the bleeding stops.
3. Keep a timestamped timeline in the channel as you go.
4. Update every 30 minutes, even with no change.
5. Close with the same signal that detected it, then watch one burn window before standing down.

## Authority, decided before the incident

- The on-call engineer can roll back any deploy and disable any payment method without asking.
- The on-call can spend up to $500 on capacity or a paid failover without approval.
- Only the commander or the founder speaks to customers.

## Runbooks

One page per alert, named after the alert. Each page: what the user is experiencing, how to confirm
it is this alert and not another, the mitigations in order with the exact command, who to escalate
to. The rollback runbook was executed in staging last month and the timings are on the page.

## Communication

- First internal message: what is broken for users, who commands, what is being tried, next update time.
- Customer status: what is affected, what still works, when the next update comes. No cause, no estimate we cannot defend.
- Pause scheduled posts and marketing email while a SEV1 is open.

## After

- Blameless review within a week: what happened, what made it worse, what made it better, what changes.
- Every action item gets an owner and a date and lives in the tracker. Unowned actions are how the
  same incident comes back in a quarter.
- Look for the class: if a missing timeout caused it, audit every call for a timeout.
- Record detection time and mitigation time separately, because those are the two we can improve.

## On-call health

- Weekly rotation, handover written: open issues, fragile areas, anything half-fixed.
- Page only for user-visible impact. Everything else is a ticket.
- Cap of two pages a night; hitting the cap is a reliability bug, not a person's problem.
- Toil review monthly: automate the top repeated manual task.
