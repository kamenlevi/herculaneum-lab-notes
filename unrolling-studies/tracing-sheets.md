# 1. Tracing sheets

64 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 1.1 | [Do the turns of a fitted spiral collide?](#do-fitted-turns-collide) | Almost never: 0.01 % of the gaps were under one voxel and none changed order. But the gaps were nearly even, a median of 14.89 voxels, so the fit does not follow pressed sheets. | worked in part | once |
| 1.2 | [Finding all sheets at once, in order](#all-sheets-at-once-in-order) | On the made-up spiral it brought 100 % of a broken part back. On the scroll it put 27 % on the right turn, where a simple method got 71 % and the start had 62 %. Along square lines it reached 60.7 %; 80 % was needed. | did not work | once |
| 1.3 | [Do Lasagna fields help the spiral fit?](#direction-fields-in-the-fit) | No gain: 47.77 % of the surface on the right turn with them, 49.30 % without, at the last check. | did not work | once |
| 1.4 | [Does a fitted spiral lie on any sheet?](#does-the-fit-lie-on-any-sheet) | No better than chance: 24.1 to 23.6 %, and a surface put anywhere gives about 23.5 %. | did not work | once |
| 1.5 | [Longer spiral fits drift away](#longer-fits-drift) | No, it got worse: 46.4 % on the right turn at 2k steps, 36.3 % at 6k and 31.3 % at 10k. | did not work | once |
| 1.6 | [Spiral fits prepared and never run](#fits-prepared-and-never-run) | They were never started, so nothing is known. | built, never tested | once |
| 1.7 | [The most that smooth corrections can bring](#ceiling-of-smooth-corrections) | Not far enough. The right distance alone gives 39.1 %, every smooth correction together at most 58.5 %. | did not work | once |
| 1.8 | [The starting distance between turns matters](#starting-distance-of-a-spiral-fit) | Yes. With 18.5 instead of 16.0 voxels the share rose from 25.4 to 46.4 % at the first check. | worked in part | once |
| 1.9 | [Finding the centre of a scroll by program](#finding-the-centre-line) | No. They missed it by 883 and 793 voxels on average. | did not work | once |
| 1.10 | [More turns than sheets in a fit](#more-turns-than-sheets) | On PHerc 0139 a little: 82.2 against 79.5 % within three voxels. On PHerc 0343 73.4 against 73.0 %. | worked in part | once |
| 1.11 | [Filling holes with newly grown sheets](#filling-holes-with-new-sheets) | Within 1 voxel yes: 65.94 instead of 52.08 %, the shifted copy gave 59.60 %. Within 3 voxels 89.49 %, but the shifted copy gave 89.00 %, so there it is mostly density. | worked in part | once |
| 1.12 | [Filling holes with the fitted spiral](#filling-holes-with-the-fit) | No more than chance: the share within 3 voxels rose to 81.45 %, with the shifted surface to 81.82 %. | did not work | once |
| 1.13 | [Filling the ground that no sheet covers](#filling-uncovered-ground) | 92 % more surface, 2,725 instead of 1,418 cm². About 9 of 12 showed papyrus, 3 of 12 ran partly through gaps. | worked in part | once |
| 1.14 | [Growing coarsely, then snapping](#coarser-growing-then-snapping) | Yes: 8,508 instead of 38,274 seconds of computing, and 92.9 % of the ground was covered again, with 10.3 % new. | worked in part | once |
| 1.15 | [How close are grown sheets to a known one?](#how-close-are-grown-sheets) | 77.8 % of the sheet lay within 3 voxels of a patch, 52.1 % within 1. But 12.1 % of our points near it lay on a neighbouring sheet. | worked in part | once |
| 1.16 | [How much growing is wasted?](#growing-the-same-sheet-twice) | 33 and 37 % of the grown surface repeats earlier sheets. | worked in part | once |
| 1.17 | [More coverage, but of poor ground](#coverage-that-adds-bad-ground) | Coverage rose from 83.9 to 91.1 %, but 4.3 of the 7.3 points came from pieces that the surface map does not support. | worked in part | once |
| 1.18 | [Does a short spiral fit know the place?](#does-a-short-fit-know-the-place) | No: they met in 25.6, 25.0 and 24.1 % of the places, and chance gives about 30 %. | did not work | once |
| 1.19 | [Growing on from a finished patch](#growing-on-from-a-finished-patch) | All of them grew about as much, 5.6x the usual surface from beside the sheet and 5.40x from empty space. So the gain comes from the tool's stop rule and says nothing about right sheets. | did not work | once |
| 1.20 | [Starting along the lean](#starting-along-the-lean) | No: they gave 0.45x the connected surface of normal starts, because the grower follows the map, and the map stands too upright. | did not work | once |
| 1.21 | [The outer turns are harder](#the-outer-turns-are-harder) | No: 55.1 % passed, against 80 to 93 % further in, and 10.2 % crossed to another sheet. | worked in part | once |
| 1.22 | [A pull to the middle of the map](#a-pull-to-the-middle-of-the-map) | No: 23 % less surface passed our checks, and 25.0 % of the new tiles crossed to another sheet. | did not work | once |
| 1.23 | [A second growing pass](#a-second-growing-pass) | No clear gain in either. In the first, 4.9 % of the new surface lay doubled, with 4.09 % as the limit, and 18.0 % lay close beside another sheet, with 10 % as the limit. | did not work | once |
| 1.24 | [Smaller steps against drift](#smaller-steps-against-drift) | Not measurably: the share fell by 0.22 points, with an error of 0.28, and 1.0 was needed. | did not work | once |
| 1.25 | [Turning the whole frame](#turning-the-whole-frame) | The turn added about 2 %. The unturned twin gained just as much, 7.95 against 7.98 cm², so the gain came from how the parts were put together. | did not work | once |
| 1.26 | [Why faint papyrus is lost](#why-faint-papyrus-is-lost) | Mostly the map is empty there (0.451 of the loss). But at a good part of them a grown surface was present and was thrown away for lack of support. | worked in part | once |
| 1.27 | [Cut away pieces that lie on other pieces](#cut-away-stacked-pieces) | Dropping pieces hardly helped: the doubled area went from 18.8 to 17.2 %, with 11.1 asked. Cutting cells brought it to 1.3 to 1.8 % for 8 to 9 % of the area, but two of three blocks failed another condition. A repeat on new ground was stopped. | stopped | once |
| 1.28 | [Do traces sit in the middle of the bright layer?](#do-traces-sit-in-the-middle-of-the-layer) | All 40 pieces of the tracer sit on the bright middle. Of our 40 older strips 32 do; the other 8 lie 7 to 15 voxels off. | worked in part | first look |
| 1.29 | [Does the tracer keep count inside a piece?](#does-the-tracer-keep-count-inside-a-piece) | Inside a piece 99.97 to 100 % of the edges had the right step. Between pieces almost none had, 0.003 to 0.019. | worked in part | first look |
| 1.30 | [How far round the roll do traced pieces reach?](#how-far-round-do-pieces-reach) | 6.3 % of the traced area with surface-m7 and 3.6 % with atlas-mini-h. In the first block the middle piece reached 122 to 134 degrees; a lap needs 360. | worked in part | once |
| 1.31 | [How much traced area survives simple rules?](#where-does-traced-area-go) | A quarter. Of 1,356.7 cm² traced, 334.9 cm² (24.7 %) were left. Small pieces made nearly all of the loss, 74.6 %. | worked in part | once |
| 1.32 | [Let the tracer join pieces with fewer votes](#lower-the-merge-vote) | No. The area in pieces that go once round went from 5.42 to 5.39 % with one map and from 3.13 to 3.33 % with the other. | did not work | once |
| 1.33 | [Look for a missing sheet in a double gap](#look-for-a-sheet-in-a-double-gap) | Sheets of 21.64 cm² stood out in the scan, 4.76 % of the slab. For 9.01 cm² nothing was seen. For 31.0 cm² the scan showed more layers than the rule allows, which puts the rule in doubt. | not shown | once |
| 1.34 | [Make it dearer for the tracer to skip a layer](#a-price-for-skipping-a-layer) | It helped, but not enough. On the deciding block the wrong steps fell from 28.0 to 2.95 %, while surface-m7 has 0.49 % there without any change. On practice blocks both ways gave the same result, so the plain setting is enough. | worked in part | once |
| 1.35 | [Pieces that slide onto the next sheet unseen](#silent-slides-inside-pieces) | Yes. Small jumps of about 7 voxels lead from one bright layer (133) to another (128) with a dark gap (91) between. Pieces with such a switch hold 32.8 % of the traced area of one tall slab. They are 16 % of the pieces. | worked in part | once |
| 1.36 | [The tracer sees only the neighbourhood of known strips](#crop-around-known-strips) | On the clean piece its wrong steps fell from 20.9 % to 2.3 %. Over the slabs it beat our old strips in one only (9.3 against 29.2 %). In two it did about as well, in four worse, and two had too few pairs. | worked in part | once |
| 1.37 | [Why do traced pieces end?](#why-do-pieces-end) | In 36 % (surface-m7) and 48 % (atlas-mini-h) the sheet goes on and the tracer has given it to another piece. In 32 and 25 % the map ends. The top and bottom of the slab make 17 and 15 %, the edge of the block 14 and 12 %. | worked in part | once |
| 1.38 | [Why is papyrus that the map shows not traced?](#where-is-the-untraced-papyrus) | 51.2 % was traced. 44.6 % lay outside the blocks we had given to the net and the tracer. Inside those blocks 91 to 94 % was traced. | worked in part | once |
| 1.39 | [Does the tracer add layers further out?](#does-the-tracer-add-layers-further-out) | No. With atlas-mini-h there are 1.03 traced layers for each bright layer near the centre and 1.03 at the rim, with surface-m7 0.89 and 0.83. | worked in part | first look |
| 1.40 | [Trace most of the roll in one grid of slabs](#trace-most-of-the-roll-in-one-grid) | Yes. One tall slab, for example, gave 1333.5 cm² of traced surface in 5422 seconds. | worked | once |
| 1.41 | [Trace one sheet twice round in one cut](#trace-a-sheet-twice-round-in-one-cut) | No. Only 3 to 10 % of its way lay within 4 voxels of the sheet; 85 % was asked. The revised one held longer but never a whole lap. The hand-traced sheet itself gives 19.5 voxels a turn along the ray there. | did not work | once |
| 1.42 | [Letting the tracer keep smaller pieces](#keep-smaller-pieces) | It does no harm but is not enough. Every old point and piece stayed the same (4235284 of 4235284 points in the good slab). True holes fell from 0.110 to 0.061 and from 0.106 to 0.058 of the layers, but in the good slab from 0.0126 to 0.0052, so the weak ones stay far behind and missed their goals. | worked in part | once |
| 1.43 | [Most missed layers were a fault of our ruler](#most-missed-layers-were-not-missing) | Of the layers called missed 82-93 % lie at most 2 voxels from a traced surface. What stays are true holes; in the weak slabs they are 8.4-8.7 times as frequent as in a good one. | worked in part | first look |
| 1.44 | [Starting a broken sheet trace again](#start-a-broken-trace-again) ◊ | It gained little and was taken out again. A restarted trace won a median of 3-5 rows and mostly broke off once more. Of the 40 changed traces that could be judged, 30 stayed on one sheet with the change and 32 without; the whole round reached 0.800, where 0.867 was asked. | did not work | once |
| 1.45 | [Two public tracers in the outer turns](#two-tracers-in-the-outer-turns) | The sheet tracer mostly stayed on its layer but broke off early: 34 of 56 halves ended after a median of 14 steps. GrowPatch reached 116-176 degrees round the roll, but the further out, the more often it jumped; 6 of 28 patches jumped a great deal. | worked in part | first look |
| 1.46 | [Why more layers are missed at the scroll's ends](#why-layers-are-missed-at-the-ends) | True holes, with no traced surface near in any direction, are 6.6 times as frequent at the lower end as in the good slabs and 11 times at the upper end. Much of the surface is found there but falls into small pieces: there are 3-5 times more cuts at branchings. In the good slabs 95 % of the missed layers have a traced surface within 6 voxels. | worked in part | first look |
| 1.47 | [Joining pieces only when all votes agree](#stricter-votes-for-joining) | Only 1 of 4 goals was met, the one that nothing gets worse. The share of the area in pieces that run over two layers fell only from 0.564 to 0.536 and from 0.309 to 0.281. A later stage of the tracer joined many of the patches again. | did not work | once |
| 1.48 | [The best tracer settings differ from slab to slab](#settings-slab-by-slab) | In the lower part the share that looks fit rose from 24.4 to 35.7 %. In the upper part the same mix made every further slab worse, one of them from 0.552 to 0.181. So we kept the old trace wherever a new one was not better, and got only 16.4 % there. | worked in part | once |
| 1.49 | [A band that only looked badly traced](#band-that-looked-badly-traced) | The tracing was no worse than elsewhere in that part. The centre line we use jumps by 1,700 voxels within 14 planes there, and the map program stumbled over it: with the axis taken plane by plane the covered share rose from 0.23 to 0.69. The new tracing changed nothing (true holes 12.9 and 13.1 %). | worked in part | once |
| 1.50 | [What the tracer leaves out in the top part](#what-is-missing-in-the-top-part) | 9-16 % of the layers are missing in every slab of the top part, 1.4-3.9 % in the middle part. About 85 % of these gaps had been traced but fell into pieces too small to count. Only a lower limit for the size of a piece helped; it halved the gaps. | worked in part | once |
| 1.51 | [A sheet tracer that walks round, not up](#sheet-tracer-does-not-climb) | Not in our use. All 32 halves stopped after 0-9 steps. With upright fronts the middle value had been 41 steps. | did not work | once |
| 1.52 | [Following one bright line up the roll](#following-one-bright-line-up) ◊ | Rarely. It ended within 3 voxels of its own sheet in 16.3 % of the cases, going straight up in 3.6 %. | did not work | once |
| 1.53 | [Seven tracer settings in the crushed part](#seven-settings-of-a-tracer) | None of the 7 settings passed. The pieces grew at most 1.11 times where 2 times was asked, and the first step into the slab reached at most 0.30 of it where 0.6 was asked. The share of doubled layers stayed the same throughout, so the cause lies in the surface map the tracer is given, not in the tracer. | did not work | once |
| 1.54 | [Three tries to fill the holes in the tracing](#three-tries-to-fill-the-holes) | Hardly. The second run of HerculeX filled 0.060 of the missing surface. The first grower filled 0 and the second 0.029, where 0.30 had been asked for. | did not work | once |
| 1.55 | [Bringing back pieces that were thrown away](#bring-back-the-small-pieces) | It gave 102,498 pieces and 88.1 cm2 of new area. | worked in part | once |
| 1.56 | [Does a corrected centre line give better pieces?](#does-a-better-centre-give-better-pieces) | It did, to the last byte. The other two lines gave 12,229 and 12,263 pieces instead of 11,864 and no longer ones, so the tracing hardly notices the centre. | did not work | once |
| 1.57 | [Following the innermost turns through the scroll](#follow-the-innermost-turns) | They did not meet: at their closest they were 928 pixels apart. Running back missed the start by 181-640 pixels. | did not work | first look |
| 1.58 | [Why part of the papyrus stays untraced](#why-papyrus-stays-untraced) | The first count gave 2,377 cm2 without a trace, but 475-690 cm2 of it was traced after all and only missed by our way of counting. Of the rest, the largest part lies where sheets touch or run together (752 cm2), the next was found by the tracer and then thrown away as too small (568 cm2). | worked in part | once |
| 1.59 | [Why the tracer stops at the folds](#why-the-tracer-stops-at-folds) | Bend and gap were the same as elsewhere. But the next piece had its normal turned over in 25 % of the cases at folds and in 6 % elsewhere, and across such a flip the tracer never links. | worked in part | once |
| 1.60 | [Attaching lost points to known pieces](#attach-the-lost-points-to-known-pieces) | The pushed points passed more often than the real ones: 386 k against 342 k in one slab. So attaching proves nothing, and the 112.4 cm2 won in this way count only as covered ground. | did not work | once |
| 1.61 | [The same tracer on two scrolls, side by side](#one-tracer-on-two-scrolls) | At the places we compared it got further on PHerc 1447: .68 of the layers lie in pieces of 1 cm² or more, against .30 on PHerc 0211. | worked in part | once |
| 1.62 | [Continuing a hand-made sheet by program](#continue-a-hand-made-sheet-by-program) | Downward it went 13.1 mm and 11.2 mm, upward it stopped at 3.7 mm and 5.6 mm. Where the new part meets another hand-made sheet, the ink maps of both agree (.79 and .76). | worked in part | once |
| 1.63 | [Our tracing chain against a known sheet of PHerc 0139](#tracing-against-a-known-sheet) | In one window 84.5 % of the papyrus was found within 4 voxels, with 0 jumps in 2,211 pairs of neighbouring points. On one strip 12 % of the area lay over 5 voxels off without a jump. | worked in part | first look |
| 1.64 | [Did our program leave its layer, or was none there?](#lost-the-layer-or-no-layer-there) | Can't tell. The loops closed in .66 of the cases on PHerc 0139 (.45 with shuffled tiles) and in .41 (.29) on those of our squares of PHerc 1545 that count. A second measure, how well a repair works, was taken back, because squares emptied of all layers looked mended too. | not shown | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="do-fitted-turns-collide"></a>
### 1.1 Do the turns of a fitted spiral collide?

*22 November 2026 · worked in part · counted: once*

**Question.** Do neighbouring turns of a spiral fit run into each other or change places?

**What we did.** We took a fit made with the Challenge team's spiral tool and measured the gaps between neighbouring turns.

**Result.** Almost never: 0.01 % of the gaps were under one voxel and none changed order. But the gaps were nearly even, a median of 14.89 voxels, so the fit does not follow pressed sheets.

**Limits.** One fit.

**For others.** A tidy spiral is no proof that it follows the papyrus.

<a id="all-sheets-at-once-in-order"></a>
### 1.2 Finding all sheets at once, in order

*22 November 2026 · did not work · counted: once*

**Question.** Can one solver place all sheets of a slice at once if it knows that they never change order?

**What we did.** We wrote a solver that places many sheets together along straight rays, and later along lines that cross the sheets squarely. It was tried on a made-up spiral, then on hand-traced sheets of PHerc 0139.

**Result.** On the made-up spiral it brought 100 % of a broken part back. On the scroll it put 27 % on the right turn, where a simple method got 71 % and the start had 62 %. Along square lines it reached 60.7 %; 80 % was needed.

**Limits.** One slab of one scroll.

**For others.** Success on a made-up scroll says little about a real one.

<a id="direction-fields-in-the-fit"></a>
### 1.3 Do Lasagna fields help the spiral fit?

*23 November 2026 · did not work · counted: once*

**Question.** Does a spiral fit get better if it also follows the Lasagna fields?

**What we did.** The same fit of PHerc 0139 with and without the fields, compared at four points of the run.

**Result.** No gain: 47.77 % of the surface on the right turn with them, 49.30 % without, at the last check.

**Limits.** One run each, one scroll; our settings may be the reason.

<a id="does-the-fit-lie-on-any-sheet"></a>
### 1.4 Does a fitted spiral lie on any sheet?

*22 and 23 November 2026 · did not work · counted: once*

**Question.** Leaving the numbers aside: does the fitted surface at least lie on some sheet of the map?

**What we did.** We measured how much of a fitted surface of PHerc 0139 lay on a sheet of the public map, at four points of the run.

**Result.** No better than chance: 24.1 to 23.6 %, and a surface put anywhere gives about 23.5 %.

**Limits.** Fits without hand tracing and before any snap to the map.

**For others.** A spiral fit gives the rough course; a second step has to put it on the papyrus.

<a id="longer-fits-drift"></a>
### 1.5 Longer spiral fits drift away

*22 and 23 November 2026 · did not work · counted: once*

**Question.** Does a spiral fit without any hand tracing get better if it runs longer?

**What we did.** The same fit of PHerc 0139 was checked at five points of its run against the hand-traced sheets.

**Result.** No, it got worse: 46.4 % on the right turn at 2k steps, 36.3 % at 6k and 31.3 % at 10k.

**Limits.** One scroll and our settings, which may be the reason.

**For others.** Check a long fit against a truth on the way, not only at its end.

<a id="fits-prepared-and-never-run"></a>
### 1.6 Spiral fits prepared and never run

*22 and 23 November 2026 · built, never tested · counted: once*

**Question.** How would a spiral fit do on two more scrolls without hand tracing?

**What we did.** The scripts that prepare and start the fits were written.

**Result.** They were never started, so nothing is known.

**Limits.** Nothing was measured.

<a id="ceiling-of-smooth-corrections"></a>
### 1.7 The most that smooth corrections can bring

*22 and 23 November 2026 · did not work · counted: once*

**Question.** If the truth were known, how far could a smooth correction repair a drifted spiral fit?

**What we did.** We took a drifted fit of PHerc 0139 and corrected it with the help of the hand-traced truth itself, in ever finer steps.

**Result.** Not far enough. The right distance alone gives 39.1 %, every smooth correction together at most 58.5 %.

**Limits.** A bound from one fit of one scroll.

<a id="starting-distance-of-a-spiral-fit"></a>
### 1.8 The starting distance between turns matters

*22 and 23 November 2026 · worked in part · counted: once*

**Question.** Does a spiral fit get better if it starts with the measured distance between turns?

**What we did.** On PHerc 0139 we ran the Challenge team's spiral fit with the default distance and with the one that a public estimator (villa pull request 2603) measured. We counted how much surface lay within half a turn of the right hand-traced sheet.

**Result.** Yes. With 18.5 instead of 16.0 voxels the share rose from 25.4 to 46.4 % at the first check.

**Limits.** One scroll. More than half of the surface was still on a wrong turn.

**For others.** Measure the distance between turns before you fit.

<a id="finding-the-centre-line"></a>
### 1.9 Finding the centre of a scroll by program

*22 to 24 November 2026 · did not work · counted: once*

**Question.** Can a program find the centre line of a scroll, which every spiral fit needs?

**What we did.** Two automatic ways were compared with a published centre line.

**Result.** No. They missed it by 883 and 793 voxels on average.

**Limits.** One scroll; the settings were ours.

**For others.** A few points set by hand cost minutes and are worth it.

<a id="more-turns-than-sheets"></a>
### 1.10 More turns than sheets in a fit

*24 November 2026 · worked in part · counted: once*

**Question.** Does a fit with more turns than there are sheets catch more of them after the snap?

**What we did.** The fit got extra turns before the ordered snap.

**Result.** On PHerc 0139 a little: 82.2 against 79.5 % within three voxels. On PHerc 0343 73.4 against 73.0 %.

**Limits.** Two slabs; the extra turns make the numbering harder.

<a id="filling-holes-with-new-sheets"></a>
### 1.11 Filling holes with newly grown sheets

*25 November 2026 · worked in part · counted: once*

**Question.** Do newly grown patches fill the ground that the first ones leave open?

**What we did.** On PHerc 0343 new patches were started in the holes; a shifted copy of them was the control.

**Result.** Within 1 voxel yes: 65.94 instead of 52.08 %, the shifted copy gave 59.60 %. Within 3 voxels 89.49 %, but the shifted copy gave 89.00 %, so there it is mostly density.

**Limits.** Measured against one published sheet of PHerc 0343.

<a id="filling-holes-with-the-fit"></a>
### 1.12 Filling holes with the fitted spiral

*25 November 2026 · did not work · counted: once*

**Question.** Can the fitted spiral fill the ground that grown sheets leave open?

**What we did.** On PHerc 0343 we added the fitted surface where no patch lay, and as a control the same surface shifted.

**Result.** No more than chance: the share within 3 voxels rose to 81.45 %, with the shifted surface to 81.82 %.

**Limits.** Measured against one published sheet of PHerc 0343.

**For others.** More surface always hits more; compare with a shifted copy.

<a id="filling-uncovered-ground"></a>
### 1.13 Filling the ground that no sheet covers

*25 November 2026 · worked in part · counted: once*

**Question.** How much more sheet is found if growing also starts on every uncovered part of the surface map?

**What we did.** In one slab we started new sheets on a grid over the uncovered map and looked at 12 of them.

**Result.** 92 % more surface, 2,725 instead of 1,418 cm². About 9 of 12 showed papyrus, 3 of 12 ran partly through gaps.

**Limits.** Whether the new sheets are the right ones was not checked.

<a id="coarser-growing-then-snapping"></a>
### 1.14 Growing coarsely, then snapping

*25 November 2026 · worked in part · counted: once*

**Question.** Can sheets be grown with steps twice as long if they are moved to the surface map afterwards?

**What we did.** One slab was grown with VC3D at the usual step and at twice the step with a snap to the public map; time and covered ground were compared.

**Result.** Yes: 8,508 instead of 38,274 seconds of computing, and 92.9 % of the ground was covered again, with 10.3 % new.

**Limits.** One slab. A later look showed that long steps let sheets slide off the map.

<a id="how-close-are-grown-sheets"></a>
### 1.15 How close are grown sheets to a known one?

*25 November 2026 · worked in part · counted: once*

**Question.** How close do sheets grown with VC3D come to a published sheet, with our settings?

**What we did.** We grew many patches over the slab of PHerc 0343 that holds a published sheet and measured both ways.

**Result.** 77.8 % of the sheet lay within 3 voxels of a patch, 52.1 % within 1. But 12.1 % of our points near it lay on a neighbouring sheet.

**Limits.** Measured against one published sheet of PHerc 0343. The settings were ours.

<a id="growing-the-same-sheet-twice"></a>
### 1.16 How much growing is wasted?

*25 November 2026 · worked in part · counted: once*

**Question.** How much of the surface grown from many starts had been grown before?

**What we did.** We counted the overlap between sheets grown from many starting points in two slabs.

**Result.** 33 and 37 % of the grown surface repeats earlier sheets.

**Limits.** Two slabs of one scroll.

<a id="coverage-that-adds-bad-ground"></a>
### 1.17 More coverage, but of poor ground

*25 November 2026 · worked in part · counted: once*

**Question.** Can a second round of growing cover the outer third of a slab?

**What we did.** More patches were grown from a finer grid of starts.

**Result.** Coverage rose from 83.9 to 91.1 %, but 4.3 of the 7.3 points came from pieces that the surface map does not support.

**Limits.** One slab of PHerc 0211.

**For others.** Count coverage by good pieces only.

<a id="does-a-short-fit-know-the-place"></a>
### 1.18 Does a short spiral fit know the place?

*26 November 2026 · did not work · counted: once*

**Question.** Does a short spiral fit of PHerc 0211 say anything about where a sheet lies nearby?

**What we did.** We compared its turns with pieces of sheet that the map supports and with pieces that it does not.

**Result.** No: they met in 25.6, 25.0 and 24.1 % of the places, and chance gives about 30 %.

**Limits.** A short fit without hand tracing; our settings.

<a id="growing-on-from-a-finished-patch"></a>
### 1.19 Growing on from a finished patch

*27 November 2026 · did not work · counted: once*

**Question.** Does VC3D find more good sheet if it grows on from a finished patch?

**What we did.** It grew on from patches on the sheet, from patches half a step beside it, and from points in empty space.

**Result.** All of them grew about as much, 5.6x the usual surface from beside the sheet and 5.40x from empty space. So the gain comes from the tool's stop rule and says nothing about right sheets.

**Limits.** Two slabs of PHerc 0211.

**For others.** Also start from nowhere: if that gains as much, the gain means nothing.

<a id="starting-along-the-lean"></a>
### 1.20 Starting along the lean

*27 November 2026 · did not work · counted: once*

**Question.** Do sheets grow better if the first patch already leans as the papyrus does?

**What we did.** Starts were laid along the lean seen in the scan and grown with VC3D.

**Result.** No: they gave 0.45x the connected surface of normal starts, because the grower follows the map, and the map stands too upright.

**Limits.** PHerc 0211 only.

<a id="the-outer-turns-are-harder"></a>
### 1.21 The outer turns are harder

*27 November 2026 · worked in part · counted: once*

**Question.** Do our strips of the outer third pass as often as those further in?

**What we did.** 352 tiles of the outer third of PHerc 0211 were judged by the same AI model.

**Result.** No: 55.1 % passed, against 80 to 93 % further in, and 10.2 % crossed to another sheet.

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="a-pull-to-the-middle-of-the-map"></a>
### 1.22 A pull to the middle of the map

*28 November 2026 · did not work · counted: once*

**Question.** Do grown sheets stay on their sheet if they are pulled to the middle of the map's line?

**What we did.** With our settings VC3D has no such pull beyond about 4 voxels. We built one in and grew one slab again.

**Result.** No: 23 % less surface passed our checks, and 25.0 % of the new tiles crossed to another sheet.

**Limits.** One slab; the judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="a-second-growing-pass"></a>
### 1.23 A second growing pass

*28 November 2026 · did not work · counted: once*

**Question.** Does a second round with more starts bring more usable sheet?

**What we did.** Two zones were grown a second time from other starts, and the new surface was checked for doubled layers.

**Result.** No clear gain in either. In the first, 4.9 % of the new surface lay doubled, with 4.09 % as the limit, and 18.0 % lay close beside another sheet, with 10 % as the limit.

**Limits.** PHerc 0211 only.

<a id="smaller-steps-against-drift"></a>
### 1.24 Smaller steps against drift

*28 November 2026 · did not work · counted: once*

**Question.** Do grown sheets drift less from their sheet with smaller steps?

**What we did.** We compared how much of a grown patch lies 4 to 8 voxels off, far from its start, with long and with short steps.

**Result.** Not measurably: the share fell by 0.22 points, with an error of 0.28, and 1.0 was needed.

**Limits.** Two slabs of PHerc 0211 and the same starts in both; the number is from one of them.

<a id="turning-the-whole-frame"></a>
### 1.25 Turning the whole frame

*28 November 2026 · did not work · counted: once*

**Question.** Does it help to do every step, not only the net, in a turned frame?

**What we did.** A leaning zone went through the chain in a turned frame. A twin went the same way without the turn.

**Result.** The turn added about 2 %. The unturned twin gained just as much, 7.95 against 7.98 cm², so the gain came from how the parts were put together.

**Limits.** One zone; the control with a wrong turn was not finished.

**For others.** Give every new method a twin that differs only in the one thing you test.

<a id="why-faint-papyrus-is-lost"></a>
### 1.26 Why faint papyrus is lost

*28 November 2026 · worked in part · counted: once*

**Question.** Is faint papyrus lost because no surface ever gets there?

**What we did.** 71 places of faint or damaged papyrus were looked up step by step.

**Result.** Mostly the map is empty there (0.451 of the loss). But at a good part of them a grown surface was present and was thrown away for lack of support.

**Limits.** Few places in two slabs.

<a id="cut-away-stacked-pieces"></a>
### 1.27 Cut away pieces that lie on other pieces

*29 November 2026 · stopped · counted: once*

**Question.** Can the doubled area in a trace be removed without harm?

**What we did.** First we dropped whole pieces that mostly lie on a larger one. Then we cut away only the doubled cells, with a random cut of the same size as a control.

**Result.** Dropping pieces hardly helped: the doubled area went from 18.8 to 17.2 %, with 11.1 asked. Cutting cells brought it to 1.3 to 1.8 % for 8 to 9 % of the area, but two of three blocks failed another condition. A repeat on new ground was stopped.

**Limits.** The cut uses the same rule as the measure, so part of the gain is built in.

<a id="do-traces-sit-in-the-middle-of-the-layer"></a>
### 1.28 Do traces sit in the middle of the bright layer?

*29 November 2026 · worked in part · counted: first look*

**Question.** Do traced surfaces lie in the middle of a bright layer, on its face, or beside it?

**What we did.** We averaged the brightness across twenty of our older strips and twenty pieces of HerculeX in each of two tall slabs.

**Result.** All 40 pieces of the tracer sit on the bright middle. Of our 40 older strips 32 do; the other 8 lie 7 to 15 voxels off.

**Limits.** On a layer does not mean on the right layer.

<a id="does-the-tracer-keep-count-inside-a-piece"></a>
### 1.29 Does the tracer keep count inside a piece?

*29 November 2026 · worked in part · counted: first look*

**Question.** Is the tracer's own count right inside one traced piece, and from piece to piece?

**What we did.** Where a sheet crosses the start ray of the roll its number must change by one. We checked every surface edge across that ray, inside the pieces of HerculeX and between them, in five slabs.

**Result.** Inside a piece 99.97 to 100 % of the edges had the right step. Between pieces almost none had, 0.003 to 0.019.

**Limits.** The check sees only the start ray. It can't see a piece that slides onto the next sheet elsewhere.

**Later.** The same day 32.8 % of the traced area of one slab was found in pieces that switch to a neighbouring sheet.

**For others.** Trust the tracer's count inside a piece more than between pieces, and still look for slides.

<a id="how-far-round-do-pieces-reach"></a>
### 1.30 How far round the roll do traced pieces reach?

*29 November 2026 · worked in part · counted: once*

**Question.** How much of the traced area lies in pieces that go once round the roll?

**What we did.** Only inside a piece was the count steady, so we measured how far round each piece reaches: in one block, then in four tall slabs with both maps.

**Result.** 6.3 % of the traced area with surface-m7 and 3.6 % with atlas-mini-h. In the first block the middle piece reached 122 to 134 degrees; a lap needs 360.

**Limits.** Pieces were cut where they jump nine voxels or more. Smaller slides were still in them.

**For others.** Measure how long your pieces are before you build a count on them.

<a id="where-does-traced-area-go"></a>
### 1.31 How much traced area survives simple rules?

*29 November 2026 · worked in part · counted: once*

**Question.** How much of what the tracer finds is left after simple rules for size, stretch and jumps?

**What we did.** HerculeX traced four tall slabs on atlas-mini-h. We cut the pieces at jumps and dropped those that were too small or stretched.

**Result.** A quarter. Of 1,356.7 cm² traced, 334.9 cm² (24.7 %) were left. Small pieces made nearly all of the loss, 74.6 %.

**Limits.** Whether the kept pieces lie on the right sheet was not checked.

**For others.** Join small pieces before you throw small pieces away.

<a id="lower-the-merge-vote"></a>
### 1.32 Let the tracer join pieces with fewer votes

*29 November 2026 · did not work · counted: once*

**Question.** Do pieces get longer if the tracer joins them with fewer votes?

**What we did.** HerculeX asks for a number of equal votes before it joins two pieces. We lowered it from 6 to 4 in one tall slab.

**Result.** No. The area in pieces that go once round went from 5.42 to 5.39 % with one map and from 3.13 to 3.33 % with the other.

**Limits.** One slab, one other value.

<a id="look-for-a-sheet-in-a-double-gap"></a>
### 1.33 Look for a missing sheet in a double gap

*29 November 2026 · not shown · counted: once*

**Question.** If the gap between two known sheets is twice the usual spacing, is there a sheet inside it?

**What we did.** In one tall slab we took every gap at least twice as wide as the spacing nearby and searched the scan only there, where the missing sheet should lie.

**Result.** Sheets of 21.64 cm² stood out in the scan, 4.76 % of the slab. For 9.01 cm² nothing was seen. For 31.0 cm² the scan showed more layers than the rule allows, which puts the rule in doubt.

**Limits.** Nobody checked the found layers against a truth.

<a id="a-price-for-skipping-a-layer"></a>
### 1.34 Make it dearer for the tracer to skip a layer

*29 November 2026 · worked in part · counted: once*

**Question.** Does HerculeX skip fewer sheets on atlas-mini-h if skipping a layer costs more in its solve?

**What we did.** First a price that counts only where the map shows nothing between, then the tracer's own setting for all places. Both were tried on practice blocks, then one of them on a deciding block.

**Result.** It helped, but not enough. On the deciding block the wrong steps fell from 28.0 to 2.95 %, while surface-m7 has 0.49 % there without any change. On practice blocks both ways gave the same result, so the plain setting is enough.

**Limits.** Right means the order of sheets that surface-m7 shows, which favours surface-m7. The pieces got shorter.

**Later.** All later runs on atlas-mini-h kept the higher price.

<a id="silent-slides-inside-pieces"></a>
### 1.35 Pieces that slide onto the next sheet unseen

*29 November 2026 · worked in part · counted: once*

**Question.** Do traced pieces slide onto the neighbouring sheet without a sign?

**What we did.** The tracer cuts a piece where it jumps nine voxels or more. We looked at smaller jumps in the scan itself, and at pieces that meet themselves before a lap is full.

**Result.** Yes. Small jumps of about 7 voxels lead from one bright layer (133) to another (128) with a dark gap (91) between. Pieces with such a switch hold 32.8 % of the traced area of one tall slab. They are 16 % of the pieces.

**Limits.** One slab, traced on atlas-mini-h. A switch of layer is a switch of turn only if one layer is one turn.

**For others.** A jump limit wider than the spacing of touching sheets lets slides pass.

<a id="crop-around-known-strips"></a>
### 1.36 The tracer sees only the neighbourhood of known strips

*28 to 29 November 2026 · worked in part · counted: once*

**Question.** Does the tracer count better when it sees only the blocks around strips we already have?

**What we did.** HerculeX got only the small blocks around our own strips, first on one clean piece, then in nine tall slabs of the scroll. We compared its steps from sheet to sheet with ours.

**Result.** On the clean piece its wrong steps fell from 20.9 % to 2.3 %. Over the slabs it beat our old strips in one only (9.3 against 29.2 %). In two it did about as well, in four worse, and two had too few pairs.

**Limits.** Right means: the order of sheets that the surface map shows. A fault in the map is not seen.

**For others.** The tracer's skips came from far pieces pulling on the solve, not from the map at that spot.

<a id="why-do-pieces-end"></a>
### 1.37 Why do traced pieces end?

*29 November 2026 · worked in part · counted: once*

**Question.** What ends a traced piece: the map, the tracer, or the edge of the block?

**What we did.** Every edge point of the pieces in twenty-four runs over four tall slabs got the first cause that fits, in a fixed order.

**Result.** In 36 % (surface-m7) and 48 % (atlas-mini-h) the sheet goes on and the tracer has given it to another piece. In 32 and 25 % the map ends. The top and bottom of the slab make 17 and 15 %, the edge of the block 14 and 12 %.

**Limits.** The order of the causes was fixed by us; an edge point can have two.

**For others.** The largest cause is the tracer's own cutting, not missing map.

<a id="where-is-the-untraced-papyrus"></a>
### 1.38 Why is papyrus that the map shows not traced?

*29 November 2026 · worked in part · counted: once*

**Question.** Of the sheets that the surface map shows, how much was traced, and why was the rest not?

**What we did.** In four tall slabs every crossing of surface-m7 without a trace beside it got the first cause that fits, in a fixed order.

**Result.** 51.2 % was traced. 44.6 % lay outside the blocks we had given to the net and the tracer. Inside those blocks 91 to 94 % was traced.

**Limits.** Only sheets that surface-m7 shows were counted. Traced does not mean on the right sheet.

**For others.** Before you improve a tracer, check how much of the papyrus it was ever shown.

<a id="does-the-tracer-add-layers-further-out"></a>
### 1.39 Does the tracer add layers further out?

*1 December 2026 · worked in part · counted: first look*

**Question.** Does HerculeX trace more layers per bright layer of the scan in the outer turns than inside?

**What we did.** Along lines across the stack we counted the bright layers of the scan and the traced layers, from near the centre to the rim of one tall slab, for both surface maps.

**Result.** No. With atlas-mini-h there are 1.03 traced layers for each bright layer near the centre and 1.03 at the rim, with surface-m7 0.89 and 0.83.

**Limits.** Per bright layer, not per turn.

<a id="trace-most-of-the-roll-in-one-grid"></a>
### 1.40 Trace most of the roll in one grid of slabs

*1 December 2026 · worked · counted: once*

**Question.** Can HerculeX trace whole slabs of PHerc 0211 over the full width, with overlaps, on one Mac?

**What we did.** The slabs were cut in one grid with an overlap and traced one after another on surface-m7, some also on atlas-mini-h.

**Result.** Yes. One tall slab, for example, gave 1333.5 cm² of traced surface in 5422 seconds.

**Limits.** The overlap is counted twice in this area. Traced does not mean numbered.

Told at length on the page *pherc0211-sheets*.

<a id="trace-a-sheet-twice-round-in-one-cut"></a>
### 1.41 Trace one sheet twice round in one cut

*1 December 2026 · did not work · counted: once*

**Question.** Can a program follow one sheet for two laps inside a single cut, to measure the width of a turn further out?

**What we did.** A follower of the bright ridge started on a public sheet traced by hand. It had to stay on it before we would use it further out. One revision was allowed.

**Result.** No. Only 3 to 10 % of its way lay within 4 voxels of the sheet; 85 % was asked. The revised one held longer but never a whole lap. The hand-traced sheet itself gives 19.5 voxels a turn along the ray there.

**Limits.** Three cuts of one slab.

**For others.** The sheets are bowls joined at sharp bends. A follower holds the bowls and runs off at the bends.

<a id="keep-smaller-pieces"></a>
### 1.42 Letting the tracer keep smaller pieces

*3 December 2026 · worked in part · counted: once*

**Question.** Do the weak slabs become usable if the tracer keeps smaller pieces?

**What we did.** HerculeX (Adam Betka's public tracer) drops pieces of fewer than 48 points. We lowered this one setting to 16 and traced two weak slabs and one good slab of PHerc 0211 again. The goals were written down first.

**Result.** It does no harm but is not enough. Every old point and piece stayed the same (4235284 of 4235284 points in the good slab). True holes fell from 0.110 to 0.061 and from 0.106 to 0.058 of the layers, but in the good slab from 0.0126 to 0.0052, so the weak ones stay far behind and missed their goals.

**Limits.** Three slabs of one scroll. Pieces that join two layers are not mended by this setting.

**For others.** Lowering the smallest piece size only adds pieces, but their numbers change, so don't mix old and new piece numbers.

<a id="most-missed-layers-were-not-missing"></a>
### 1.43 Most missed layers were a fault of our ruler

*3 December 2026 · worked in part · counted: first look*

**Question.** How many layers of the surface map does the trace really miss?

**What we did.** A first measure called a layer missed if no traced point lay within two voxels on the same ray. We measured the same layers of PHerc 0211 again, now by their distance to the nearest traced surface in space.

**Result.** Of the layers called missed 82-93 % lie at most 2 voxels from a traced surface. What stays are true holes; in the weak slabs they are 8.4-8.7 times as frequent as in a good one.

**Limits.** A few slabs of one scroll, traced with our settings.

**For others.** Traced points lie several voxels apart, so measure to the surface they span, not to the nearest point.

<a id="start-a-broken-trace-again"></a>
### 1.44 Starting a broken sheet trace again

*3 December 2026 · did not work · counted: once*

**Question.** Does a sheet trace get further if it is started again where it broke off?

**What we did.** The Challenge team's sheet tracer often stops where the sheet is lost for a moment. We changed our copy so that it goes back to the last good row and starts again. Old traces of PHerc 0211 were repeated first, then a new round was traced with it and, for comparison, without it.

**Result.** It gained little and was taken out again. A restarted trace won a median of 3-5 rows and mostly broke off once more. Of the 40 changed traces that could be judged, 30 stayed on one sheet with the change and 32 without; the whole round reached 0.800, where 0.867 was asked.

**Limits.** Most of the miss comes from hard starting places, not from the change.

**For others.** Repeat old traces with the changed tool first: everything outside the change should stay identical, and here it did.

<a id="two-tracers-in-the-outer-turns"></a>
### 1.45 Two public tracers in the outer turns

*3 December 2026 · worked in part · counted: first look*

**Question.** How far do two public tracing tools get in the outer turns, and do they stay on their layer?

**What we did.** We started two tools of the Challenge team from the same 28 places in the outer part of PHerc 0211: the sheet tracer, which follows a sheet step by step, and GrowPatch in VC3D, which grows a patch. We measured how far each got and how often its surface jumps.

**Result.** The sheet tracer mostly stayed on its layer but broke off early: 34 of 56 halves ended after a median of 14 steps. GrowPatch reached 116-176 degrees round the roll, but the further out, the more often it jumped; 6 of 28 patches jumped a great deal.

**Limits.** Our own settings, one flattened roll: our use may be the reason. Whether a trace lies on the right turn was not asked.

**For others.** Watch for sudden changes of slope in a grown patch; they show jumps without any answer key.

<a id="why-layers-are-missed-at-the-ends"></a>
### 1.46 Why more layers are missed at the scroll's ends

*3 December 2026 · worked in part · counted: first look*

**Question.** Why does our trace miss more layers of the surface map near the two ends of the scroll?

**What we did.** In several slabs of PHerc 0211, some of them good ones for comparison, we took layers of the public surface map that our trace with HerculeX (Adam Betka's public tracer) had not covered, and sorted each by its cause.

**Result.** True holes, with no traced surface near in any direction, are 6.6 times as frequent at the lower end as in the good slabs and 11 times at the upper end. Much of the surface is found there but falls into small pieces: there are 3-5 times more cuts at branchings. In the good slabs 95 % of the missed layers have a traced surface within 6 voxels.

**Limits.** One thin layer in each of a few slabs, with our settings of the tracer. The order in which causes are tried affects their shares.

**For others.** Before you blame a tracer for missing layers, look for its surface in all directions, not only along one ray.

<a id="stricter-votes-for-joining"></a>
### 1.47 Joining pieces only when all votes agree

*3 to 4 December 2026 · did not work · counted: once*

**Question.** Do fewer pieces run over two layers if the tracer joins them only by unanimous votes?

**What we did.** HerculeX (Adam Betka's public tracer) joins small patches by votes. We raised the votes it needs from 6 to 8 and traced two weak slabs and one good slab of PHerc 0211 again, with four goals written down first.

**Result.** Only 1 of 4 goals was met, the one that nothing gets worse. The share of the area in pieces that run over two layers fell only from 0.564 to 0.536 and from 0.309 to 0.281. A later stage of the tracer joined many of the patches again.

**Limits.** Three slabs of one scroll, with our settings; the reason given is our reading of the numbers.

**For others.** Where two layers have got the same turn already, stricter joining can't part them; the turn has to be right before the joining.

<a id="settings-slab-by-slab"></a>
### 1.48 The best tracer settings differ from slab to slab

*3 to 4 December 2026 · worked in part · counted: once*

**Question.** Can simple settings of the tracer make the ends of the scroll fit for counting?

**What we did.** We traced slabs near both ends of PHerc 0211 again with several mixes of settings of HerculeX (Adam Betka's public tracer). Each new trace was measured with the same unchanged rule for looking fit for counting.

**Result.** In the lower part the share that looks fit rose from 24.4 to 35.7 %. In the upper part the same mix made every further slab worse, one of them from 0.552 to 0.181. So we kept the old trace wherever a new one was not better, and got only 16.4 % there.

**Limits.** Fit means that a slab looks like the part where counting worked, not that a number there is right. Only some of the slabs were traced again.

**For others.** Don't take one mix for a whole scroll: trace, measure, and keep the old trace unless the new one is better.

<a id="band-that-looked-badly-traced"></a>
### 1.49 A band that only looked badly traced

*5 December 2026 · worked in part · counted: once*

**Question.** Why did our map show broken tracing in one band of the roll?

**What we did.** We measured the tracing there without the map program, and traced one slab again with a mended centre line.

**Result.** The tracing was no worse than elsewhere in that part. The centre line we use jumps by 1,700 voxels within 14 planes there, and the map program stumbled over it: with the axis taken plane by plane the covered share rose from 0.23 to 0.69. The new tracing changed nothing (true holes 12.9 and 13.1 %).

**Limits.** Measured on slabs of one band of one scroll. The files of this test are gone; the numbers come from our notes of those days.

**Later.** We first took the jump for a slip; later we saw that the two points sit on two different structures in the scan, which lie apart there.

**For others.** If a map shows broken data, test first what the map itself is built on.

<a id="what-is-missing-in-the-top-part"></a>
### 1.50 What the tracer leaves out in the top part

*5 December 2026 · worked in part · counted: once*

**Question.** How much does the tracer leave out in the top part of PHerc 0211, and can settings mend it?

**What we did.** We counted the places where a layer of the surface map has no traced piece. Then we tried other settings of HerculeX (Adam Betka) and changed versions of the surface map on small blocks.

**Result.** 9-16 % of the layers are missing in every slab of the top part, 1.4-3.9 % in the middle part. About 85 % of these gaps had been traced but fell into pieces too small to count. Only a lower limit for the size of a piece helped; it halved the gaps.

**Limits.** The settings were tried on small blocks only. Our use of the tracer may be the reason for some of the gaps. The files of this test are gone; the numbers come from our notes of those days.

<a id="sheet-tracer-does-not-climb"></a>
### 1.51 A sheet tracer that walks round, not up

*6 December 2026 · did not work · counted: once*

**Question.** Can the Challenge team's sheet tracer be made to walk up and down the roll?

**What we did.** We started it on fronts that lie across the roll, so that it had to go up or down. Before, its fronts had stood upright and it went round the roll.

**Result.** Not in our use. All 32 halves stopped after 0-9 steps. With upright fronts the middle value had been 41 steps.

**Limits.** The new fronts were also shorter, which may add to it. Our use may be the reason.

**For others.** Place starts at every height you want to reach.

<a id="following-one-bright-line-up"></a>
### 1.52 Following one bright line up the roll

*6 December 2026 · did not work · counted: once*

**Question.** Can a sheet be followed upward in the scan by always taking the brightest point nearby?

**What we did.** In 25 cuts along the height we started on sheets known at both ends and followed the brightest line.

**Result.** Rarely. It ended within 3 voxels of its own sheet in 16.3 % of the cases, going straight up in 3.6 %.

**Limits.** Flat cuts only; a sheet that leaves the cut is lost.

<a id="seven-settings-of-a-tracer"></a>
### 1.53 Seven tracer settings in the crushed part

*7 December 2026 · did not work · counted: once*

**Question.** Can other settings of the tracer give larger pieces where the roll is crushed?

**What we did.** In the crushed middle of PHerc 0211 our traced pieces are several times smaller than elsewhere. We ran HerculeX, Adam Betka's public tracer, with seven changed settings on one slab there. We measured the size of the pieces and how far turn numbers could be carried into the slab.

**Result.** None of the 7 settings passed. The pieces grew at most 1.11 times where 2 times was asked, and the first step into the slab reached at most 0.30 of it where 0.6 was asked. The share of doubled layers stayed the same throughout, so the cause lies in the surface map the tracer is given, not in the tracer.

**Limits.** One slab, our own settings.

**For others.** If no setting changes the fault, look at the input.

<a id="three-tries-to-fill-the-holes"></a>
### 1.54 Three tries to fill the holes in the tracing

*8 December 2026 · did not work · counted: once*

**Question.** Can the missing sheets be traced if the traced ones are taken out of the map first?

**What we did.** In one part of one slab we wiped the traced layers from the surface map and ran HerculeX (Adam Betka) on what was left. Then we tried two of the growers of VC3D from the edges of the holes.

**Result.** Hardly. The second run of HerculeX filled 0.060 of the missing surface. The first grower filled 0 and the second 0.029, where 0.30 had been asked for.

**Limits.** One part of one slab, with settings of our own; our use may be the reason.

**For others.** What is left of the map in such holes is scraps, not sheets that the tracer overlooked.

<a id="bring-back-the-small-pieces"></a>
### 1.55 Bringing back pieces that were thrown away

*11 December 2026 · worked in part · counted: once*

**Question.** How much papyrus is gained if the points that the tracer drops as too small are joined into pieces again?

**What we did.** We joined the dropped points by distance and direction alone and kept pieces of the usual smallest size.

**Result.** It gave 102,498 pieces and 88.1 cm2 of new area.

**Limits.** The pieces are under a millimetre long as a rule, too small to be numbered. Most of the ground they cover had been traced already.

<a id="does-a-better-centre-give-better-pieces"></a>
### 1.56 Does a corrected centre line give better pieces?

*11 December 2026 · did not work · counted: once*

**Question.** Where our centre line jumps, does the tracer HerculeX give longer pieces with a corrected line?

**What we did.** We traced one slab three times: with the line in use and with two others, all about 2,000 pixels apart. The first run had to give exactly the old result.

**Result.** It did, to the last byte. The other two lines gave 12,229 and 12,263 pieces instead of 11,864 and no longer ones, so the tracing hardly notices the centre.

**Limits.** One slab, and which line is right there is not known. Turn numbers and radii that are reckoned from the centre do change.

**For others.** Settle the centre for the numbering and not for the tracing: the pieces stay almost the same.

<a id="follow-the-innermost-turns"></a>
### 1.57 Following the innermost turns through the scroll

*11 December 2026 · did not work · counted: first look*

**Question.** If we follow the innermost turns in small steps from a known centre below and from one above, do the two tracks meet?

**What we did.** A program stepped along the scroll and kept to the point around which the sheets close best, within a small ring. One track ran down, one up, and each was checked by running it backwards.

**Result.** They did not meet: at their closest they were 928 pixels apart. Running back missed the start by 181-640 pixels.

**Limits.** Small steps can't follow a centre that jumps, so this does not say which track is right.

<a id="why-papyrus-stays-untraced"></a>
### 1.58 Why part of the papyrus stays untraced

*11 December 2026 · worked in part · counted: once*

**Question.** What does our tracing leave out, and why?

**What we did.** On thousands of rays we compared the lines of the surface map with our traced points and sorted every line without a trace by cause. Then we checked by tracing three small parts of the scroll again.

**Result.** The first count gave 2,377 cm2 without a trace, but 475-690 cm2 of it was traced after all and only missed by our way of counting. Of the rest, the largest part lies where sheets touch or run together (752 cm2), the next was found by the tracer and then thrown away as too small (568 cm2).

**Limits.** The tracer is HerculeX with our settings. The areas rest on the public surface map, so papyrus that the map misses is not in them.

**Later.** One day later most of the layers counted outside our outermost turns proved to be drawn in empty air.

**For others.** Test your census against a plain re-run before you believe a gap.

<a id="why-the-tracer-stops-at-folds"></a>
### 1.59 Why the tracer stops at the folds

*11 December 2026 · worked in part · counted: once*

**Question.** What makes the pieces of the tracer end at the folds of the flattened roll?

**What we did.** We compared the ends of pieces at the folds with ends elsewhere: how the surface bends, how far the next piece lies, and which way its normal points. The tracer is HerculeX, which turns every normal away from the centre line.

**Result.** Bend and gap were the same as elsewhere. But the next piece had its normal turned over in 25 % of the cases at folds and in 6 % elsewhere, and across such a flip the tracer never links.

**Limits.** We used one version of HerculeX with our own settings, on one strongly flattened roll.

**For others.** A rule that is right everywhere else, normals point outward, can fail exactly at the folds.

<a id="attach-the-lost-points-to-known-pieces"></a>
### 1.60 Attaching lost points to known pieces

*12 December 2026 · did not work · counted: once*

**Question.** Can small groups of points that the tracer had dropped be attached to a known piece and take over its turn number?

**What we did.** A group was attached if it lay in the plane of a piece, close by, with the same direction and one common step in the tracer's own count. As a control we pushed all dropped points seven pixels off their sheet and ran the same rule.

**Result.** The pushed points passed more often than the real ones: 386 k against 342 k in one slab. So attaching proves nothing, and the 112.4 cm2 won in this way count only as covered ground.

**Limits.** The control was run in three slabs.

**For others.** Push your points off the sheet and see whether the rule still says yes.

<a id="one-tracer-on-two-scrolls"></a>
### 1.61 The same tracer on two scrolls, side by side

*12 December 2026 · worked in part · counted: once*

**Question.** Does the same tracer get further on PHerc 1447 than on PHerc 0211?

**What we did.** We ran HerculeX (Adam Betka) with one setting on the public surface map of both scrolls and counted how many of the map's layers end up in pieces of 1 cm² or more.

**Result.** At the places we compared it got further on PHerc 1447: .68 of the layers lie in pieces of 1 cm² or more, against .30 on PHerc 0211.

**Limits.** Two places on PHerc 1447, one day, one tracer, one surface map, two kinds of scan. A piece that hops to the next sheet counts as good here.

Told at length on the page *which-scroll-looks-looser*.

<a id="continue-a-hand-made-sheet-by-program"></a>
### 1.62 Continuing a hand-made sheet by program

*13 December 2026 · worked in part · counted: once*

**Question.** Can a hand-made sheet be continued up and down by a program without losing the sheet?

**What we did.** We let the edge tool of VC3D (Challenge team) follow the public surface map from two parts of a known sheet, and after each step grew back to the start to see whether the same sheet came out. Columns that failed were given up.

**Result.** Downward it went 13.1 mm and 11.2 mm, upward it stopped at 3.7 mm and 5.6 mm. Where the new part meets another hand-made sheet, the ink maps of both agree (.79 and .76).

**Limits.** The start is a public sheet that priyankaranke traced by hand, in a well traced part of the roll. We first moved its edges onto the public surface map.

**For others.** Growing back to the start after every step is a cheap way to notice a jump.

<a id="tracing-against-a-known-sheet"></a>
### 1.63 Our tracing chain against a known sheet of PHerc 0139

*22 December 2026 · worked in part · counted: first look*

**Question.** Does the way we traced PHerc 0211 find a sheet of PHerc 0139 that others have already laid?

**What we did.** HerculeX (Adam Betka's public tracer) ran on the public surface map with our settings for PHerc 0211, and our program built strips from it. Only then were they held against the public sheet.

**Result.** In one window 84.5 % of the papyrus was found within 4 voxels, with 0 jumps in 2,211 pairs of neighbouring points. On one strip 12 % of the area lay over 5 voxels off without a jump.

**Limits.** One of three planned windows, on an easy flat side; nobody checked it. Our settings may not be the best for the tracer.

<a id="lost-the-layer-or-no-layer-there"></a>
### 1.64 Did our program leave its layer, or was none there?

*25 December 2026 · not shown · counted: once*

**Question.** On PHerc 1545 neighbouring bits of our sheets lie at different depths: did the program leave a layer, or are there no layers to follow?

**What we did.** The shift between neighbouring tiles was taken from the raw greys alone. Round any square of tiles these shifts must add up to nothing if a real layer is followed. PHerc 0139 was the control, and shuffled tiles gave the level of chance.

**Result.** Can't tell. The loops closed in .66 of the cases on PHerc 0139 (.45 with shuffled tiles) and in .41 (.29) on those of our squares of PHerc 1545 that count. A second measure, how well a repair works, was taken back, because squares emptied of all layers looked mended too.

**Limits.** Few squares of one scroll, and half of the rule leaned on the measure that was taken back.

**For others.** Never judge a repair on points that touch those it was found on: there even squares without layers rose from .14 to .30.
