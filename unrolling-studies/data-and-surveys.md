# 12. Data and surveys

19 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 12.1 | [How much papyrus is in PHerc 0211?](#how-much-papyrus-is-in-pherc-0211) | About 1.03 m² by turns, 0.85 to 1.21, and up to 1.99 m² by the cross-section. | worked in part | first look |
| 12.2 | [How much papyrus has come loose?](#how-much-papyrus-is-loose) | Hardly any: in one part 99.92 to 99.98 % of the papyrus hangs together in one body. | worked in part | once |
| 12.3 | [What is left when leaning is dealt with](#what-is-left-in-leaning-blocks) | In 13 of them (61.9 %) the papyrus is too faint or shows no sheets, 6 are folds or crumples, and a finer turn could help only 1. | worked in part | once |
| 12.4 | [Where the outer third loses sheet](#where-the-outer-third-loses) | Leaning sheets cost 21.3 % of the loss, folds and crumples 19.0 % and faint papyrus 15.9 %. No single cause leads. | worked in part | once |
| 12.5 | [Where the sheets get lost](#where-the-sheets-get-lost) | Of 1,420.3 cm² lost, 46.4 % went where the sheets lean, 12.9 % at folds and 10.9 % where the papyrus is faint or damaged. | worked in part | once |
| 12.6 | [How askew do the sheets of a flattened roll lie?](#sheets-lie-askew) | By about 40 degrees. On 72 to 81 % of the points the distance from the centre changes by more than 4 voxels per degree. | worked in part | first look |
| 12.7 | [How much does one sheet bend over a few voxels?](#how-much-does-one-sheet-bend) | Points 8 to 10 voxels apart differ by at most 25.0 degrees in 99.9 % of the cases. Bends tighter than a radius of 20 voxels are about as rare. | worked in part | first look |
| 12.8 | [How much of the scroll had a checked turn number](#how-much-had-a-sure-number) ◊ | In the middle part of the height 5.5 % of the traced points had a checked number, 9.9 % a draft and 84.5 % none. Near the centre 40.1 % were checked, in the next ring outward 2.4 %. The lower and upper parts had none. | worked in part | once |
| 12.9 | [Which parts of the scroll look fit for counting?](#where-the-scroll-looks-countable) | In the middle part 64 % of the traced area looks ready, in the lower part 24 % and in the upper part 15 %. Near the centre the shares are 95, 41 and 39 %. In one stretch of the upper part our trace had found only 0.23-0.51 of the layers in the surface map. | worked in part | first look |
| 12.10 | [Traced area when each place counts only once](#count-each-place-once) | Counted once, the strips have 0.66 of the area that simple adding gives. The finished surfaces of 9 December came to 502.8 cm² instead of 808.12 cm². | worked in part | once |
| 12.11 | [A part of the scroll that our programs had skipped](#a-part-of-the-scroll-we-had-forgotten) | The forgotten part holds 382 cm2 of traced papyrus. Links reached only 17.4 cm2 of it within four steps without contradiction, and 288.3 cm2 with contradicting numbers. | stopped | once |
| 12.12 | [At how many heights is the core round?](#where-the-scan-shows-a-round-core) | That worked at 8 of 75 heights. Elsewhere the core is a stack of flat lenses without a ring. | worked in part | once |
| 12.13 | [Checking the centre line by the scroll's outline](#check-the-centre-line-by-the-outline) | In one stretch it does not: the centre line jumps by 1,127 and 1,814 pixels while the outline moves by 17 and 93. Two tracks of the core, one from below and one from above, did not agree on where it really is there. | worked in part | once |
| 12.14 | [Finding the roll's centre by counting layers both ways](#centre-from-counting-layers) | The first sign turned out to measure only how far a point lies from the middle of the outline. The second told 86 % of the wrong points from the right one, and 90 % had been asked. | did not work | once |
| 12.15 | [Finding the roll's centre from the sheets' normals](#centre-from-the-sheets-normals) | At all seven known heights it was right (MET 7 / 7). At the eleven heights in question it pointed to a place 1,050-2,420 pixels away from one candidate track and 1,640-2,370 from the other, near the middle of the squeezed cross-section, so it decides nothing. | did not work | once |
| 12.16 | [What changes if the centre line is wrong?](#what-hangs-on-the-centre-line) | In the slab that we had also traced again 0.51 or 0.54 of the points would fall into another ring and 0.93 or 0.90 into another sector, depending on the centre. The traced pieces themselves stay. | worked in part | once |
| 12.17 | [How much laid papyrus did we already have?](#surface-already-on-disk) | About 1,890 cm² beyond the set that was in use. An older figure of 7,516 cm² was loose points, not surfaces. | worked in part | once |
| 12.18 | [Do the public loops of PHerc 0139 join up?](#do-the-public-loops-join-up) | Mostly yes: one edge of a loop lies on the loop before, the other on the loop after it. | worked in part | first look |
| 12.19 | [Two public loops on the same papyrus](#two-public-loops-on-one-papyrus) | Not always. On two of them loops 45 and 46 lie within 4 voxels of each other on .98 and .89 of the ground, so the step to the loop after them jumps a sheet there. | worked in part | twice |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="how-much-papyrus-is-in-pherc-0211"></a>
### 12.1 How much papyrus is in PHerc 0211?

*26 November 2026 · worked in part · counted: first look*

**Question.** How large would PHerc 0211 be if it were laid flat?

**What we did.** Two estimates: turns times their length, and the area of the cross-section divided by the usual spacing.

**Result.** About 1.03 m² by turns, 0.85 to 1.21, and up to 1.99 m² by the cross-section.

**Limits.** An estimate; the two ways differ by nearly a factor of two.

<a id="how-much-papyrus-is-loose"></a>
### 12.2 How much papyrus has come loose?

*27 November 2026 · worked in part · counted: once*

**Question.** Are there loose flakes in PHerc 0211 that would need tracing of their own?

**What we did.** We counted connected bodies of papyrus in the scan, in slabs of four parts of the scroll.

**Result.** Hardly any: in one part 99.92 to 99.98 % of the papyrus hangs together in one body.

**Limits.** Seen at a coarse step, inside slabs only.

<a id="what-is-left-in-leaning-blocks"></a>
### 12.3 What is left when leaning is dealt with

*27 November 2026 · worked in part · counted: once*

**Question.** Why do some leaning blocks stay bad even in a turned scan?

**What we did.** An AI model looked at 21 such blocks and gave each one cause.

**Result.** In 13 of them (61.9 %) the papyrus is too faint or shows no sheets, 6 are folds or crumples, and a finer turn could help only 1.

**Limits.** A look, not a measurement.

<a id="where-the-outer-third-loses"></a>
### 12.4 Where the outer third loses sheet

*27 November 2026 · worked in part · counted: once*

**Question.** What costs most papyrus in the outer third of PHerc 0211?

**What we did.** The same count of losses for the outer third of four slabs.

**Result.** Leaning sheets cost 21.3 % of the loss, folds and crumples 19.0 % and faint papyrus 15.9 %. No single cause leads.

**Limits.** Air next to the scroll's holder is partly counted as papyrus.

<a id="where-the-sheets-get-lost"></a>
### 12.5 Where the sheets get lost

*27 November 2026 · worked in part · counted: once*

**Question.** At which step, and why, does papyrus of PHerc 0211 fail to reach the flat strips?

**What we did.** In two slabs we followed random points of the papyrus through every step and gave each loss a cause.

**Result.** Of 1,420.3 cm² lost, 46.4 % went where the sheets lean, 12.9 % at folds and 10.9 % where the papyrus is faint or damaged.

**Limits.** Two slabs; the causes were given by an AI model's look.

**For others.** Count the losses by cause first; ours pointed at the lean, which nobody had on the list.

<a id="sheets-lie-askew"></a>
### 12.6 How askew do the sheets of a flattened roll lie?

*29 November 2026 · worked in part · counted: first look*

**Question.** How far do the sheets of PHerc 0211 lean away from a circle round the centre line?

**What we did.** At every traced point in five slabs we took the angle between the sheet and the circle through that point.

**Result.** By about 40 degrees. On 72 to 81 % of the points the distance from the centre changes by more than 4 voxels per degree.

**Limits.** Measured on the tracer's points.

**For others.** On a flattened roll never match "same distance, next degree". It is the next sheet, on three quarters of the area.

<a id="how-much-does-one-sheet-bend"></a>
### 12.7 How much does one sheet bend over a few voxels?

*29 November 2026 · worked in part · counted: first look*

**Question.** What angle and bend may a join between two pieces have at most, if both are the same sheet?

**What we did.** Inside pieces without jumps we measured the angle between neighbouring points of one sheet and the tightest bends, in one block of PHerc 0211.

**Result.** Points 8 to 10 voxels apart differ by at most 25.0 degrees in 99.9 % of the cases. Bends tighter than a radius of 20 voxels are about as rare.

**Limits.** One block, taken from the tracer's own pieces, so folds that the tracer can't follow are missing.

**For others.** Use measured limits like these for a join test instead of guessed ones.

<a id="how-much-had-a-sure-number"></a>
### 12.8 How much of the scroll had a checked turn number

*3 December 2026 · worked in part · counted: once*

**Question.** How much of the traced surface had a turn number that passed our checks?

**What we did.** On one day we counted over all traced slabs of PHerc 0211 how many surface points had a checked number, a draft number, or none. It is a map of the state of our own work, not a test.

**Result.** In the middle part of the height 5.5 % of the traced points had a checked number, 9.9 % a draft and 84.5 % none. Near the centre 40.1 % were checked, in the next ring outward 2.4 %. The lower and upper parts had none.

**Limits.** Checked means: numbered in our own careful numbering of that day and passed by our own checks; no outside key exists.

**For others.** Draw such a map early: a large traced area can hide how little of it has a number.

<a id="where-the-scroll-looks-countable"></a>
### 12.9 Which parts of the scroll look fit for counting?

*3 December 2026 · worked in part · counted: first look*

**Question.** Which other parts of the scroll look like the part where our counting worked?

**What we did.** We measured the same signs in the lower, middle and upper part of PHerc 0211: clean steps between traced layers, density of the public surface map, and how much of it the trace covers. A zone was called ready if all of them lie in the range of the part where our counting had worked.

**Result.** In the middle part 64 % of the traced area looks ready, in the lower part 24 % and in the upper part 15 %. Near the centre the shares are 95, 41 and 39 %. In one stretch of the upper part our trace had found only 0.23-0.51 of the layers in the surface map.

**Limits.** Looking alike is no proof that counting works there. Part of the rule was added after the first numbers had been seen.

**For others.** Map the quality of the trace over the whole scroll before you plan where to work.

<a id="count-each-place-once"></a>
### 12.10 Traced area when each place counts only once

*8 to 9 December 2026 · worked in part · counted: once*

**Question.** How much smaller is the traced area when each place counts only once?

**What we did.** Traced strips overlap, because neighbouring slabs overlap and some sheets are traced twice. We sorted all strips of PHerc 0211 into small cells and counted each cell once. Then we did the same with our finished surfaces.

**Result.** Counted once, the strips have 0.66 of the area that simple adding gives. The finished surfaces of 9 December came to 502.8 cm² instead of 808.12 cm².

**Limits.** Two sheets closer than one cell are counted as one, so the true area is a little larger. We give no share of the whole scroll, because we have no good measure of its full area.

**For others.** State an area only after each place has been counted once.

<a id="a-part-of-the-scroll-we-had-forgotten"></a>
### 12.11 A part of the scroll that our programs had skipped

*11 December 2026 · stopped · counted: once*

**Question.** When we listed all papyrus without a turn number by cause, was anything missing from the list itself?

**What we did.** We added up the traced area by cause and followed every rest to its source. The largest rest had never been passed on to the numbering, because one list of slabs left it out. We then tried to reach it from the careful numbering next door.

**Result.** The forgotten part holds 382 cm2 of traced papyrus. Links reached only 17.4 cm2 of it within four steps without contradiction, and 288.3 cm2 with contradicting numbers.

**Limits.** The two areas from the links count overlapping slabs twice, the 382 cm2 do not.

**For others.** Add up what your programs did not touch; a gap in a list looks like a hard place.

<a id="where-the-scan-shows-a-round-core"></a>
### 12.12 At how many heights is the core round?

*11 December 2026 · worked in part · counted: once*

**Question.** At which heights does the scan show nested rings from which the centre of the roll can be read?

**What we did.** A program followed closed loops of papyrus in cross-sections all along the scroll and looked for a point inside at least three nested, fairly round loops.

**Result.** That worked at 8 of 75 heights. Elsewhere the core is a stack of flat lenses without a ring.

**Limits.** Our careful numbering can check the centres only loosely, since it begins outside the innermost turns.

**For others.** Find out first at which heights a roll has a centre at all.

<a id="check-the-centre-line-by-the-outline"></a>
### 12.13 Checking the centre line by the scroll's outline

*11 December 2026 · worked in part · counted: once*

**Question.** Does the centre line we used move along the scroll as smoothly as the scroll's own outline?

**What we did.** We drew the outline of the papyrus in cross-sections all along the scroll and compared the movement of its middle with the movement of the centre line from point to point.

**Result.** In one stretch it does not: the centre line jumps by 1,127 and 1,814 pixels while the outline moves by 17 and 93. Two tracks of the core, one from below and one from above, did not agree on where it really is there.

**Limits.** The outline shows jumps, but it can't say where the core is. A slow drift stays unseen.

**For others.** Hold every centre line against the outline before you count turns around it.

<a id="centre-from-counting-layers"></a>
### 12.14 Finding the roll's centre by counting layers both ways

*11 December 2026 · did not work · counted: once*

**Question.** Seen from the true centre the number of layers should be the same in opposite directions; does that find the centre?

**What we did.** We counted layers in opposite directions around candidate points, and as a second sign measured how completely the sheets close round a point. Both had to pass a test on known centres first.

**Result.** The first sign turned out to measure only how far a point lies from the middle of the outline. The second told 86 % of the wrong points from the right one, and 90 % had been asked.

**Limits.** Known centres far from the middle were to be had at one end of the scroll only.

**For others.** Check whether your clever measure is only a simple one in disguise.

<a id="centre-from-the-sheets-normals"></a>
### 12.15 Finding the roll's centre from the sheets' normals

*11 December 2026 · did not work · counted: once*

**Question.** In the upper middle of the scroll the public centre line looks wrong; do lines drawn at right angles to the sheets meet at the true centre?

**What we did.** At each height a program drew a line across every clear piece of sheet and looked for the point where most lines meet. It was first tried at seven heights where the centre is known, with a limit of 300 pixels.

**Result.** At all seven known heights it was right (MET 7 / 7). At the eleven heights in question it pointed to a place 1,050-2,420 pixels away from one candidate track and 1,640-2,370 from the other, near the middle of the squeezed cross-section, so it decides nothing.

**Limits.** Five of the seven known centres lie close to the middle of the cross-section, where almost any method succeeds.

**For others.** Test a centre finder only where the centre is far from the middle of the outline.

<a id="what-hangs-on-the-centre-line"></a>
### 12.16 What changes if the centre line is wrong?

*11 December 2026 · worked in part · counted: once*

**Question.** In the stretch of the scroll where our centre line is doubtful, how much of what we had computed would change with another centre?

**What we did.** For the traced points there we worked out ring and sector anew, once with each of the two other centres that our searches had proposed.

**Result.** In the slab that we had also traced again 0.51 or 0.54 of the points would fall into another ring and 0.93 or 0.90 into another sector, depending on the centre. The traced pieces themselves stay.

**Limits.** Which centre is right there is not known.

**For others.** Do not name pieces by ring and sector while the centre may still move.

<a id="surface-already-on-disk"></a>
### 12.17 How much laid papyrus did we already have?

*21 December 2026 · worked in part · counted: once*

**Question.** How much of PHerc 0211 lay on our disks as finished surfaces before we traced anything new?

**What we did.** We laid the surfaces of earlier weeks over each other and counted every sheet once.

**Result.** About 1,890 cm² beyond the set that was in use. An older figure of 7,516 cm² was loose points, not surfaces.

**Limits.** Nobody had checked that these surfaces stay on one sheet, and papyrus kept aside for tests was still in it.

**Later.** A day later one of the sets was counted again: 2,030 cm² on its own grid are 1,800 cm² when only whole cells count.

**For others.** Say how an area is counted: by points, by grid or by whole cells.

<a id="do-the-public-loops-join-up"></a>
### 12.18 Do the public loops of PHerc 0139 join up?

*27 December 2026 · worked in part · counted: first look*

**Question.** Is the end of one public loop of PHerc 0139 the beginning of the next?

**What we did.** From the public shapes alone we went to both side edges of every loop and measured, straight across the sheet, how far the next loop and the one before lie from there.

**Result.** Mostly yes: one edge of a loop lies on the loop before, the other on the loop after it.

**Limits.** A first look at the shapes, without the scan; no count was written down.

**For others.** The loops can be read as one long sheet, but check each joint.

<a id="two-public-loops-on-one-papyrus"></a>
### 12.19 Two public loops on the same papyrus

*27 December 2026 · worked in part · counted: twice*

**Question.** Do neighbouring public loops of PHerc 0139 always lie on different turns?

**What we did.** Some practice patches of our sheet-laying program kept failing. On four patches we measured how far the public loops lie from one another, straight across the sheet.

**Result.** Not always. On two of them loops 45 and 46 lie within 4 voxels of each other on .98 and .89 of the ground, so the step to the loop after them jumps a sheet there.

**Limits.** One stretch of one scroll; the other loops we measured there lie a sheet or more apart.

**For others.** Before you use two public loops as known neighbours, check that they lie a sheet apart at your place.
