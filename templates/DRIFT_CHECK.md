# Drift review checklist + one-variable fix log

## Checkpoint 1 — Before render

- [ ] Ledger row for the shot is filled (planned state).
- [ ] Prompt bundle has all 5 paragraphs, in order.
- [ ] Anchor passes the leak check ("could this describe anyone
      else in the series?").
- [ ] Every reference has exactly one stated role.
- [ ] No reference in the prompt belongs to another character.

## Checkpoint 2 — After render, before approval

- [ ] Frame compared to the ledger row, trait by trait:
      silhouette, locked traits, costume state, prop state, side
      of every mark.
- [ ] Every difference logged in `drift_notes` with status
      `rejected` (fix it) or `accepted` (story reason, logged).
- [ ] `approved_take` filled only after the comparison passes.

## Checkpoint 3 — End of part

- [ ] `python3 scripts/ledger_check.py` run on the part's ledger:
      0 open `rejected` rows, 0 missing `approved_take`, story
      days in order.
- [ ] Every story-changing trait in the bible matches the ledger
      (no change without a row, no row without a story reason).

## One-variable fix log

When drift appears, change exactly ONE thing, re-render, log the
result. Changing two things at once hides the cause.

| Date / part-shot | Drift seen | Variable changed | Result |
|---|---|---|---|
| 8 Dec 2026, Part 1 shot 03 | Mbah Kamil rendered with peci | Headwear line in prompt bundle ("caping, not peci") | Fixed, held from Part 2 on |
| [date] | [ ... ] | [one variable only] | [ ... ] |
| [date] | [ ... ] | [one variable only] | [ ... ] |
