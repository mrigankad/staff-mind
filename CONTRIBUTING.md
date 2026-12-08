# Contributing

## Changing a check
1. Edit the check in `scripts/check_strategy.py`. Each check gives one status per item: OK, WARN or FAIL.
2. Update the matching principle or rule in `SKILL.md` and the section note in `references/rfc-template.md`.
3. Run the checker on both samples. The good sample must still score 90 or more and the bad sample must still fail.

## Adding a red-flag or vague phrase
Phrases are in the `VAGUE` and `RED_FLAGS` lists at the top of the checker. Add the same phrase to the Red flags list in `SKILL.md`. Keep phrases lower case; the matching is case-insensitive.

## Testing
```sh
python -I scripts/check_strategy.py scripts/examples/strategy.sample.md
python -I scripts/check_strategy.py scripts/examples/strategy.bad.md
```

## Style
Plain words. No em or en dashes in skill text, examples or checker messages. Examples are invented and name no company or person.
