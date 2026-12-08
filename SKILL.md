---
name: Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity
description: Keep a recurring character recognizably the same across every shot of a series — lidi, dialog, horror, or anything else. Build a layered character bible with explicit tolerances (Locked / Flexible / Story-changing), a per-shot continuity ledger (story day, costume/hair/prop state, emotion, camera angle, approved take, rejected drift), a 5-paragraph prompt bundle with a reference pack first, and one identity anchor per person with strict reference-role separation. Proven on the "Pohon Pisang" horror series (Agus, Mbah Kamil, Siti) and the lidi series (Diki). Use when the user asks for a character bible, continuity for a series, a ledger, a reference pack, or says "use the character bible skill".
---

# Character Bible & Continuity

Proven example: **"Pohon Pisang" (3 parts, 8 December 2026)**. Three
characters — Agus, Mbah Kamil, Siti — stayed recognizable across 3
parts and ~700 seconds because each had a locked bible entry and every
shot was logged in a ledger. The same system caught the one real
failure of that series: Agus looked like Diki, because Agus was built
from Diki's asset and template instead of from his own bible. That
failure is the reason this skill exists, and §0 is its first rule.

This skill covers **identity and continuity only**. It does not teach
how to draw, render, or light a character, and it contains no
horror-specific rules (blood-drip titles, jumpscare timing, sharia
horror boundaries) — those live in the separate horror skill. Use this
skill for every kind of series: lidi, dialog, horror, math tricks,
quote cards. One character, one bible, many serials.

**No model lock-in.** The instructions are plain steps and plain
tables. Any capable model (Claude, Muse, ChatGPT, Gemini) can run
them. No code engine is required; the only script in this package is
a small ledger validator (`scripts/ledger_check.py`).

> **Free edition (GitHub):** this repo contains the complete bible +
> continuity system (layers, ledger, validator, prompt bundle,
> reference pack guide, all templates) and one worked bible (Diki,
> lidi/dialog). The worked horror bibles (Agus, Mbah Kamil, Siti
> starter) and the worked 12-row ledger from the "Pohon Pisang"
> series are in the complete edition on Agensi.io: https://www.agensi.io/skills/character-bible-continuity

## 0. The one rule — never build a character from another character

**Never use another character's asset, template, or reference image
— identity, pose, or wardrobe — to build a new character.**

What happened with Agus: his visual was built on Diki's asset, so he
read as Diki on screen even though the script, narration, and
subtitles all said "Agus". The name was right; the face was wrong.
No prompt trick fixes that after the fact, because the reference
itself was the leak.

The rule, in practice:

- Every new character gets their **own bible** before their first
  shot. No bible, no render.
- Every new character gets their **own identity anchor** (§3). An
  anchor is never shared, copied, or "lightly edited" from another
  character.
- When you catch yourself reusing a reference "because it is close
  enough", stop. That sentence is the drift. Build the new reference
  from the new bible instead.
- A template character (a demo figure, a previous hero) is a
  **forbidden reference** for a new character. Templates may be
  studied for technique; they may never supply a face, a costume,
  or a pose to a new person.

## 1. The three layers — Locked / Flexible / Story-changing

Write the bible in three layers with an explicit tolerance for each
trait. A trait without a layer is a trait the generator will change
for you.

| Layer | Meaning | Test |
|---|---|---|
| **Locked** | Never changes, in any shot, any part, any serial. If it changes, the character is a different person. | "If this changes, does the audience still recognize them in silhouette?" If no, it is Locked. |
| **Flexible** | May change freely, shot to shot. The audience does not use it to recognize the character. | "If this changes, does anyone notice or care?" If no, it is Flexible. |
| **Story-changing** | Changes exactly once (or on a schedule) because the story demands it, and the change is logged in the ledger as a state, never as a redesign. | "Does the story require this change, and is the before/after logged?" If yes, it is Story-changing. |

Write the layers in this order — silhouette first, details last:

1. **Silhouette.** Height in heads, body column, posture. This is
   what the audience reads from far away. Example: Agus ≈ 7.5 heads,
   ~700 px tall in portrait 1080x1920, straight column; Mbah Kamil
   ≈ 6.5 heads, ~600 px, slightly bent, leaning on a cane.
2. **Face.** Shape, features that survive at small size. Never rely
   on a feature that is invisible in a wide shot.
