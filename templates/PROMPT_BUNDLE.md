# 5-paragraph prompt bundle

Never send a bare scene sentence. Send exactly 5 paragraphs, in
this order. Paragraph 1 is the identity anchor, word for word, the
same text in every prompt for this character.

## Template

**1. Anchor.** [Identity anchor, word for word.]

**2. Scene.** [What happens in this shot, one or two sentences.]

**3. Continuity.** [Costume/prop/hair state right now + the previous
shot it must match.]

**4. Style.** [The visual style of the series.]

**5. Drift bans.** [2–4 things that must NOT appear, from the
"do-not-generate" sheet.]

## Worked example — Agus, Pohon Pisang, Part 1 shot 05

**1. Anchor.** Agus, a young villager, 7.5 heads tall, straight
column. He wears a woven caping hat — never a peci — dark shirt and
dark trousers, and carries a parang with a curved blade and a wooden
handle with two rivets. A scar marks his character-right cheek.

**2. Scene.** Agus works at the edge of the banana grove in the
morning. His parang catches a banana leaf and his left sleeve tears.

**3. Continuity.** Same clean dark clothes as shot 01, except the
left sleeve is torn from this shot onward. Parang in hand, clean
blade. Morning light, Day 1 morning — matches shot 01.

**4. Style.** Flat 2D cartoon, night is coming but this shot is
morning: pale sky, green grove, three layers (foreground grass,
middle grove + Agus, background house + hills).

**5. Drift bans.** No peci. No blue chest panel. No stickman face.
No clean left sleeve after this shot.

## Reference roles (say them out loud before every generation)

| Reference image | Role it binds | Must NOT leak |
|---|---|---|
| `agus-02-three-quarter.png` | Identity (face + costume) | Pose, location |
| `agus-pose-squat.png` | Pose only | Face, costume, location |
| `parang-ref.png` | Prop (parang shape) | Face, costume |

One image, one role. If a reference is doing two jobs, split it.
If you cannot say the role, do not use the image.
