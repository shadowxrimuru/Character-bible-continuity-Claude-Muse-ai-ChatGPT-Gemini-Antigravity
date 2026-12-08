# Ledger template

One row per shot. Fill the row **before** rendering (planned state)
and update `approved_take` / `drift_notes` / `drift_status`
**after** approval. Validate with:

```
python3 scripts/ledger_check.py templates/LEDGER_TEMPLATE.csv
```

Columns (all 14 required — the validator checks them):

| Column | What goes in it |
|---|---|
| `part` | Part number (Part 1, 2, 3…) |
| `shot` | Shot number inside the part (shot 01, 02…) |
| `timecode` | Time in the part (mm:ss) |
| `story_day` | Story day + time of day (Day 1 morning, Day 1 night…) |
| `character` | Character name |
| `costume_state` | Costume condition right now |
| `hair_state` | Hair condition right now |
| `prop_state` | Prop condition right now |
| `emotion` | Emotion in this shot |
| `camera_angle` | Angle + distance (wide / medium / close-up) |
| `reference_used` | Which reference image was used (pack # + name) |
| `approved_take` | Take number approved (empty = not yet approved) |
| `drift_notes` | What drifted, what was rejected, what was fixed |
| `drift_status` | `ok` / `accepted` / `rejected` / `fixed` |

| part | shot | timecode | story_day | character | costume_state | hair_state | prop_state | emotion | camera_angle | reference_used | approved_take | drift_notes | drift_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part 1 | shot 01 | 00:00 | Day 1 morning | [name] | [state] | [state] | [state] | [emotion] | [angle] | [pack #] | [take] | [notes] | ok |
| Part 1 | shot 02 | 00:30 | Day 1 morning | [name] | [state] | [state] | [state] | [emotion] | [angle] | [pack #] | [take] | [notes] | ok |