3. **Colour.** The 1–2 colours the audience uses to find the
   character in a crowd. One bright colour per character, never the
   same bright colour on two characters in one scene.
4. **Signature object.** One object that is always with the
   character. Example: Agus — parang (curved blade, wooden handle
   with 2 rivets, ≈97x608 px portrait); Mbah Kamil — wooden cane +
   checkered sarong.
5. **Side.** Left/right of a mark or object is the **character's**
   left/right, never the screen's. Example: the scar is on Agus's
   right cheek (character-right). In a shot where he faces the
   camera, it appears on the screen-left. Writing "left cheek" without
   saying whose left is how scars migrate across the face.

Worked full bible in this free edition: `references/BIBLE_DIKI.md`.
The worked horror bibles (`references/BIBLE_AGUS.md`,
`references/BIBLE_MBAH_KAMIL.md`) and the Siti starter bible
(`references/BIBLE_SITI.md`) are in the complete edition on Agensi.io.
Blank template: `templates/BIBLE_TEMPLATE.md`.

**The tolerance test for every trait.** Ask: "If the generator
changes this, do we lose the character?" Locked = yes, we lose them.
Flexible = no, nobody notices. Story-changing = only if the story
says so, and the ledger records it. If you cannot answer, the trait
is not written tightly enough — rewrite it until the answer is
obvious.

## 2. Build the bible — 6 steps, in order

1. **Name the character and their job in the story.** One line:
   who they are, what they want, what they fear. Example: "Agus —
   young villager; wants to clear Siti's garden; afraid of the
   banana grove's taboo."
2. **Silhouette.** Height in heads, column, posture, walk. Draw or
   describe the silhouette alone first — if the silhouette does not
   read as this character, no detail will save it.
3. **Locked traits.** 4–8 traits, each with its exact value. Fewer
   than 4 and the character drifts; more than 8 and nobody can hold
   them all in a prompt.
4. **Flexible traits.** List what may vary (expression, wet/dirty
   condition, sleeves rolled or not). Writing the flexible list is
   what stops the generator from "helpfully" changing a locked trait
   instead.
5. **Story-changing traits.** List the planned changes with the shot
   where each change happens. Example: "Agus's left sleeve tears at
   Part 1, shot 05; torn from then on until the clean scene."
6. **Identity anchor.** One paragraph (§3) plus the reference pack
   (§3). The bible is not finished until the anchor and the pack
   exist.

## 3. Identity anchor + reference pack

### Identity anchor

One independent paragraph per person, written from the bible, never
copied from another character's anchor. The anchor is the text that
goes into every prompt (see §5, paragraph 1). It contains only
Locked traits + the signature object + the side rule. It never
contains the scene, the emotion, or the camera — those change per
shot; the anchor does not.

Leak check, before every render: read the anchor and ask, "Could
this paragraph describe any other character in this series?" If yes,
it is not an anchor yet — add the one trait that separates them.
Example: Agus and Rian both wear dark clothes; what separates them
is Agus's caping (never a peci) and his parang. If the anchor does
not say caping + parang, it can describe Rian — rewrite it.

### Reference pack — 9 images, made before the first story scene

| # | Image | What it locks |
|---|---|---|
| 1 | Front view, neutral | Face + costume, straight on |
| 2 | Three-quarter view, neutral | Face + costume at the most-used angle |
| 3 | Side view, neutral | Silhouette + profile |
| 4 | Back view, neutral | Back of costume, hair, carried object |
| 5 | Neutral close-up | Face details at readable size |
| 6–8 | Expression range (3) | The 3 expressions this character uses most |
| 9 | "Do-not-generate" sheet | The 3–5 wrong variants that keep appearing |

The "do-not-generate" sheet is the most valuable image in the pack:
it shows the failures, labelled, so the generator (and the human
reviewer) knows what "wrong" looks like. Example entries for Agus:
"Agus wearing a peci", "Agus without his caping", "Agus carrying
Rian's blue chest panel", "Agus with Diki's face". Each wrong variant
gets one line saying why it is wrong.

Guide: `references/REFERENCE_PACK.md`.

## 4. The continuity ledger — one row per shot

The ledger is the memory of the series. Never trust memory; trust
the ledger. One row per shot, filled **before** the shot is rendered
(planned state) and updated **after** approval (approved take).

Columns (all 12 are required; the validator checks them):

