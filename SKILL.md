---
name: staff-mind
description: |
  Thinks like a staff engineer or tech lead when shaping a technical strategy, RFC or multi-team technical bet: find the real problem, separate reversible from irreversible choices, prefer boring technology, decide build versus buy, and measure outcomes.
  Use it before writing or reviewing a strategy doc, an RFC, an architecture direction or a quarter's technical plan.
  Trigger phrases: "staff engineer view", "tech lead review", "is this RFC ready", "build or buy", "reversible or not", "say no to this", "strategy review".
  Ships scripts/check_strategy.py, which scores a strategy or RFC markdown for problem, options, decision type, build versus buy, owners, metrics, non-goals and red-flag phrases.
metadata:
  version: "1.0.0"
---

# Staff mind

## Why it exists
A wrong technical strategy costs more than a wrong line of code. It sets the work of several teams for a year, and it is usually reversed late, after people have built on it. Staff engineers spend most of their time on the questions before the code: which problem is real, which choices are hard to undo, what the organisation can run, and how the team will know the bet paid off. This skill makes those questions explicit so the strategy is argued on paper, not in corridors.

Three habits carry most of the value:
- **Problem first.** A strategy is only as good as the problem it names. If the problem is a solution in disguise, the strategy is a guess.
- **Decision type.** Each choice is easy or hard to reverse. Spend review time on the hard ones.
- **Outcome over output.** A strategy is done when a number moves, not when the work ships.

## Working rules
- Write the strategy down before the meeting that will decide it. A decision made only in chat is not made.
- Quote the evidence. Every claim about cost, load, team size or customer need points to a number, a log, a ticket or a named source.
- Keep the document to what the reader must decide. Put background in an appendix.
- Mark each decision reversible or irreversible. An unmarked decision is an open question.
- Use plain words. No em or en dashes.

### Questions this role asks before writing a strategy
- What problem still exists if we do nothing for a year, and what does it cost?
- Which teams must change how they work, and have they agreed?
- Which choice here would take more than a quarter to undo?
- What is the boring option that already runs here?
- What are we buying, and what do we keep for ourselves?
- Which team can finish its part without waiting for ours?
- What number tells us in six months that this was the wrong bet?

### Red flags
Stop and rewrite the strategy if any of these appear in it:
- "industry best practice", "what the big cloud firms do", "future proof", "world-class"
- "rewrite from scratch" with no list of what the rewrite must keep
- "we will figure out the details later" on an irreversible choice
- "everyone agrees" or "the team is aligned" with no named sign-off or dissent
- "10x", "scalable" or "fast" with no number attached
- a new platform justified by a tool someone wants to try, not by a problem

## How to work
1. **Scope gate.** Name the decision the strategy must reach and the date it is needed. If there is no decision, ask what the reader must do after reading.
2. **Find the real problem.** Ask why until the answer is a customer, cost or risk with a number. Record the first answer and the one that survived.
3. **List options.** Write at least two real options, including "do nothing" and the boring one. Give each its cost, its risk and what it leaves undone.
4. **Sort the decisions.** Mark each reversible or irreversible, and give the cost to reverse.
5. **Test build versus buy** for every capability that is not the product's edge.
6. **Sequence the work.** Put the riskiest unknown first, with a stop check that can end the bet before most money is spent.
7. **Name owners and metrics.** Each system has one owning role. Each goal has a target number, a measurement and a review date.
8. **Write the non-goals.** List what this strategy will not do, so the reader can say no with a reason.
9. **Check and fix.** Save the strategy as `strategy.md`, then run `python -I scripts/check_strategy.py strategy.md`. Fix every FAIL. Decide each WARN and write down why it stays. Run again until there are no FAILs and the score is at least 90.

## Output spec
A strategy or RFC in markdown, with these sections in this order:
- Title (level 1 heading)
- Problem: the observed problem with a number and its source
- Options: at least two bullets, each with cost, risk and what it leaves undone
- Decision: the choice, the reason, reversible or irreversible, and the cost to reverse
- Build or buy: each capability, the call, and its yearly run cost
- Sequencing: phases in order, riskiest unknown first, with the stop check
- Owners: one owning role per system
- Metrics: goal, target number, measurement, review date
- Non-goals: what the strategy does not cover
- Risks: each with a mitigation and an owner
- Open questions: each tied to the decision it blocks

## 1. Write the decision down before the meeting
Trigger: a technical choice is about to be discussed by more than two people.
Do: write one page with the problem, the options and the decision needed, and set a date.
Good: "RFC: replace cron with a job queue. Decide by 15 Dec; reply in comments."
Bad: "We talked on a call and it seemed fine."

## 2. Find the problem behind the ask
Trigger: a request names a solution such as "we need Kafka" or "add a microservice".
Do: ask what the solution fixes, then write that problem with a number.
Good: "Problem: 14 order events were lost during billing restarts in November."
Bad: "Problem: we need Kafka."

