# RFC: Move order events to a durable job queue

## Problem
Order events are published from the web tier straight to the billing consumer. When the billing service restarts for a deploy, events sent in the restart window are dropped: 14 events were lost in November and 3 invoices were issued late. Support handled 22 tickets about missing invoices in the same month. The problem is data loss on restart, not throughput. Source: incident log INC-2291 and the support ticket export for November.

## Options
- Do nothing: keep direct publish. Cost: about 3 lost events a week at current deploy frequency, plus 6 hours of support time a week. Risk: the loss grows with the number of consumers. It leaves the restart problem unsolved.
- Retry in the web tier: add a local retry buffer with a 60 s timeout. Cost: 2 engineer-weeks. Risk: the buffer is lost when the web pod is restarted, so the loss moves to a different place. It leaves the pod restart case open.
- Durable job queue, managed service: every event is written to a queue before the request returns, and billing reads with acknowledgements. Cost: 5 engineer-weeks, then about 0.2 FTE on-call and 900 USD a month. Risk: new vendor dependency. It leaves the schema question open until phase 2.
- Event log in the existing Postgres: write events to an outbox table and poll. Cost: 3 engineer-weeks, no new vendor, about 0.1 FTE on-call. Risk: polling adds load on the primary; at 1,800 events/s it needs an index review.

## Decision
Choose the outbox table in the existing Postgres for phase 1, and keep the managed queue as the phase 2 option if the polling load exceeds 15% of primary CPU at peak.

The write path is reversible: the outbox can be turned off by a flag and the web tier goes back to direct publish within one deploy. The event schema v2 is irreversible: three partner integrations read it, and changing it costs about 2 quarters of coordination. Schema v2 is therefore not part of this RFC; it is a separate decision with its own owner.

## Build or buy
- Outbox worker: build. It is 400 lines on top of the existing job runner. Run cost: 0.1 FTE on-call, no extra hosting.
- Queue service: buy, deferred. Buy price about 900 USD a month, exit cost 1 week because the producer interface is one function. Decide at the phase 2 checkpoint.
- Alerting and dashboards: use the existing observability stack. Run cost: none added.

## Sequencing
1. Week 1: load-test the outbox at 3x peak (5,400 events/s) on staging. Stop the project if p95 write latency on the order request exceeds 300 ms or the primary CPU exceeds 60%.
2. Weeks 2 to 3: write the outbox table, the worker and the replay tool. Behind flag `ORDER_OUTBOX`, default off.
3. Week 4: enable for 1% of traffic, then 10%, then 100%. Each step waits 48 hours with zero lost events in the reconciliation report.
4. Week 6: remove direct publish from the web tier. This is the last step that removes a fallback.

## Owners
- Outbox table and worker. Owning role: Orders platform team, rota orders-primary.
- Reconciliation report. Owning role: Billing team.
- Runbook: docs/outbox.md. Owning role of the runbook: Orders platform team.

## Metrics
- Lost order events: from 3 per week to 0 per week, measured by the reconciliation report, reviewed on 2 Feb.
- Late invoices: from 3 per month to under 1 per month, measured from the billing ledger, reviewed on 2 Feb.
- Support tickets about missing invoices: from 22 per month to under 5 per month, reviewed on 2 Feb.
- Write latency: p95 under 40 ms added to the order request, measured on the request dashboard.

## Non-goals
- Schema v2 of the order event. It is a separate RFC.
- Throughput above 5,400 events/s. Beyond that, reopen the queue option.
- Replaying events older than 30 days.
- Changing the billing consumer logic.

## Risks
- Polling load on the primary. Mitigation: index review in week 1; the stop check in step 1. Owner: Orders platform team.
- Duplicate invoices if the replay tool runs twice. Mitigation: replay is keyed by event id and billing ignores duplicates. Owner: Billing team.
- Team time for the work is shared with the migration of the search service. Mitigation: agreed capacity of 0.5 FTE for 6 weeks on 1 Dec. Owner: engineering manager, Orders.

## Open questions
- Does the reconciliation report run hourly or daily? Blocks the step 3 wait time. Decide by 10 Dec.
- Who signs off the 48-hour wait before each traffic step? Blocks step 3. Proposed: Orders on-call lead.

## Sign-off
- Orders platform team: agreed on 2 Dec.
- Billing team: agreed on 3 Dec; dissent on replay ordering resolved by keying on event id.