| Column | What goes in it |
|---|---|
| `part` | Part number (Part 1, 2, 3…) |
| `shot` | Shot number inside the part (shot 01, 02…) |
| `timecode` | Time in the part (mm:ss) |
| `story_day` | Story day + time of day (Day 1 morning, Day 1 night…) |
| `character` | Character name |
| `costume_state` | Costume condition right now (clean / torn / wet / dirty) |
| `hair_state` | Hair condition right now |
| `prop_state` | Prop condition right now (parang clean / parang bloody — never gore on figures, see horror skill) |
| `emotion` | Emotion in this shot |
| `camera_angle` | Angle + distance (wide / medium / close-up) |
| `reference_used` | Which reference image was used (pack # + name) |
| `approved_take` | Take number approved (or empty if not yet approved) |
| `drift_notes` | What drifted, what was rejected, what was fixed |
| `drift_status` | `ok` / `accepted` / `rejected` / `fixed` |

Rules:

- **Story day is a fact, not a feeling.** If the narration says
  morning, the ledger says Day 1 morning, and the light, the
  costume and the prop state must match morning. A character who
  was wet at night is dry in the morning only if the story says so.
- **Change is a state, not a redesign.** When the story tears
  Agus's sleeve, the ledger records "left sleeve torn since Part 1
  shot 05" and every later row carries "left sleeve torn" until the
  story cleans it. A change with no ledger row is a redesign, and a
  redesign is drift.
- **An empty `approved_take` means the shot is not done.** Do not
  build the next shot on an unapproved take.
- **A `rejected` drift with no fix note is an open bug.** The
  validator (`scripts/ledger_check.py`) fails the ledger until every
  `rejected` row has a fix note.

Worked ledger (`references/LEDGER_CONTOH.md`, Pohon Pisang Parts
1–3, 12 rows) is in the complete edition on Agensi.io. In this free
edition, build your ledger from the blank templates:
`templates/LEDGER_TEMPLATE.md`, `templates/LEDGER_TEMPLATE.csv`.

**Ledger format for this skill's pipeline.** Rows are keyed by
part → shot → timecode, matching the video pipeline (part, shot,
timecode). Story day is its own column because one part can span
more than one story day. If your pipeline uses scenes instead of
parts, rename `part` to `scene` — but never drop a column.

## 5. The 5-paragraph prompt bundle + reference-role separation

Never send a bare scene sentence to the generator. Send a bundle of
exactly 5 paragraphs, in this order:

1. **Anchor.** The identity anchor (§3), word for word. Same text
   in every prompt for this character.
2. **Scene.** What happens in this shot, in one or two sentences.
3. **Continuity.** Costume/prop/hair state right now + the previous
   shot it must match ("same torn left sleeve as shot 05").
4. **Style.** The visual style of the series (flat 2D cartoon,
   night, cold blue moonlight, one amber lamp — or whatever the
   series uses).
5. **Drift bans.** The 2–4 things that must NOT appear, taken from
   the "do-not-generate" sheet ("no peci", "no blue chest panel",
   "no Diki face").

Template + worked example: `templates/PROMPT_BUNDLE.md`.

### Reference-role separation

One reference image binds **only the role it was assigned**.
A pose reference must not leak identity, costume, or location. An
identity reference may change expression, gaze, and environment
freely — that is what it is for. A wardrobe reference must not leak
a face. Before every generation, say out loud which role each
reference plays. If a reference is doing two jobs, split it into two
references. If you cannot say the role, do not use the image.

The Agus/Diki case, as a role-separation failure: Diki's image was
used as an identity reference for Agus, so Agus inherited Diki's
identity. The fix was not a better prompt — it was a separate anchor
and a separate reference pack for Agus, and the rule in §0.

## 6. Drift review loop — 3 checkpoints per part

1. **Before render.** Read the ledger row for the shot. Read the
   prompt bundle. Check the anchor against the "could this describe
   anyone else?" test (§3). Check the reference roles (§5). If any
   check fails, fix the paperwork — never "fix it in the render".
2. **After render, before approval.** Compare the frame to the
   ledger row, trait by trait: silhouette, locked traits, costume
   state, prop state, side of every mark. Log every difference in
   `drift_notes` with status `rejected` (fix it) or `accepted`
   (story reason, logged). A difference with no log entry is an
   unapproved redesign.
3. **End of part.** Run the validator (`scripts/ledger_check.py`)
   on the part's ledger. Zero open `rejected` rows, zero missing
   `approved_take`, story days in order. Only then is the part done.

**Fix one variable at a time.** When drift appears, change exactly
one thing — the anchor, the reference, the costume line, or the
drift ban — and re-render. Changing two things at once hides the
cause, and the drift comes back in the next part. Log each fix in
`templates/DRIFT_CHECK.md` with the variable changed and the result.

## 7. One character, many serials

The same bible serves every serial the character appears in. Diki's
bible is the same bible in a lidi night video, a dialog video, and a
horror cameo — only the scene, the style paragraph, and the flexible
traits change. When a character enters a new serial:

- Copy the bible, do not rewrite it. If the new serial needs a
  trait the bible forbids, that is a story-changing trait: log it in
  the ledger with the shot where it changes, and log it back into
  the bible as a dated change.
- Start a new ledger for the new serial. Ledgers are per serial;
  bibles are per character.
- Never merge two characters' bibles "because they look similar".
  Similarity is the warning sign, not a reason.

## 8. What is in this package

| File | What it is |
|---|---|
| `SKILL.md` | This file |
| `LICENSE.md` | MIT License, © 2026 Ade Nurcahya Dandika |
| `ATTRIBUTION.md` | Source of the adapted pattern (MIT, calesthio) |
| `references/BIBLE_AGUS.md` | Complete edition only — worked full bible, Agus (Agensi.io) |
| `references/BIBLE_MBAH_KAMIL.md` | Complete edition only — worked full bible, Mbah Kamil, with a drift case (Agensi.io) |
| `references/BIBLE_SITI.md` | Complete edition only — starter bible, Siti, with fields to fill (Agensi.io) |
| `references/BIBLE_DIKI.md` | Worked full bible — Diki, lidi/dialog stickman |
| `references/LEDGER_CONTOH.md` | Complete edition only — worked ledger, Pohon Pisang Parts 1–3, 12 rows (Agensi.io) |
| `references/REFERENCE_PACK.md` | Reference pack guide + "do-not-generate" sheet |
| `templates/BIBLE_TEMPLATE.md` | Blank bible (Locked / Flexible / Story-changing) |
| `templates/LEDGER_TEMPLATE.md` | Blank ledger (markdown table) |
| `templates/LEDGER_TEMPLATE.csv` | Blank ledger (CSV, machine-readable) |
| `templates/PROMPT_BUNDLE.md` | 5-paragraph bundle template + worked example |
| `templates/DRIFT_CHECK.md` | Drift review checklist + one-variable fix log |
| `scripts/ledger_check.py` | Ledger validator (Python stdlib only) |
| `scripts/tests/test_ledger_check.py` | Tests for the validator |

## 9. Gotchas

- **Side confusion.** "Left cheek" means nothing until you say
  whose left. Always write character-left/character-right. A scar
  that migrates across the face is the classic symptom.
- **Two variables at once.** Fixing the anchor AND the reference in
  one pass hides which one caused the drift. One variable, one
  re-render, one log line.
- **The "same face" leak.** Two characters built from one template
  will converge to one face. If two characters share a reference,
  a pose, or a wardrobe item, split them now — the audience will
  notice in Part 2 even if Part 1 looked fine.
- **Reference bleed.** A pose reference that also shows a costume
  will smuggle that costume into the new character. Crop the
  reference to the role, or do not use it.
- **Forgotten story day.** The most common ledger miss: a costume
  that is torn at night and clean in the morning with no story
  reason. The validator catches out-of-order story days; only a
  human catches a state that resets without a reason.
- **Bible without a pack.** A bible with no reference pack is a
  wish list. The pack is the bible made visible — 9 images, or the
  bible is not finished.
- **Horror overlap.** This skill never sets horror visuals,
  jumpscare timing, or sharia horror rules. If a bible entry starts
  describing blood, jumpscares, or creature design, that belongs in
  the horror skill, not here.

## 10. License

This skill is © 2026 Ade Nurcahya Dandika, MIT License
(`LICENSE.md`). The workflow pattern is adapted from
`calesthio/generative-media-skills` (skill
`character-design-continuity`, MIT, © 2026 generative-media-skills
contributors) — see `ATTRIBUTION.md`. The pattern was adapted; all
text, templates, examples, bibles, ledgers and scripts in this
package were written anew, with examples from the author's own series.
