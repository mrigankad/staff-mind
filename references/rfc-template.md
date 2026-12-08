# RFC and strategy template

Copy this skeleton into `strategy.md`. The checker matches sections by keyword in their headings, so keep the words Problem, Options, Decision, Build or buy, Sequencing, Owners, Metrics, Non-goals, Risks and Open questions in the headings.

```
# RFC: <short name of the choice>

## Problem
<observed problem, with a number and its source>

## Options
- Do nothing: <cost, risk, what stays unsolved>
- <option 2>: <cost, risk, what stays unsolved>
- <option 3>: <cost, risk, what stays unsolved>

## Decision
<the choice, one reason, then: reversible or irreversible, and the cost to reverse>

## Build or buy
- <capability>: build or buy. Run cost: <FTE, hosting, licence per year>. Exit cost: <time to leave>.

## Sequencing
1. <first step, the riskiest unknown>, stop if <threshold>.
2. <next step>.

## Owners
- <system>. Owning role: <role>. Rota: <name of rota>. Runbook: <path>.

## Metrics
- <goal>: from <baseline> to <target>, measured by <source>, reviewed on <date>.

## Non-goals
- <what this does not cover>

## Risks
- <risk>. Mitigation: <action>. Owner: <role>.

## Open questions
- <question>. Blocks: <decision number>. Decide by <date>.
```

## Section notes

### Problem
One paragraph. It names who is hurt, how often, and the source of the number. If the first sentence is a solution, rewrite it as the problem and move the solution to Options.

### Options
Two real options minimum, and always the do-nothing baseline. Each option has a cost in engineer-weeks or money, a risk, and a sentence on what it leaves unsolved. An option nobody would choose is still useful as a comparison, but say why it is listed.

### Decision
State the choice in one sentence, then the reason in one sentence. Mark the whole decision reversible or irreversible. If parts differ, split the decision into numbered parts. Irreversible parts need a cost to reverse in weeks, months or money.

### Build or buy
Use one bullet per capability that is not the product's edge. Write the yearly run cost first. Include on-call time, hosting, licences and backups. Exit cost is how long it takes to move away if the vendor changes price.

### Sequencing
Phase one tests the riskiest assumption. Every phase that spends money or changes a shared system has a stop check with a threshold. The last phase is the one that removes a fallback.

### Owners
One owning role per system, not "the team". Add the rota and the runbook path. An owner without a runbook is an owner who will be paged at 2 a.m. without help.

### Metrics
Goal, baseline, target, source and review date. A target without a baseline cannot be judged later.

### Non-goals
Say what the reader might expect and will not get. This is where the no-with-a-reason lives.

### Risks and open questions
Each risk has a mitigation and an owner. Each open question names the decision it blocks and the date it must be answered by.
