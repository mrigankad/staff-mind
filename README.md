<p align="center"><img src="assets/logo.png" width="88" alt="staff-mind logo"></p>
<h1 align="center">staff-mind</h1>
<p align="center">How a staff engineer thinks: find the problem behind the ask, reversible bets, boring tech, de-risk early, measure outcomes.</p>
<p align="center"><a href="https://github.com/mrigankad/staff-mind/releases"><img src="https://img.shields.io/github/v/release/mrigankad/staff-mind?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="staff-mind"></p>
## What it does
Thinks like a staff engineer or tech lead when shaping a technical strategy, RFC or multi-team technical bet: find the real problem, separate reversible from irreversible choices, prefer boring technology, decide build versus buy, and measure outcomes. Use it before writing or reviewing a strategy doc, an RFC, an architecture direction or a quarter's technical plan. Trigger phrases: "staff engineer view", "tech lead review", "is this RFC ready", "build or buy", "reversible or not", "say no to this", "strategy review". Ships scripts/check_strategy.py, which scores a strategy or RFC markdown for problem, options, decision type, build versus buy, owners, metrics, non-goals and red-flag phrases.

## How it works
1. **Scope gate.** Name the decision the strategy must reach and the date it is needed. If there is no decision, ask what the reader must do after reading.
2. **Find the real problem.** Ask why until the answer is a customer, cost or risk with a number. Record the first answer and the one that survived.
3. **List options.** Write at least two real options, including "do nothing" and the boring one. Give each its cost, its risk and what it leaves undone.
4. **Sort the decisions.** Mark each reversible or irreversible, and give the cost to reverse.
5. **Test build versus buy** for every capability that is not the product's edge.
6. **Sequence the work.** Put the riskiest unknown first, with a stop check that can end the bet before most money is spent.
7. **Name owners and metrics.** Each system has one owning role. Each goal has a target number, a measurement and a review date.
8. **Write the non-goals.** List what this strategy will not do, so the reader can say no with a reason.
9. **Check and fix.** Save the strategy as `strategy.md`, then run `python -I scripts/check_strategy.py strategy.md`. Fix every FAIL. Decide each WARN and write down why it stays. Run again until there are no FAILs and the score is at least 90.

## Install
```sh
git clone https://github.com/mrigankad/staff-mind ~/.claude/skills/staff-mind
```
Restart Claude Code, then ask for it by name or run `/staff-mind`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_strategy.py scripts/examples/strategy.bad.md
```

## The rules (14)
| # | Rule |
|---|---|
| 1 | Write the decision down before the meeting |
| 2 | Find the problem behind the ask |
| 3 | Sort decisions into reversible and irreversible |
| 4 | Default to boring technology |
| 5 | Buy the commodity, build the edge |
| 6 | Count the run cost, not the build cost |
| 7 | Make the team faster, not yourself |
| 8 | Retire the riskiest unknown first |
| 9 | Say no with a reason and an alternative |
| 10 | Align before you build |
| 11 | Measure the outcome, not the output |
| 12 | Name an owner for every system after launch |
| 13 | Put a kill date on the bet |
| 14 | Keep options open until the last responsible moment |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/reversibility-and-build-buy.md` | reversibility and build buy |
| `references/review-walkthrough.md` | review walkthrough |
| `references/rfc-template.md` | rfc template |
| `scripts/check_strategy.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
