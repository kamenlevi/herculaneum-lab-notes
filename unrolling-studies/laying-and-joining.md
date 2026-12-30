# 6. Laying and joining

44 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 6.1 | [Flattening that only runs with one thread](#flattening-with-one-thread) | With 18 or 4 threads it stopped in the 3rd round. With one thread it finished, and the stretch of the edges went from 0.78-1.59 to 0.92-1.06. | worked | once |
| 6.2 | [A snap that keeps the sheets in order](#an-ordered-snap-to-the-map) | The snap matters most: it lifts the share within three voxels from 36-44 to 72-79 %. In order, 3.1 and 1.3 % of the turns fell together, against 24.9 and 17.1 % with the nearest sheet, at about the same share. | worked in part | once |
| 6.3 | [Moving the surface to the brightest layer](#moving-to-the-brightest-layer) | No: it lost 11 to 17 points of the share within 3 voxels. | did not work | once |
| 6.4 | [Physical rules in the snap](#physical-rules-in-the-snap) | No: the share within three voxels moved by +0.4 points at best and -0.2 at worst. | did not work | once |
| 6.5 | [Snapping finished sheets once more](#snapping-finished-sheets-again) | No: 77.45 instead of 77.76 % within 3 voxels, and 13.51 instead of 12.07 % on the wrong sheet. | did not work | once |
| 6.6 | [Cleaning the edges of flat strips](#cleaning-the-edges-of-strips) | Trimming every edge kept only 59 to 78 % of the area. Dropping all bad cells left holes, and the flattening stretched across them. Dropping only bad cells that touch the edge kept 93.5 to 98.5 %; we took that. | worked in part | once |
| 6.7 | [One sheet in each cell](#one-sheet-in-each-cell) | The area that passed our checks rose from 0.94 to 2.75 cm² in nine test areas. | worked in part | once |
| 6.8 | [A gain that dies on the way](#a-gain-that-dies-on-the-way) | The step itself kept 31 % more, 643.7 instead of 490.5 cm². Of those 153 cm² 37.9 got a number, 12.6 fell in the range of turns we were working on, and 2.5 reached the joined sheets. | worked in part | once |
| 6.9 | [Does a finer flattening sharpen the ink map?](#finer-flattening-of-a-sheet) | It reached 1.11 times and missed the bar. But it kept 26 % more of the sheet. | not shown | once |
| 6.10 | [From numbered pieces to flat sheets](#from-numbered-pieces-to-flat-sheets) | 1,695 cm² of traced cells held 527 cm² of papyrus, the rest was double. In the end 278.2 cm² were flat, 277.2 cm² of it with less than 10 % distortion. | worked | once |
| 6.11 | [The first flat strips of PHerc 0211](#the-first-flat-strips) | 689.84 cm² passed. The number check found 79.99 cm² suspect. A further look showed one number on different sheets, 5 to 18 turns apart. | worked in part | withdrawn |
| 6.12 | [Finding the old place of loose pieces](#where-loose-pieces-belong) | Only 3 of the 12 pieces have one single candidate notch. Their bend doesn't help: they are crumpled to radii of 18-260 voxels, a few near 800-1700, where a turn of the roll there has 1000-2700. | not shown | first look |
| 6.13 | [Why a whole strip of the outer layer was missing](#a-scoring-rule-in-the-export) | All 5,546,701 missing points lay in that strip, 256.4 cm² before overlaps are taken out. The scoring rule had been copied into the program that writes the result. The step itself does no harm: it is the same single turn in 613 of 613 pieces we looked at. | worked in part | once |
| 6.14 | [Choosing between two layers in one cell](#keep-the-layer-that-goes-on) | A first version picked 116 of 117 cells rightly; with the rule to stay empty in doubt the test passed. On PHerc 0211 the outer layer gained 17.81 cm² of surface and the sure inner layer almost nothing. A further rule for larger doubled places reached 91.8 % of the cells where 95 % was asked, and was dropped. | worked in part | once |
| 6.15 | [Do public sheets fill the holes in our tracing?](#public-sheets-in-our-holes) | Together they covered 18.3 cm² of the holes, 0.7 % of the 2,640 cm² we had counted. | did not work | once |
| 6.16 | [Filling a hole between two traced sheets](#fill-a-hole-between-two-sheets) | It filled 0 of 20.46 cm² of holes. Only 6 of 1,370 starting points lay in a gap with one missing sheet; most lay in wider gaps or beside doubled layers. | did not work | once |
| 6.17 | [Laying out traced strips that have no turn number](#strips-without-numbers-to-surfaces) | In one place 3.3 cm² of surface came out of 303.0 cm² of traced strips, in another 6.1 cm² out of 465.2 cm². Most was lost in the joining, where the patches fell into many tiny groups. We had expected 1,900 to 3,000 cm² for the whole scroll; it became 239.413 cm² in 511 surfaces. | worked in part | once |
| 6.18 | [Can surfaces through touching zones be checked?](#surfaces-through-touching-zones) | Of about 690 cm2 nothing could be called checked. In the part with numbers on both sides the two counts agree in only 9.7 % of the area; between normal neighbours they do in 68.7 %. | did not work | once |
| 6.19 | [How exactly can a hidden sheet be placed?](#how-exactly-can-a-hidden-sheet-be-placed) | Half of them lie within 2.01 pixels of the true sheet. But to take in 95 % of them one must allow 0.60 of a layer distance, and 0.5 had been asked; drawing them on from both sides was no better. | test was faulty | once |
| 6.20 | [One surface for every turn, laid by counting layers](#surface-for-every-turn-by-counting) | Of the points of the two hand-made sheets 72 % and 77 % lie within 4 voxels of our surfaces; we had asked for 80 %. Moving our surfaces onto the edge seen in the scan did not help: 65 % and 77 %. | worked in part | once |
| 6.21 | [Laying all turns at once with a graph cut](#all-turns-at-once-by-graph-cut) | We stopped it before any test on practice sheets, because the new surfaces had steps. The worst one in a hundred of their edges was 43 voxels long or longer, against 7.4 in the surfaces we had. | stopped | first look |
| 6.22 | [Do all our pieces face the same way?](#all-pieces-face-the-same-way) | Yes: all 1,055 pieces point outward. One small piece stands nearly edge-on. | worked in part | first look |
| 6.23 | [Why do our surfaces have so many holes?](#why-our-surfaces-have-holes) | Only 22 % is kept. 39 % has no numbered layer at all, and 21 % had been numbered and joined but was then thrown out by a single filter of our own. | worked in part | first look |
| 6.24 | [Why our laid pieces of PHerc 0211 are narrow](#why-pieces-are-narrow) | The traces are narrow: before any cut only 170 of 1,107 cm² lay in full squares of 448 voxels. Joining over gaps of up to 64 voxels would bring 509 instead of 232 cm² into nearly full windows of that size. | worked in part | first look |
| 6.25 | [Bridging a sheet that disappears in a contact](#bridging-a-sheet-that-disappears) | Seldom: it comes out at both ends for .15 [.10, .20] of the missing area, and normal pairs, where nothing should come out, already give .08. Where a bridge is possible, half of the places lie within 1.0 to 1.7 voxels of the real sheet. | did not work | once |
| 6.26 | [Cutting away papyrus shown twice costs readable surface](#what-cutting-away-doubles-costs) | Left whole they have 488 instead of 441 cm² that lie far enough from an edge for our small readers, and 459.2 instead of 391.5 cm² in full squares of 2.4 mm. The cuts had often gone through the middle of wide pieces. | worked in part | once |
| 6.27 | [Do our pieces lie on the surface map?](#pieces-against-the-surface-map) | One family of 113 pieces lies well: 96.6 % of its area within 2 voxels. Of the largest family only two pieces were measured: 57.6 %. A first line of ours, 96.7 % 'for all', was wrong. | stopped | first look |
| 6.28 | [New surfaces, too narrow for letters](#new-surfaces-too-narrow-for-letters) | Of 74.4 cm² only 16.0 are new, and only 2.1 of these lie in full squares of 2.4 mm. | did not work | once |
| 6.29 | [One flat sheet over the gaps](#one-flat-sheet-over-the-gaps) | In part. It gave one flat sheet of 16.1 cm2, but only 65 % of it had a proven turn number and lay within 4 voxels of its own points, and 10 % was stretched or squeezed by more than a tenth. Across the folds only the numbering joins it; nobody has followed the papyrus through. | worked in part | once |
| 6.30 | [Rebuilding our surfaces from the same turn numbers](#rebuilding-from-the-same-numbers) | It missed them too. The area grew 1.19 times, and 1.4 was asked; 70 % of the old surface was found again, and 85 % was asked. But it kept wrong turns apart: 0 of 120,509 wrong cells that we had put in stayed joined to right ones. | did not work | once |
| 6.31 | [What a sure turn number costs in papyrus](#what-a-sure-turn-number-costs) | About 5,040 of 8,438 cm² were dropped only because their turn number was not sure. An ink reader doesn't need that number. | worked in part | first look |
| 6.32 | [Joining traced strips without turn numbers](#joining-strips-without-numbers) | 3,720 cm² lie flat in 3,517 sheets, by our reckoning about 42 % of the front side; 893 cm² of it in sheets of 4 cm² and more. In the first part about 4.5 % of the area was joined wrongly; the aim was 2 %. | worked in part | once |
| 6.33 | [Lengthening laid sheets at their ends](#lengthening-laid-sheets) | The ends moved out by .3 to 4 mm, once by 14 mm; the aim was 1 to 2 cm. In the hidden centimetre 63 % was found again at 0 to 3 mm and 24 % at 6 to 10 mm, and at least 6.0 % of the finds lay on another layer. | did not work | once |
| 6.34 | [Guessing a missing sheet from its neighbours](#guessing-a-missing-sheet) | Halfway hits it within 3 voxels at .67 of the spots, one neighbour alone at .49 or .47, a place by lot at .21. We had asked for 90 of 100. | did not work | once |
| 6.35 | [A steadier first step for laying sheets](#a-steadier-first-step) | Nothing was won: each version lay right at 2 places, the same two. We had asked for three more. | did not work | twice |
| 6.36 | [Does known writing survive on our own sheets?](#known-writing-on-our-own-sheets) | Partly. At eight places .024 +- .014 was lost, and .127 of our pixels lay on no sheet at all. At the ninth place our sheet had left the writing altogether; with it the loss was .053. | worked in part | once |
| 6.37 | [Laying a small sheet from a single point](#laying-a-small-sheet-from-one-point) | 18 of 24 squares were right; 14 were asked. At twelve places by lot of PHerc 0358, 0826 and 0813 only 2 were. | worked in part | twice |
| 6.38 | [One field that counts layers through a torn stack](#one-field-through-a-torn-stack) | With .35 of a drawn stack torn out, .90 to 1.00 of the points in the holes lay on the right layer, with .60 torn out .81. | built, never tested | first look |
| 6.39 | [Do smaller squares bring more usable papyrus?](#do-smaller-squares-bring-more) | Cutting everything smaller brings nothing: for every hundred places 2.43 cm² at full size, 2.14 at half, 2.24 at a third. Keeping halves only where the whole square fails gives 3.03, and part of that is luck. | did not work | once |
| 6.40 | [What made our sheet-laying program better, and what didn't](#what-made-the-laying-program-better) | The box had been too shallow. Making it 160 instead of 100 voxels deep lifted one hard patch from .70 to .85 and another from .55 to .65. Adding the scan itself, at half size, brought .01. | worked in part | first look |
| 6.41 | [Where do the places go that we can't lay?](#why-most-places-cannot-be-laid) | Most are lost at the first step, because the layers of the public surface map lie criss-cross there: 81 % of the places on PHerc 0358 and 83 % on PHerc 0813, against 44 % on PHerc 0139. Every other reason is small beside it. | worked in part | once |
| 6.42 | [From one traced sheet to the next two](#from-one-sheet-to-the-next-two) | 11 of 12 second sheets were right; nine were asked. A plain way, every point to the next layer, gets 8 of 12, and pushing the start sheet outward 0 of 12. | worked | twice |
| 6.43 | [How many laid squares lie right on three scrolls](#how-many-laid-squares-lie-right) | On PHerc 0139 24 of 58 squares lay right, on PHerc 0826 33 of 152, on PHerc 0211 6 of 60. | worked in part | once |
| 6.44 | [The sheet between two known ones](#the-sheet-between-two-known-ones) | Half of the ground was safe, and there .967 of the points were right. The plain middle between the two known sheets was right on .69. | worked in part | once |

## The tests one by one

<a id="flattening-with-one-thread"></a>
### 6.1 Flattening that only runs with one thread

*22 and 23 November 2026 · worked · counted: once*

**Question.** Why does the flattening tool stop on some sheets?

**What we did.** We ran the Challenge team's flattening tool on a fitted sheet with 18, with 4 and with one thread and measured the stretch of the result.

**Result.** With 18 or 4 threads it stopped in the 3rd round. With one thread it finished, and the stretch of the edges went from 0.78-1.59 to 0.92-1.06.

**Limits.** One build of the tool on one Mac.

<a id="an-ordered-snap-to-the-map"></a>
### 6.2 A snap that keeps the sheets in order

*24 November 2026 · worked in part · counted: once*

**Question.** Is it better to give every turn its own sheet of the map than to move each to the nearest one?

**What we did.** Fitted turns on PHerc 0343 and PHerc 0139 were moved to the public surface map in both ways and compared with published sheets.

**Result.** The snap matters most: it lifts the share within three voxels from 36-44 to 72-79 %. In order, 3.1 and 1.3 % of the turns fell together, against 24.9 and 17.1 % with the nearest sheet, at about the same share.

**Limits.** Two scrolls, one slab each.

<a id="moving-to-the-brightest-layer"></a>
### 6.3 Moving the surface to the brightest layer

*24 November 2026 · did not work · counted: once*

**Question.** Does a surface get closer to the true sheet if it is moved to the brightest layer of the scan?

**What we did.** After the snap each point was moved along the sheet's normal to the strongest ridge of the scan, on two scrolls.

**Result.** No: it lost 11 to 17 points of the share within 3 voxels.

**Limits.** Two scrolls, one slab each.

**For others.** The brightest layer is not the middle of the sheet.

<a id="physical-rules-in-the-snap"></a>
### 6.4 Physical rules in the snap

*24 November 2026 · did not work · counted: once*

**Question.** Do extra rules about how papyrus can lie make the ordered snap better?

**What we did.** Three rules, alone and together, were added to the ordered snap on two scrolls.

**Result.** No: the share within three voxels moved by +0.4 points at best and -0.2 at worst.

**Limits.** Two scrolls, one slab each.

<a id="snapping-finished-sheets-again"></a>
### 6.5 Snapping finished sheets once more

*25 November 2026 · did not work · counted: once*

**Question.** Do grown sheets get better if they are moved to the middle of the map's sheet at the end?

**What we did.** Finished patches on PHerc 0343 were moved once more.

**Result.** No: 77.45 instead of 77.76 % within 3 voxels, and 13.51 instead of 12.07 % on the wrong sheet.

**Limits.** Measured against one published sheet of PHerc 0343.

<a id="cleaning-the-edges-of-strips"></a>
### 6.6 Cleaning the edges of flat strips

*26 November 2026 · worked in part · counted: once*

**Question.** How can bad papyrus be cut from the edges of a flat strip without spoiling the rest?

**What we did.** Three ways of cutting were tried on the strips of nine test areas of PHerc 0211.

**Result.** Trimming every edge kept only 59 to 78 % of the area. Dropping all bad cells left holes, and the flattening stretched across them. Dropping only bad cells that touch the edge kept 93.5 to 98.5 %; we took that.

**Limits.** PHerc 0211 only.

**For others.** Holes in a sheet make the flattening stretch around them; trim from the edge.

<a id="one-sheet-in-each-cell"></a>
### 6.7 One sheet in each cell

*26 November 2026 · worked in part · counted: once*

**Question.** When two sheets fall into one cell of a flat strip, which way of parting them works?

**What we did.** We grouped the points of a cell by their distance along the sheet's normal and dropped bad papyrus.

**Result.** The area that passed our checks rose from 0.94 to 2.75 cm² in nine test areas.

**Limits.** Small areas of PHerc 0211, judged by our own checks.

**For others.** Part sheets along their normal, not by their distance from the centre.

<a id="a-gain-that-dies-on-the-way"></a>
### 6.8 A gain that dies on the way

*27 November 2026 · worked in part · counted: once*

**Question.** If one step keeps a third more surface, how much of it reaches the end?

**What we did.** A better cutting rule was put into the chain for one slab, and we followed the extra surface from step to step.

**Result.** The step itself kept 31 % more, 643.7 instead of 490.5 cm². Of those 153 cm² 37.9 got a number, 12.6 fell in the range of turns we were working on, and 2.5 reached the joined sheets.

**Limits.** One slab of PHerc 0211.

**For others.** Measure a gain at the end of the chain, not at the step where it arises.

<a id="finer-flattening-of-a-sheet"></a>
### 6.9 Does a finer flattening sharpen the ink map?

*29 November 2026 · not shown · counted: once*

**Question.** Is a reader's map sharper if the sheet is flattened with a point every 8 voxels and not every 16?

**What we did.** We flattened one sheet of PHerc 0211 both ways, cut the layers and read them with Reader V3. Sharpness is the mean slope of the map; the finer way had to reach 1.15 times.

**Result.** It reached 1.11 times and missed the bar. But it kept 26 % more of the sheet.

**Limits.** One sheet, read once on the Mac's graphics chip.

**For others.** The finer grid is worth its time for the papyrus it keeps, not for sharper strokes.

<a id="from-numbered-pieces-to-flat-sheets"></a>
### 6.10 From numbered pieces to flat sheets

*29 November 2026 · worked · counted: once*

**Question.** How much flat papyrus comes out of the numbered pieces of one tall slab?

**What we did.** Pieces with the same turn number were merged into one surface a turn and flattened with the Challenge team's tool. Places with two sheets under one number were left out.

**Result.** 1,695 cm² of traced cells held 527 cm² of papyrus, the rest was double. In the end 278.2 cm² were flat, 277.2 cm² of it with less than 10 % distortion.

**Limits.** The turn numbers were those of that day and are not proven. Flat does not mean the right sheet.

**For others.** Most of the loss comes from holes: the flattening tool wants whole cells.

<a id="the-first-flat-strips"></a>
### 6.11 The first flat strips of PHerc 0211

*26 to 29 November 2026 · worked in part · counted: withdrawn*

**Question.** How much flat papyrus do our first joined strips hold, and are their numbers right?

**What we did.** All slabs of the inner two thirds went through growing, numbering, joining and our checks. Later a program compared the numbers with counts in the scan and in the map.

**Result.** 689.84 cm² passed. The number check found 79.99 cm² suspect. A further look showed one number on different sheets, 5 to 18 turns apart.

**Limits.** The strips are small, and their numbers hold only nearby.

**Later.** Replaced by the sheets on the page pherc0211-sheets.

**For others.** A strip that looks right can still carry a wrong number.

Told at length on the page *pherc0211-sheets*.

<a id="where-loose-pieces-belong"></a>
### 6.12 Finding the old place of loose pieces

*3 December 2026 · not shown · counted: first look*

**Question.** Can a loose piece be matched to a notch in the outline of the roll?

**What we did.** For the 12 largest loose pieces in the middle part of PHerc 0211 we looked for notches in the outline nearby that are deep enough, and measured how the pieces are bent.

**Result.** Only 3 of the 12 pieces have one single candidate notch. Their bend doesn't help: they are crumpled to radii of 18-260 voxels, a few near 800-1700, where a turn of the roll there has 1000-2700.

**Limits.** The planes lay too far apart to compare the shape of an edge with a notch, and no piece was laid in place.

**For others.** Placing loose pieces needs their full shape in three dimensions or fibres that run on, not position and bend alone.

<a id="a-scoring-rule-in-the-export"></a>
### 6.13 Why a whole strip of the outer layer was missing

*7 December 2026 · worked in part · counted: once*

**Question.** Why was one strip of the outer layer missing from our surfaces along the whole height?

**What we did.** When we score turn numbers we leave out a narrow strip round the line where the count begins, because the number steps there. We followed the missing points of PHerc 0211 back through our programs.

**Result.** All 5,546,701 missing points lay in that strip, 256.4 cm² before overlaps are taken out. The scoring rule had been copied into the program that writes the result. The step itself does no harm: it is the same single turn in 613 of 613 pieces we looked at.

**Limits.** This tells the cause, not the repair. The points belong to the outer layer, whose numbers are a best guess.

**For others.** Keep rules for scoring out of the program that writes the result.

<a id="keep-the-layer-that-goes-on"></a>
### 6.14 Choosing between two layers in one cell

*8 December 2026 · worked in part · counted: once*

**Question.** Where two sheets fall into one cell, can the program keep the one that carries on the surface?

**What we did.** Our program used to drop every cell whose points lie too far apart. A new rule splits the points across the sheet and keeps the group that goes on from the neighbouring cells. Where two groups are nearly as close, the cell stays empty. It was tried first on cells doubled by program.

**Result.** A first version picked 116 of 117 cells rightly; with the rule to stay empty in doubt the test passed. On PHerc 0211 the outer layer gained 17.81 cm² of surface and the sure inner layer almost nothing. A further rule for larger doubled places reached 91.8 % of the cells where 95 % was asked, and was dropped.

**Limits.** The gain lies in the outer layer, whose turn numbers are only our best guess.

**For others.** Let a program leave a doubtful cell empty: that removed the one wrong pick.

<a id="public-sheets-in-our-holes"></a>
### 6.15 Do public sheets fill the holes in our tracing?

*8 December 2026 · did not work · counted: once*

**Question.** Do the public sheets of PHerc 0211 fill the holes in our own tracing?

**What we did.** A hole is a place where the public surface map (surface-m7) shows a sheet and our tracing has none. We laid the public sheets of the scroll over these holes and measured the area that fits.

**Result.** Together they covered 18.3 cm² of the holes, 0.7 % of the 2,640 cm² we had counted.

**Limits.** The public sheets were made for other aims and hold only a few turns. One public surface was left out of the count.

<a id="fill-a-hole-between-two-sheets"></a>
### 6.16 Filling a hole between two traced sheets

*8 December 2026 · did not work · counted: once*

**Question.** Can a hole in the tracing be filled with a sheet drawn between the two sheets beside it?

**What we did.** Where exactly one sheet is missing between two traced ones, its place is nearly fixed. We tried this on one sector of one slab of PHerc 0211 and asked that the drawn sheet follow the public surface map (surface-m7).

**Result.** It filled 0 of 20.46 cm² of holes. Only 6 of 1,370 starting points lay in a gap with one missing sheet; most lay in wider gaps or beside doubled layers.

**Limits.** One sector of one slab. How wide a gap for one sheet is was set by us.

**Later.** A version for gaps with several missing sheets was planned and never run.

**For others.** First sort the holes by the number of missing sheets.

<a id="strips-without-numbers-to-surfaces"></a>
### 6.17 Laying out traced strips that have no turn number

*8 December 2026 · worked in part · counted: once*

**Question.** How much of the traced strips without a turn number can be laid out as smooth surfaces?

**What we did.** For strips with a turn number the number tells our program which points belong to one sheet. For strips without one, the program had to join small patches by their place and slope. We followed the area through every step on six slabs of PHerc 0211 and then ran the whole scroll.

**Result.** In one place 3.3 cm² of surface came out of 303.0 cm² of traced strips, in another 6.1 cm² out of 465.2 cm². Most was lost in the joining, where the patches fell into many tiny groups. We had expected 1,900 to 3,000 cm² for the whole scroll; it became 239.413 cm² in 511 surfaces.

**Limits.** These surfaces carry no turn number and stand in no order round the roll.

**For others.** A turn number does more than count turns: without it most of a traced strip could not be joined into one surface.

<a id="surfaces-through-touching-zones"></a>
### 6.18 Can surfaces through touching zones be checked?

*12 December 2026 · did not work · counted: once*

**Question.** If we lay surfaces through the zones of PHerc 0211 where sheets touch, can we check that each is the right sheet?

**What we did.** For every gap we compared the turn numbers of the two sheets that bound it with the number of sheets we would put in. A surface counted as checked if both bounding numbers are trustworthy, agree with that number, and the sheet can be followed from both sides.

**Result.** Of about 690 cm2 nothing could be called checked. In the part with numbers on both sides the two counts agree in only 9.7 % of the area; between normal neighbours they do in 68.7 %.

**Limits.** The turn numbers are weakest just where sheets touch, so part of the disagreement is theirs.

**Later.** The count of sheets in a gap that this rests on was taken back on 22 December (see: close layers were halves of one sheet).

**For others.** Do not fill a gap with sheets that nobody can check; mark it as open.

<a id="how-exactly-can-a-hidden-sheet-be-placed"></a>
### 6.19 How exactly can a hidden sheet be placed?

*12 December 2026 · test was faulty · counted: once*

**Question.** If the number of hidden sheets in a gap is known, how far from the true sheet does an evenly placed one lie?

**What we did.** On PHerc 0814 and 0139 we placed sheets at even distances into gaps of the coarse scan, or drew them on from where they can be seen on both sides, and measured the distance to the sheets of a sharper scan. The bar was fixed first.

**Result.** Half of them lie within 2.01 pixels of the true sheet. But to take in 95 % of them one must allow 0.60 of a layer distance, and 0.5 had been asked; drawing them on from both sides was no better.

**Limits.** Other scrolls than PHerc 0211, and only gaps that the sharper scan can resolve, so this is the best case.

**Later.** On 22 December we found that the peaks it counted are mostly the two halves of one sheet (see: close layers were halves of one sheet).

<a id="surface-for-every-turn-by-counting"></a>
### 6.20 One surface for every turn, laid by counting layers

*13 December 2026 · worked in part · counted: once*

**Question.** Can a program lay one long surface for every turn of PHerc 0211 by counting the layers in the public surface map?

**What we did.** The count starts where the middle of the roll is open, goes outward layer by layer, and is carried up and down plane by plane. Each turn then gets one surface. We held the surfaces against two public hand-made sheets that were not used to make them.

**Result.** Of the points of the two hand-made sheets 72 % and 77 % lie within 4 voxels of our surfaces; we had asked for 80 %. Moving our surfaces onto the edge seen in the scan did not help: 65 % and 77 %.

**Limits.** The hand-made sheets lie at one place of the roll, and we looked at them while building the program. 35 to 48 % of each surface is left open.

**Later.** A mended version of these surfaces is public, with its own checks.

**For others.** Move a surface onto the scan only if a test on practice sheets shows that it gets nearer to them.

Told at length on the page *pherc0211-sheets*.

<a id="all-turns-at-once-by-graph-cut"></a>
### 6.21 Laying all turns at once with a graph cut

*13 to 14 December 2026 · stopped · counted: first look*

**Question.** Do the surfaces get better if all turns are laid together, so that no two of them may cross?

**What we did.** Our turns of PHerc 0211 were put into one frame and solved as one minimum cut, with a smallest and a largest distance between neighbouring turns. The holes of the start surface had been filled by interpolation.

**Result.** We stopped it before any test on practice sheets, because the new surfaces had steps. The worst one in a hundred of their edges was 43 voxels long or longer, against 7.4 in the surfaces we had.

**Limits.** This is no verdict on the idea. Our build was at fault: it let every rule bend as far as the interpolated start already broke it.

**For others.** Don't start such a solver from a surface whose holes were filled by guessing.

<a id="all-pieces-face-the-same-way"></a>
### 6.22 Do all our pieces face the same way?

*21 December 2026 · worked in part · counted: first look*

**Question.** Are the layers of all our laid pieces of PHerc 0211 stored in the same order, from the outside in?

**What we did.** For every piece a program compared the direction of the surface with the way to the centre of the roll.

**Result.** Yes: all 1,055 pieces point outward. One small piece stands nearly edge-on.

**Limits.** From coordinates only, and not checked by a second program.

<a id="why-our-surfaces-have-holes"></a>
### 6.23 Why do our surfaces have so many holes?

*21 December 2026 · worked in part · counted: first look*

**Question.** What keeps most of our surfaces of PHerc 0211 empty?

**What we did.** On planes through the whole range we followed every part that a surface should fill and noted at which step it was lost.

**Result.** Only 22 % is kept. 39 % has no numbered layer at all, and 21 % had been numbered and joined but was then thrown out by a single filter of our own.

**Limits.** How much of what was thrown out was good surface is not shown.

**Later.** A rebuild that should have kept more of it missed its bars.

**For others.** Look at what your own filters throw away before you blame the scan.

<a id="why-pieces-are-narrow"></a>
### 6.24 Why our laid pieces of PHerc 0211 are narrow

*21 December 2026 · worked in part · counted: first look*

**Question.** Do the traces make our pieces narrow, or the way we cut them?

**What we did.** We counted after every step how much papyrus lies in full squares. Then we estimated what joining neighbouring pieces of the same sheet would bring.

**Result.** The traces are narrow: before any cut only 170 of 1,107 cm² lay in full squares of 448 voxels. Joining over gaps of up to 64 voxels would bring 509 instead of 232 cm² into nearly full windows of that size.

**Limits.** An estimate from coordinates on a coarse grid; nobody checked it. A wrong join would put two turns side by side.

<a id="bridging-a-sheet-that-disappears"></a>
### 6.25 Bridging a sheet that disappears in a contact

*22 December 2026 · did not work · counted: once*

**Question.** Can a sheet that disappears between two others be laid across from the places where it comes out again?

**What we did.** On PHerc 0211 we walked along the traced neighbours to both sides of such a gap and looked whether the missing sheet comes out within 1 cm. Where the sheet was known, we also tried how well a bridge hits it.

**Result.** Seldom: it comes out at both ends for .15 [.10, .20] of the missing area, and normal pairs, where nothing should come out, already give .08. Where a bridge is possible, half of the places lie within 1.0 to 1.7 voxels of the real sheet.

**Limits.** The bridge was tried on normal places, not on crumpled ones.

**For others.** Mostly the walk stops because the traced neighbours end first, so longer neighbours come before better bridges.

<a id="what-cutting-away-doubles-costs"></a>
### 6.26 Cutting away papyrus shown twice costs readable surface

*22 December 2026 · worked in part · counted: once*

**Question.** Where two traced pieces show the same papyrus, what does it cost to cut one of them away?

**What we did.** We compared our 699.6 cm² of cut pieces of PHerc 0211 with the same pieces left whole, every place counted once.

**Result.** Left whole they have 488 instead of 441 cm² that lie far enough from an edge for our small readers, and 459.2 instead of 391.5 cm² in full squares of 2.4 mm. The cuts had often gone through the middle of wide pieces.

**Limits.** It adds hardly any new papyrus; it makes what we have easier to use.

**For others.** Keep double pieces whole, and count every place shown twice only once.

<a id="pieces-against-the-surface-map"></a>
### 6.27 Do our pieces lie on the surface map?

*22 December 2026 · stopped · counted: first look*

**Question.** How far do our laid pieces of PHerc 0211 lie from the line of the public surface map?

**What we did.** A program measured the distance spot by spot. It stopped after a ninth of the pieces.

**Result.** One family of 113 pieces lies well: 96.6 % of its area within 2 voxels. Of the largest family only two pieces were measured: 57.6 %. A first line of ours, 96.7 % 'for all', was wrong.

**Limits.** Lying near the line of the map is no proof: a jump to the next sheet isn't seen.

**For others.** The first names of a sorted list are never a sample; draw by lot within each family.

<a id="new-surfaces-too-narrow-for-letters"></a>
### 6.28 New surfaces, too narrow for letters

*22 December 2026 · did not work · counted: once*

**Question.** Does carrying our surfaces of PHerc 0211 further along the roll bring papyrus wide enough for letters?

**What we did.** We built surfaces where we had none before, took away what older pieces already show, and measured how much of the rest lies in full squares.

**Result.** Of 74.4 cm² only 16.0 are new, and only 2.1 of these lie in full squares of 2.4 mm.

**Limits.** The next turn often lies near, so our cut for 'already shown' also drops some truly new papyrus.

**For others.** Count full squares, not square centimetres.

<a id="one-flat-sheet-over-the-gaps"></a>
### 6.29 One flat sheet over the gaps

*22 December 2026 · worked in part · counted: once*

**Question.** Can pieces of neighbouring turns, with holes between them, be closed to one flat sheet?

**What we did.** At the best stretch of PHerc 0211 a program could find, numbered points were joined, holes bridged, and the whole flattened. A separate checker then went over it.

**Result.** In part. It gave one flat sheet of 16.1 cm2, but only 65 % of it had a proven turn number and lay within 4 voxels of its own points, and 10 % was stretched or squeezed by more than a tenth. Across the folds only the numbering joins it; nobody has followed the papyrus through.

**Limits.** The best stretch, picked by a program, so an ordinary one would come out worse. 'Proven' means our own certificate for the turn number, not that the sheet lies on the papyrus.

**For others.** Say of every part of a joined sheet whether it was followed or only bridged.

<a id="rebuilding-from-the-same-numbers"></a>
### 6.30 Rebuilding our surfaces from the same turn numbers

*21 to 22 December 2026 · did not work · counted: once*

**Question.** Can the same turn numbers give larger surfaces if the pieces are joined in a better way?

**What we did.** The new joining step follows a line of papyrus and not a fixed column. A first version missed its bars; the second was tried once on six other turns of PHerc 0211.

**Result.** It missed them too. The area grew 1.19 times, and 1.4 was asked; 70 % of the old surface was found again, and 85 % was asked. But it kept wrong turns apart: 0 of 120,509 wrong cells that we had put in stayed joined to right ones.

**Limits.** Not shown: that the added area lies on papyrus or has the right number. A whole patch with a wrong number passes.

**For others.** A more careful builder gives less area, so decide first which of the two you need.

<a id="what-a-sure-turn-number-costs"></a>
### 6.31 What a sure turn number costs in papyrus

*22 December 2026 · worked in part · counted: first look*

**Question.** Where does the traced papyrus of PHerc 0211 go before it becomes a laid sheet?

**What we did.** We followed the traced points through every step of our sheet builder and counted what each step drops.

**Result.** About 5,040 of 8,438 cm² were dropped only because their turn number was not sure. An ink reader doesn't need that number.

**Limits.** Geometry only. How much of the dropped papyrus lies on the right sheet wasn't measured.

**For others.** Keep two kinds of output: sheets with a sure number, and sheets that are only surely one sheet.

<a id="joining-strips-without-numbers"></a>
### 6.32 Joining traced strips without turn numbers

*22 to 23 December 2026 · worked in part · counted: once*

**Question.** How much flat papyrus do we get if strips are joined by place and direction, without asking for a sure turn number?

**What we did.** Small flat pieces were joined where place and direction go on and a rough turn coordinate agrees, then laid flat. The program ran over the whole of PHerc 0211.

**Result.** 3,720 cm² lie flat in 3,517 sheets, by our reckoning about 42 % of the front side; 893 cm² of it in sheets of 4 cm² and more. In the first part about 4.5 % of the area was joined wrongly; the aim was 2 %.

**Limits.** Sure turn numbers exist on a small part only, so for most sheets wrong joins were not measured. Whether the traced surface lies on the papyrus was not tested.

**For others.** A mesh that lies on some layer everywhere can still change sheets: layers here lie about 12 voxels apart.

<a id="lengthening-laid-sheets"></a>
### 6.33 Lengthening laid sheets at their ends

*23 December 2026 · did not work · counted: once*

**Question.** Can a laid sheet be carried on by one or two centimetres at each end?

**What we did.** Small pieces near the end were added if place, direction and turn number go on. The same was tried on seventeen known sheets whose outer centimetre was hidden.

**Result.** The ends moved out by .3 to 4 mm, once by 14 mm; the aim was 1 to 2 cm. In the hidden centimetre 63 % was found again at 0 to 3 mm and 24 % at 6 to 10 mm, and at least 6.0 % of the finds lay on another layer.

**Limits.** A hidden end is known to go on, a real end isn't, so real ends may do worse.

**For others.** The turn number alone, without touching, was always wrong; place and direction alone were wrong in about a quarter.

<a id="guessing-a-missing-sheet"></a>
### 6.34 Guessing a missing sheet from its neighbours

*24 December 2026 · did not work · counted: once*

**Question.** Can a missing sheet simply be put halfway between its two neighbours, or beside one of them?

**What we did.** At 40,000 spots of PHerc 0211 where we have the sheet we left it out and guessed its place from the neighbours.

**Result.** Halfway hits it within 3 voxels at .67 of the spots, one neighbour alone at .49 or .47, a place by lot at .21. We had asked for 90 of 100.

**Limits.** These are spots where the sheet could be traced; real holes are probably worse.

**For others.** The middle is a good first guess for a program that then looks at the scan, not a sheet to read on.

<a id="a-steadier-first-step"></a>
### 6.35 A steadier first step for laying sheets

*25 December 2026 · did not work · counted: twice*

**Question.** Does our laying program do better if its first rough net comes to rest without folds?

**What we did.** Only the first net that follows the layers was made steadier; the rest of the program stayed the same. Both versions laid sheets at twelve places by lot of PHerc 0358, 0826 and 0813.

**Result.** Nothing was won: each version lay right at 2 places, the same two. We had asked for three more.

**Limits.** Our measure of depth also says no to good sheets, so both versions may be better than this.

**For others.** Find out why a program fails before you build the next version.

<a id="known-writing-on-our-own-sheets"></a>
### 6.36 Does known writing survive on our own sheets?

*25 December 2026 · worked in part · counted: once*

**Question.** Our program lays a sheet through PHerc 0139, where the writing is known: how much of it can a net still read there?

**What we did.** At nine places the First Letters winner's net read our sheet and the public one, and the two readings were compared at the same papyrus. The bars were written before.

**Result.** Partly. At eight places .024 +- .014 was lost, and .127 of our pixels lay on no sheet at all. At the ninth place our sheet had left the writing altogether; with it the loss was .053.

**Limits.** One scroll with clear layers. On tighter scrolls our sheets often lay at the wrong depth.

**Later.** An earlier program of ours was read at the same nine places: see "How much ink is lost on sheets we lay ourselves?" in the lists on unrolling. The two losses belong to two programs.

**For others.** Try your own tracer on a scroll with known writing before you look for writing with it, and count the place that was lost.

<a id="laying-a-small-sheet-from-one-point"></a>
### 6.37 Laying a small sheet from a single point

*25 December 2026 · worked in part · counted: twice*

**Question.** Can a program lay a sheet the size of a fingernail through any given point of a scroll?

**What we did.** The program asks the scan which way the layers lie, cuts a block of the public surface map bent along them, and lets HerculeX (Adam Betka) trace the sheet in it. A square is right if its layers stand at the right depth. We drew 24 places of PHerc 0139 by lot.

**Result.** 18 of 24 squares were right; 14 were asked. At twelve places by lot of PHerc 0358, 0826 and 0813 only 2 were.

**Limits.** Right depth only says that a square lies on a face, not on which sheet: in half of the squares part of it stood on another sheet than the middle. For the misses our use of the tracer may be the reason.

**For others.** Follow the bend of the whole stack first, then trace the sheet.

<a id="one-field-through-a-torn-stack"></a>
### 6.38 One field that counts layers through a torn stack

*25 December 2026 · built, never tested · counted: first look*

**Question.** Can one smooth field, laid through a whole block, carry a sheet over holes in the surface map?

**What we did.** The field counts the layers from one side of a block to the other and is fitted to all traced bits at once. We tried it only on stacks drawn by program.

**Result.** With .35 of a drawn stack torn out, .90 to 1.00 of the points in the holes lay on the right layer, with .60 torn out .81.

**Limits.** It was never tried on a real sheet. In one drawn run it gave up, because no bit of the map lay near the start.

<a id="do-smaller-squares-bring-more"></a>
### 6.39 Do smaller squares bring more usable papyrus?

*26 December 2026 · did not work · counted: once*

**Question.** If a laid square fails, would smaller squares have brought more papyrus?

**What we did.** From the stored sheets of 1,103 random places on PHerc 0358 and 0813 we asked the same bars of squares of full, half and a third of the size.

**Result.** Cutting everything smaller brings nothing: for every hundred places 2.43 cm² at full size, 2.14 at half, 2.24 at a third. Keeping halves only where the whole square fails gives 3.03, and part of that is luck.

**Limits.** A square of a third of the size holds one letter at the most.

**For others.** Never pick the best spot inside a failed square; a sheet that wanders then passes by luck.

<a id="what-made-the-laying-program-better"></a>
### 6.40 What made our sheet-laying program better, and what didn't

*26 December 2026 · worked in part · counted: first look*

**Question.** Which changes made our program lay the next sheet better?

**What we did.** On practice patches of PHerc 0139 we changed one thing at a time: the depth of the box round the start sheet, the cost of bending, the number of sheets laid together, the scan beside the map.

**Result.** The box had been too shallow. Making it 160 instead of 100 voxels deep lifted one hard patch from .70 to .85 and another from .55 to .65. Adding the scan itself, at half size, brought .01.

**Limits.** Practice patches only; these numbers served to choose the settings.

**For others.** If several sheets are laid together, the box must be deep enough for all of them.

Told at length on the page *sheet-step*.

<a id="why-most-places-cannot-be-laid"></a>
### 6.41 Where do the places go that we can't lay?

*26 December 2026 · worked in part · counted: once*

**Question.** Why does our program lay a right sheet at so few random places of a new scroll?

**What we did.** We went through the stored records of every place tried on PHerc 0358, 0813 and 0139 and noted at which step it was lost.

**Result.** Most are lost at the first step, because the layers of the public surface map lie criss-cross there: 81 % of the places on PHerc 0358 and 83 % on PHerc 0813, against 44 % on PHerc 0139. Every other reason is small beside it.

**Limits.** These records can't tell whether the map or the papyrus is at fault.

**Later.** A test of the same day on PHerc 0139 showed that the map mostly knows the direction even at such places.

**For others.** Count where the losses happen before you mend anything.

<a id="from-one-sheet-to-the-next-two"></a>
### 6.42 From one traced sheet to the next two

*26 to 27 December 2026 · worked · counted: twice*

**Question.** Given one traced sheet, can a program lay the next two beside it?

**What we did.** The program follows the whole neighbour at once on the public surface map. It was built on other patches of PHerc 0139 and then run once on twelve that had been chosen by lot beforehand.

**Result.** 11 of 12 second sheets were right; nine were asked. A plain way, every point to the next layer, gets 8 of 12, and pushing the start sheet outward 0 of 12.

**Limits.** One scroll with clear layers. Two of the twelve are right by a hair.

**For others.** Lay the neighbour as a whole sheet, not point by point.

Told at length on the page *sheet-step*.

<a id="how-many-laid-squares-lie-right"></a>
### 6.43 How many laid squares lie right on three scrolls

*25 to 27 December 2026 · worked in part · counted: once*

**Question.** If we lay squares at random places where the surface map looks orderly, how many lie right?

**What we did.** One program laid squares at places drawn by lot, after a first question to the map had thrown out disorderly places. Right means: the layers stand at the right depth.

**Result.** On PHerc 0139 24 of 58 squares lay right, on PHerc 0826 33 of 152, on PHerc 0211 6 of 60.

**Limits.** The measure of depth also says no to good sheets, so these are lower limits. It doesn't say on which sheet a square lies.

**For others.** Plan for many more places than sheets you need.

<a id="the-sheet-between-two-known-ones"></a>
### 6.44 The sheet between two known ones

*27 December 2026 · worked in part · counted: once*

**Question.** If the sheets on both sides are known, can the one between them be laid safely?

**What we did.** The program laid it from both sides on 31 patches of PHerc 0139. Ground counts as safe where both answers agree and both known sheets are well away.

**Result.** Half of the ground was safe, and there .967 of the points were right. The plain middle between the two known sheets was right on .69.

**Limits.** 18 of the 31 patches had helped to tune the program.

**For others.** Lay a sheet from both sides and keep only what agrees.

Told at length on the page *sheet-step*.
