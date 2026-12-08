# Review walkthrough: from a weak draft to a passing strategy

This shows how the checker output drives a review. It uses the weak draft in `scripts/examples/strategy.bad.md`, then the revised version in `scripts/examples/strategy.sample.md`.

## Step 1: run the checker on the first draft
```
$ python -I scripts/check_strategy.py strategy.bad.md
FAIL  problem section missing
FAIL  options lists 1 item(s); list at least two real options
FAIL  decision is not labelled reversible or irreversible
FAIL  metrics section missing
FAIL  non-goals section missing
WARN  vague phrase(s) ['best practice', 'future proof']
WARN  red-flag phrase(s) ['rewrite from scratch', 'we will figure', 'everyone agrees', '10x', ...]
WARN  1 placeholder line(s) (TBD, TODO, XXX)
Score: 47/100  (OK 4, WARN 9, FAIL 5)
```

## Step 2: fix the FAILs first
- Problem: the draft had no problem section. Write the observed problem with a number and its source. The draft's real problem was data loss on restart; the number came from the incident log.
- Options: the draft had one option. Add do-nothing with its cost, a retry option and at least one real alternative. Each gets a cost and a risk.
- Decision: the draft said "we go with the streaming platform". Split it into the reversible part (a flag in front of the write path) and the irreversible part (an event schema used by partners), with the cost to reverse.
- Metrics: add a baseline, a target number, a source and a review date.
- Non-goals: add what the strategy will not do.

## Step 3: resolve the WARNs
- Vague phrases: "best practice" and "future proof" are removed. The sentence that used them is replaced by the measured limit that makes the choice necessary.
- Red flags: "everyone agrees" becomes a named sign-off with a date. "10x" becomes a target with a baseline.
- Placeholders: "TBD on the vendor" moves to Open questions with a date and the decision it blocks.

## Step 4: decide the WARNs that stay
Some WARNs are fine to keep when the reason is written down. A reviewer who keeps a WARN writes one sentence on why, for example: "build or buy has no run cost because the capability is a one-line library call with no hosting."

## Step 5: final run
```
$ python -I scripts/check_strategy.py strategy.sample.md
Score: 100/100  (OK 22, WARN 0, FAIL 0)
```
Run the checker again after every edit, not only at the end. A score that drops after an edit usually means a section heading was renamed.

## What the review changed
- The options went from one to four. The chosen option is a table in the existing database, with the managed queue kept as a phase 2 option behind a measured threshold.
- The irreversible schema change was taken out of scope and given its own owner and date.
- The sequence starts with a load test and a stop check, so the team learns early whether the bet holds before most of the work is spent.