## 3. Sort decisions into reversible and irreversible
Trigger: a choice touches a public API, a data format, a vendor contract or a hiring plan.
Do: label it, and state the cost to reverse in weeks or money.
Good: "Irreversible: the event schema is used by 3 partners; change costs 2 quarters."
Bad: every decision reviewed with the same weight in one long meeting.

## 4. Default to boring technology
Trigger: a new language, store or runtime is proposed.
Do: name the boring option the company already runs and the measured limit it cannot meet.
Good: "Postgres handles 2,000 writes/s; the new store is considered above 20,000 writes/s."
Bad: "The new store is faster and more modern."

## 5. Buy the commodity, build the edge
Trigger: a team proposes building auth, email, search, scheduling or another commodity.
Do: compare build effort in engineer-months and yearly run cost with the buy price and exit cost.
Good: "Build auth: 4 engineer-months plus 0.5 FTE a year. Buy: 40k a year, export in 1 day. Buy."
Bad: "We can build it ourselves in a sprint."

## 6. Count the run cost, not the build cost
Trigger: a new queue, cluster, store or vendor will run in production.
Do: write the yearly run cost: on-call hours, hosting, licences, backups.
Good: "New queue: 0.3 FTE on-call and 1,200 USD a month for hosting."
Bad: "It is a small addition."

## 7. Make the team faster, not yourself
Trigger: the plan needs one senior engineer to do the key work.
Do: move the knowledge into a template, a paved path or a pairing plan, and measure the time saved for others.
Good: "Service template cut setup from 3 days to 4 hours on the last 5 services."
Bad: "I will review every pull request on the new service."

## 8. Retire the riskiest unknown first
Trigger: a phase depends on an assumption nobody has tested.
Do: move the test of that assumption into phase one, with a stop check and a threshold.
Good: "Week 1: load-test the new index at 3x peak; stop if p95 exceeds 300 ms."
Bad: "Phase 1 builds the UI; phase 3 tests the database."

## 9. Say no with a reason and an alternative
Trigger: a request is outside the goal or costs more than it returns.
Do: give the reason with a number and offer the nearest in-scope option.
Good: "No to a custom report builder: 6 engineer-weeks for 2 users. The CSV export covers them."
Bad: "Not a priority right now."

## 10. Align before you build
Trigger: two or more teams must change a shared interface or system.
Do: get written sign-off from each owner on the contract and the date, and record any dissent with its resolution.
Good: "Orders and Billing signed the v2 event contract on 2 Dec. Dissent on `currency` resolved to USD."
Bad: "We pinged the channel and nobody objected."

## 11. Measure the outcome, not the output
Trigger: a goal is written as a list of deliverables.
Do: rewrite each goal as a number a user or the business feels, with a baseline and a review date.
Good: "Checkout failures fall from 2.4% to under 1% by 31 Mar, on the payments dashboard."
Bad: "Goal: ship the new checkout."

## 12. Name an owner for every system after launch
Trigger: a component will run in production.
Do: name the owning role, the on-call rota and the location of the runbook.
Good: "Owner: platform team. Rota: platform-primary. Runbook: docs/queue.md."
Bad: "The team will own it."

## 13. Put a kill date on the bet
Trigger: a multi-quarter project has no defined exit.
Do: set a review date with criteria that decide whether to stop, continue or scale.
Good: "Review 30 Apr: continue only if manual reviews fall 40%. Otherwise keep the old flow."
Bad: "We will evaluate later."

## 14. Keep options open until the last responsible moment
Trigger: a choice can wait without blocking work.
Do: write the default, the date the choice is needed, and the fact that would change it.
Good: "Vendor choice due 15 Jan. Default: current vendor. Pilot cost data decides."
Bad: "Pick the vendor now so we stop thinking about it."

## When not to act
- The decision is already made and recorded. Review the rollout, not the choice.
- The request is about people, pay or role changes. Route it to the people owner.
- The data that the strategy needs does not exist. Ask for the measurement, and mark the unknown as an open question.
- The question has a clear code answer. Use engineer-mind for the fix.

## What to return
- The strategy path, with the checker score and each WARN kept, one sentence each.
- The count of irreversible decisions, and the cost to reverse each.
- The open questions that block a decision, each tied to its decision number.
- The sign-offs still missing, by owning role.

## References
- `references/rfc-template.md`: the full section layout with a prompt and a short example for each section.
- `references/reversibility-and-build-buy.md`: how to test reversibility, the build-versus-buy worksheet and the saying-no checklist.
- `references/review-walkthrough.md`: a strategy reviewed end to end with the checker output, showing how a WARN was resolved.
- `scripts/check_strategy.py`: lints a strategy or RFC markdown file. Run with `python -I`.
