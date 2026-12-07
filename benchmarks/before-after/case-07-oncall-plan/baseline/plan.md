# On-call plan

## Uptime

We target 99.9% uptime for the payments API. We will report uptime on a dashboard.

## Monitoring

- CloudWatch alarms on CPU above 80% for 5 minutes.
- Memory above 85% for 5 minutes.
- Disk above 90%.
- An alarm on any 5xx response in the load balancer logs.

All alarms page the on-call engineer through PagerDuty.

## When something breaks

1. The on-call engineer acknowledges the page and opens the logs.
2. Investigate to find the root cause. Check the recent deploys and the database.
3. Fix the root cause and deploy the fix.
4. Post in the team channel when it is done.

If it is a big issue, someone tells the customers on the status page.

## Rotation

Weekly rotation, Monday to Monday. Everyone takes a turn. Handover by message.

## Retrospective

After an incident we will do a retrospective within a week and list the action items in a document
so we can work on them. We will review them in the next sprint.
