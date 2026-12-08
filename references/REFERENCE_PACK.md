# Reference pack guide

Build the pack **before** the first story scene. A bible with no
pack is a wish list. The pack is the bible made visible.

## The 9 images

| # | Image | Framing | What it locks |
|---|---|---|---|
| 1 | Front view, neutral | Full body, straight on, arms at sides | Face + costume, straight on |
| 2 | Three-quarter view, neutral | Full body, 45° | Face + costume at the most-used angle |
| 3 | Side view, neutral | Full body, profile | Silhouette + profile |
| 4 | Back view, neutral | Full body, from behind | Back of costume, hair, carried object |
| 5 | Neutral close-up | Head + shoulders | Face details at readable size |
| 6 | Expression 1 | Head + shoulders | The expression this character uses most |
| 7 | Expression 2 | Head + shoulders | Second most-used expression |
| 8 | Expression 3 | Head + shoulders | Third most-used expression |
| 9 | "Do-not-generate" sheet | Grid of 3–5 labelled wrong variants | What "wrong" looks like |

Rules for all 9:

- Same light, same background, same framing height across images
  1–4. The pack is a measurement tool, not a photoshoot.
- Expressions 6–8 come from the character's bible, never invented
  on the spot. A stickman has a fixed expression range; a human has
  3 named expressions.
- Every image is labelled with character name + pack number
  (`agus-02-three-quarter.png`). The ledger's `reference_used`
  column points at these labels.

## The "do-not-generate" sheet (image 9)

The most valuable image in the pack. Show the failures, labelled,
so the generator and the human reviewer know what "wrong" looks
like. Build it from real mistakes, not imagined ones:

- **The wrong headwear.** Agus: "Agus wearing a peci" — with the
  label "WRONG: caping, never peci (bible §Locked)".
- **The missing signature object.** Agus: "Agus without his
  parang" — "WRONG: parang is the signature object".
- **The borrowed identity.** Agus: "Agus with Diki's stickman
  face" / "Agus with Rian's blue chest panel" — "WRONG: another
  character's identity".
- **The wrong scale.** Mbah Kamil: "Mbah Kamil as tall as Agus" —
  "WRONG: 6.5 heads, shorter than Agus".
- **The wrong costume.** Mbah Kamil: "Mbah Kamil in a plain
  sarong" — "WRONG: checkered sarong is the tell".

Each wrong variant gets exactly one line saying why it is wrong.
No line, no entry — an unexplained wrong image teaches nothing.

## Pack checklist (before the first scene)

- [ ] Images 1–5 exist, same light and framing height.
- [ ] Expressions 6–8 match the bible's named expressions.
- [ ] Image 9 lists 3–5 real wrong variants, each with one
      "why it is wrong" line.
- [ ] Every image is labelled `character-NN-name.png`.
- [ ] The identity anchor (§3 of SKILL.md) passes the leak check
      against this pack: no image in the pack could be another
      character in the series.
- [ ] The pack is stored where the ledger can point at it
      (`reference_used` column).
