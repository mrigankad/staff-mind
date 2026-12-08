# Reversibility, build versus buy, and saying no

## Testing reversibility
Ask four questions about each choice. If any answer is "hard", the choice is irreversible for review purposes.

| Question | Easy | Hard |
|---|---|---|
| Can the old path run next to the new one for a while? | Yes, behind a flag | No, the old path is deleted in the same change |
| Does data written by the new path have to be read by the old path? | No | Yes, or it has to be migrated back |
| Does an outside party depend on the format or API? | No, internal only | Yes: partner, customer, public SDK |
| How many teams change code to undo it? | One | Three or more |

Cost to reverse is a number. Write it as weeks of one team's time, or money, or both. Examples:
- Feature flag in front of a new write path: 1 day to turn off, reversible.
- Public event schema used by 3 partners: 2 quarters of coordination, irreversible.
- Vendor contract with a 12-month minimum: the remaining months are the cost, irreversible until the term ends.

## Build versus buy worksheet
Fill one row per capability. Use the same units for build and buy.

| Capability | Build effort | Build run per year | Buy price per year | Exit cost | Edge? | Call |
|---|---|---|---|---|---|---|
| Auth | 4 engineer-months | 0.5 FTE | 40k | 1 day | No | Buy |
| Pricing engine | 3 engineer-months | 0.2 FTE | none available | n/a | Yes | Build |

Rules of thumb that hold up in review:
- Build only what differentiates the product for customers, or what no vendor offers at the needed scale.
- A build estimate without a run cost is incomplete. On-call hours are the usual omission.
- A buy decision needs an exit cost. If the vendor's export format is unknown, the exit cost is unknown, and that is a risk.
- Re-check the call when usage passes a stated threshold. Write the threshold in the Decision section.

## Saying no
A good no has three parts: the reason with a number, what it costs to say yes, and the nearest option that is in scope.

Checklist before saying no:
1. Name the request in the requester's words.
2. Write the cost of yes in engineer-weeks and in ongoing run cost.
3. Write who benefits and how many, with a number.
4. Offer the smallest in-scope option, and say what it does not cover.
5. Give the date you will look again, if the reason is timing.

Example:
- Request: a custom report builder for the operations team.
- No, because: 6 engineer-weeks and 0.2 FTE a year for 2 active users.
- Nearest option: the existing CSV export, with a saved filter for the two users. 1 day of work.
- Look again: when more than 10 users ask in one quarter, with their names and the work each would enable.

## Aligning before building
Alignment is written. Record for each affected owner: the date, the contract or decision they agreed to, and any dissent with the resolution. "Nobody objected" is not alignment. A dissent that is recorded and resolved is a sign the review worked.
