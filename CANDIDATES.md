# Candidates — One Formula, Same Face

Brief: one reusable formula (≤1000 chars) locking face + style + light, with
fill-in slots, the same named character in three scenes, and a drift checklist.
Judged pairwise on face consistency, style lock, reusability.
Calibration anchor: winners in this format are copy-paste-ready templates with
named slots + filled examples; mid-field is generic "be consistent" advice with
no measurable slots/checklist.

## A — Character-sheet anchor block (verbatim, never edit)
One ANCHOR paragraph carries face (Mira Vale: heart-shaped face, thick straight
brows, amber eyes, crescent scar left cheek, freckles, black bob + silver streak
right, gold hoop left, rust-red blazer), style (flat gouache, ink outlines,
teal/ochre/rust/cream, paper grain) and light (6:40 a.m. camera-left, 3200K rim,
shadows right). TEMPLATE = [ANCHOR]+[SCENE]+[ACTION]+[PROP]+[MOOD] with drift
guards; three filled scenes reuse [ANCHOR]; 5-question CHECK (scar/streak sides,
brows/eyes, 4-colour palette, light/shadow direction, grain vs photo drift).

## B — Seed + descriptor lock
"Fix seed 4217, sampler and CFG; prompt: 'Mira Vale, 28, scarred cheek, silver-
streaked bob, rust blazer, gouache, dawn light' + [SCENE]; vary only the scene
clause; check the face still matches the seed sheet." Strong inside one tool,
but the lock lives in seed/settings that do not travel between generators, the
descriptor list is thinner (no palette, light temperature/direction, outfit
signature detail), and the checklist is one vague line.

## C — Reference-frame lock
"Upload one approved portrait as reference at 0.85 weight; prompt: 'same woman
as reference, gouache illustration, morning side light' + [SCENE]; keep the
reference and weight fixed; reject outputs where the face drifts." Face lock can
be strong where supported, but the formula is not self-contained text: no
verbatim anchor, style/light are three loose words, no slots beyond [SCENE],
and nothing a reader can run without the original image file.

## Blind order-swap duel (self-brain, scores /10 per axis)
Axes: face consistency · style+light lock · reusability · checklist.

| Pair (order 1 / order 2) | Scores | Pick both orders | Mean margin |
|---|---|---|---|
| A vs B / B vs A | A 9+9+9+9=36 · B 7+6+6+5=24 | A / A | 12 |
| A vs C / C vs A | A 9+9+9+9=36 · C 8+5+5+4=22 | A / A | 14 |
| B vs C / C vs B | B 24 · C 22 | B / B | 2 |

Gate: same pick in both orders + margin ≥2 — A clears it against both rivals.
Winner: **A** (981 chars), built in `main.py`. A is the only variant that is
fully copy-paste portable: the lock is in the text itself, every slot is named,
all three scenes visibly reuse the identical anchor, and the checklist catches
likeness drift, light mismatch and palette creep in seconds.
