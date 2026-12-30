# 5. Surface maps and nets

30 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 5.1 | [How well does the public surface map lie?](#public-map-on-hand-traced-sheets) | Close: 72 % of the traced points have a map voxel within 1 voxel, 89 % within 3. | worked in part | once |
| 5.2 | [Moving direction fields from one scan to another](#fields-moved-to-another-scan) | Yes. The median angle to the traced sheets was 4.51 degrees; 15 was the limit set before. | worked | once |
| 5.3 | [Another public surface net](#surface-net-for-finer-scans-on-pressed-sheets) | Not in our hands: it covered 0.101 of the ground, m7 0.407, and saw almost no pressed pairs (0.0025 against 0.156). | did not work | once |
| 5.4 | [Lasagna's directions on leaning sheets](#lasagna-on-leaning-sheets) | Not often enough: 61 of 92 places agreed (66.3 %), 80 % was needed. The public map alone did worse at the steepest ones. | did not work | once |
| 5.5 | [The map draws leaning sheets too upright](#the-map-draws-leaning-sheets-upright) | Not when they lean more than 45 degrees: the scan shows 55.3 and 56.7 degrees, the map 36.5 and 23.0. | worked in part | once |
| 5.6 | [Turning the scan before the net](#turning-the-scan-before-the-net) | The map got much better: 4.68 instead of 14.64 degrees off, and a lean of 55.0 where the scan shows 55.2. But at the end of the chain 0.016 instead of 0.003 cm² passed, next to nothing. | worked in part | once |
| 5.7 | [A plain quarter turn for steep sheets](#quarter-turn-for-steep-sheets) | Yes. All four bars were met and no loss was seen. The measure works: with the depth of the layers shuffled the share of right directions fell from 0.4808 to 0.2345. | worked | once |
| 5.8 | [A second surface map as food for the tracer](#atlas-map-into-the-tracer) | No. Where the comparison was valid, 21.7 % of the steps between neighbouring sheets were wrong with atlas-mini-h and 7.7 % with surface-m7. The pieces themselves were cleaner: 2.5 jumps from layer to layer per cm² against 15.2. | did not work | once |
| 5.9 | [Merge double layers of the map before tracing](#merge-double-layers-before-tracing) | It did not hold. On the first block the wrong steps fell from 39.0 to 30.0 %, on a second one only from 9.98 to 9.62 %, where three points were asked. Merging over eight voxels or more joined different sheets. The second way was worse from the start. | did not work | once |
| 5.10 | [Teach a surface net one surface per sheet](#teach-a-net-one-surface-per-sheet) | It learned to stay silent. Doubled layers fell from 0.528 to 0.1355 and 0.3314, but touching sheets told apart fell as well, from 0.5388 to 0.294 and 0.4122. Stopped, because the doubled layers may be real neighbours. | stopped | once |
| 5.11 | [Teach a surface net to keep touching sheets apart](#teach-a-net-to-keep-touching-sheets-apart) | The training was never run. | built, never tested | first look |
| 5.12 | [Which surface map gives the steadier count?](#which-map-counts-steadier) | No winner. Where sheets touch, the count of atlas-mini-h changed less often (0.518 against 0.564). Where they lie apart, that of surface-m7 did (0.336 against 0.432). | not shown | once |
| 5.13 | [A second map as witness for missed turns](#a-second-map-as-witness-for-missed-turns) ◊ | Often, with false alarms. It shows a surface in about 60 to 84 % of the missed turns, but also in 11 to 17 % of the gaps that hold one turn. | worked in part | once |
| 5.14 | [Counting layers straight from the scan's brightness](#count-layers-straight-from-the-scan) | The best counter agrees with the map on single layers at 0.37, where 1 is perfect and 0.9 was asked. The scan shows about 2 edges for each sheet of the map, because the fibre layers show up too. | did not work | once |
| 5.15 | [One surface in the middle of a wide band](#one-surface-for-a-wide-band) ◊ | Of the new surface points 5.7-8.6 % lie between two numbered sheets, against 0.05 % of the normal ones. Bands of 6-16 voxels are often two sheets that the map has fused. So we did not use it: the hole was the safer answer. | did not work | first look |
| 5.16 | [A net to carry the count over a long stretch](#net-through-a-pressed-band) ◊ | No. 87.9 % and 87.6 % of the answers were wrong, which is worse than going straight up (14-32 % right). The net had learned the order of the sheets but not their number. | did not work | once |
| 5.17 | [Does the touch net look at the scan at all?](#what-does-the-touch-net-look-at) ◊ | Mostly on the outlines of the pieces. With everything it was right on 99.34 %, without the scan on 99.36 %. Of 59 hard cases it got 53 with everything, 51 without the scan and 45 without the neighbours. | not shown | once |
| 5.18 | [Teaching a net to say "neither"](#teaching-a-net-to-say-neither) ◊ | Yes, on lessons kept out in turn. If the true sheet was missing, it was sure of a wrong one in 0.02 % of the cases (1 of 4,119) instead of 0.51 %. Its other answers stayed as good (99.38 %). | worked in part | once |
| 5.19 | [atlas-mini-h where sheets are pressed together](#atlas-mini-h-where-sheets-touch) | On good strips it agreed with ours, 0.949 of the points. In the pressed places it covered 0.131 of the gaps, where 0.50 was asked, and in 0.709 of the small cells one of its sheets held two or more layers. | did not work | once |
| 5.20 | [Our own run of the public surface net](#our-run-of-the-public-surface-net) | The two did not match: their overlap (Dice score) was 0.72, and 28 % of the marked points in either map were not marked in the other. We stopped there. | not shown | once |
| 5.21 | [Another public surface net on PHerc 0211](#another-public-surface-net) | Not in our use. Its answer was flat: half of the block lies below 0.343, and no voxel reaches 0.8, so no line of a sheet can be cut out of it. | did not work | once |
| 5.22 | [Teaching the surface-map net at folds](#teach-the-surface-net-at-folds) ◊ | It gave a checkable answer at only 6 of the 60 ends, 5 / 6 right, exactly as before the lessons. | did not work | once |
| 5.23 | [Why the lessons at the folds did nothing](#why-the-lessons-at-folds-did-nothing) ◊ | After the first lessons not one of 22 practice ends had changed, and none of the four recipes helped. The reason lies in the scan: where the path goes wrong the sheets touch, and brightness tells the sheet from the gap only at .43, where one half is guessing. | did not work | once |
| 5.24 | [Sheets drawn in empty air](#sheets-drawn-in-empty-air) | Most of it is no papyrus: 86.4 % of the layers just past our tracing and 94.3 % of those further out lie where the scan holds only zeros. Of 318 cm2 about 41 cm2 is left, mostly at the foot of the scroll. | worked in part | once |
| 5.25 | [A small net that counts touching sheets](#a-small-net-that-counts-sheets) | Not shown. It told contacts from single sheets in .913 of the pairs, the public surface map in .877: +.036 [-.034, +.097]. With every place counted only once it is ahead by +.017 [-.054, +.086]. | not shown | once |
| 5.26 | [Does an orderly map promise a good sheet?](#does-an-orderly-map-promise-a-good-sheet) | It doesn't tell there: 6 of 13 right squares lay at orderly places, and so did 4 of 6 wrong ones. | did not work | once |
| 5.27 | [Following one sheet with a public winding model](#following-a-sheet-with-a-winding-model) | Not in our hands. At the hard place .393 of its points lay on the published sheet, where .50 was the least we asked, and five of eight joins were refused. Our own program had .268 there. | not shown | once |
| 5.28 | [The winding surface model on one Mac](#winding-surface-model-on-our-mac) | The first step ended after 0.6 minutes because the graphics chip ran out of memory, and the rest of the chain never ran. | stopped | once |
| 5.29 | [Torn map or torn papyrus: who knows the way?](#torn-map-or-torn-papyrus) | No better: within 10 degrees the map was right at 34 points, the raw scan at 33, roundness alone at 5. So the direction is not what is missing there. | not shown | once |
| 5.30 | [Where does the public surface map look orderly?](#where-the-map-looks-orderly) | On PHerc 0826 it is .321 of the places, on PHerc 0211 .144, on PHerc 0268 .018. On PHerc 0139, where our laying works best, it is .490. | worked in part | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="public-map-on-hand-traced-sheets"></a>
### 5.1 How well does the public surface map lie?

*22 November 2026 · worked in part · counted: once*

**Question.** How close is the public surface map (m7) to hand-traced sheets?

**What we did.** We measured the distance from the Challenge team's hand-traced sheets of PHerc 0139 to the nearest voxel of the map.

**Result.** Close: 72 % of the traced points have a map voxel within 1 voxel, 89 % within 3.

**Limits.** It does not say on which of two touching sheets the map lies.

<a id="fields-moved-to-another-scan"></a>
### 5.2 Moving direction fields from one scan to another

*23 November 2026 · worked · counted: once*

**Question.** Can the Lasagna fields made on the sharp scan of PHerc 0139 be used on its ordinary scan?

**What we did.** The fields tell in which way the sheets face. We moved them into the frame of the other scan and compared them with hand-traced sheets.

**Result.** Yes. The median angle to the traced sheets was 4.51 degrees; 15 was the limit set before.

**Limits.** Only the frame was tested here, not whether the fields help a fit.

<a id="surface-net-for-finer-scans-on-pressed-sheets"></a>
### 5.3 Another public surface net

*26 November 2026 · did not work · counted: once*

**Question.** Does the Challenge team's model surface_recto_3dunet see pressed sheets that the map m7 misses?

**What we did.** We ran it on parts of PHerc 0211 and compared both with sheets we knew.

**Result.** Not in our hands: it covered 0.101 of the ground, m7 0.407, and saw almost no pressed pairs (0.0025 against 0.156).

**Limits.** It was made for another voxel size; our use is probably the reason.

<a id="lasagna-on-leaning-sheets"></a>
### 5.4 Lasagna's directions on leaning sheets

*27 November 2026 · did not work · counted: once*

**Question.** Do the Lasagna fields give the right direction where sheets lean steeply?

**What we did.** At places of PHerc 0211 with a lean above 30 degrees we compared them with the direction in the scan.

**Result.** Not often enough: 61 of 92 places agreed (66.3 %), 80 % was needed. The public map alone did worse at the steepest ones.

**Limits.** PHerc 0211 only.

<a id="the-map-draws-leaning-sheets-upright"></a>
### 5.5 The map draws leaning sheets too upright

*27 November 2026 · worked in part · counted: once*

**Question.** Does the public surface map follow sheets that lean steeply?

**What we did.** We compared the lean of the lines in the map with the lean in the scan, in two slabs of PHerc 0211.

**Result.** Not when they lean more than 45 degrees: the scan shows 55.3 and 56.7 degrees, the map 36.5 and 23.0.

**Limits.** PHerc 0211 only.

**For others.** Check a surface map by the lean of the sheets before you trust it on a tilted scroll.

<a id="turning-the-scan-before-the-net"></a>
### 5.6 Turning the scan before the net

*27 and 28 November 2026 · worked in part · counted: once*

**Question.** Does the surface map get better if the scan is turned so that leaning sheets stand upright?

**What we did.** One leaning block was turned, mapped by the public net and turned back. A wrong turn was the control. Then the whole chain ran on the new map.

**Result.** The map got much better: 4.68 instead of 14.64 degrees off, and a lean of 55.0 where the scan shows 55.2. But at the end of the chain 0.016 instead of 0.003 cm² passed, next to nothing.

**Limits.** One block, one zone.

**For others.** A better map helps only if the later steps can use it.

<a id="quarter-turn-for-steep-sheets"></a>
### 5.7 A plain quarter turn for steep sheets

*29 November 2026 · worked · counted: once*

**Question.** Is turning a block of scan by an exact quarter turn as good for a surface net as a fine rotation?

**What we did.** On steep sheets atlas-mini-h works better if the block is turned first. A fine rotation has to resample the scan. We tried the exact quarter turn on 63 blocks, with four bars fixed before.

**Result.** Yes. All four bars were met and no loss was seen. The measure works: with the depth of the layers shuffled the share of right directions fell from 0.4808 to 0.2345.

**Limits.** Read once on the Mac's graphics chip. One scroll, PHerc 0211.

**For others.** Turn the block by a quarter instead of resampling it. It costs nothing and maps back exactly.

<a id="atlas-map-into-the-tracer"></a>
### 5.8 A second surface map as food for the tracer

*28 to 29 November 2026 · did not work · counted: once*

**Question.** Does the public tracer HerculeX make fewer counting errors when it gets the public map atlas-mini-h instead of surface-m7?

**What we did.** HerculeX (Adam Betka's public tracer) followed the same two pieces of PHerc 0211 twice, once on each map. We compared its steps from sheet to sheet with our own older strips.

**Result.** No. Where the comparison was valid, 21.7 % of the steps between neighbouring sheets were wrong with atlas-mini-h and 7.7 % with surface-m7. The pieces themselves were cleaner: 2.5 jumps from layer to layer per cm² against 15.2.

**Limits.** The truth was our own older strips, made on surface-m7. The second piece was void by its own rule. The map was computed once on the Mac's graphics chip.

**Later.** A higher price for skipping a layer later removed most of these wrong steps, but not all.

**For others.** A map that keeps layers apart better can still make a tracer's count worse.

<a id="merge-double-layers-before-tracing"></a>
### 5.9 Merge double layers of the map before tracing

*29 November 2026 · did not work · counted: once*

**Question.** If atlas-mini-h draws one sheet as two layers, does merging close layers help the tracer?

**What we did.** Layers closer than a set distance were moved together before the tracer's solve, with four distances. A second way merged only where the scan shows no dark gap between them.

**Result.** It did not hold. On the first block the wrong steps fell from 39.0 to 30.0 %, on a second one only from 9.98 to 9.62 %, where three points were asked. Merging over eight voxels or more joined different sheets. The second way was worse from the start.

**Limits.** Two blocks. Right means the order of sheets that surface-m7 shows.

**For others.** Repeat a gain on a second block before you use it.

<a id="teach-a-net-one-surface-per-sheet"></a>
### 5.10 Teach a surface net one surface per sheet

*29 November 2026 · stopped · counted: once*

**Question.** Can atlas-mini-h be taught on PHerc 0211 to draw one surface a sheet instead of two?

**What we did.** We trained the last part of the net on our own strips from seven tall slabs. Once with the strips alone, once with the unchanged net as a teacher wherever we had no strip. Two other slabs served as the check.

**Result.** It learned to stay silent. Doubled layers fell from 0.528 to 0.1355 and 0.3314, but touching sheets told apart fell as well, from 0.5388 to 0.294 and 0.4122. Stopped, because the doubled layers may be real neighbours.

**Limits.** Read once on the Mac's graphics chip. Our strips cover only a few per cent of the papyrus.

**For others.** If the lessons show only some of the sheets, a net learns to leave sheets out. Count the missed ones, not only the doubles.

<a id="teach-a-net-to-keep-touching-sheets-apart"></a>
### 5.11 Teach a surface net to keep touching sheets apart

*29 November 2026 · built, never tested · counted: first look*

**Question.** Can the net learn from the raw scan alone, with labels only where two layers clearly show as two?

**What we did.** We wrote the program that makes such labels, tried it on a few windows, and wrote down the bars and two controls with wrong labels.

**Result.** The training was never run.

**Limits.** No number on papyrus exists.

<a id="which-map-counts-steadier"></a>
### 5.12 Which surface map gives the steadier count?

*29 November 2026 · not shown · counted: once*

**Question.** Between two known strips, on which map does the number of layers change less from place to place?

**What we did.** We counted the layers of atlas-mini-h and surface-m7 between pairs of our strips and compared neighbouring places, where the number should stay the same.

**Result.** No winner. Where sheets touch, the count of atlas-mini-h changed less often (0.518 against 0.564). Where they lie apart, that of surface-m7 did (0.336 against 0.432).

**Limits.** A steady count can be steadily wrong.

**For others.** A map per zone may do better than one map for all: one where sheets touch, one where they don't.

<a id="a-second-map-as-witness-for-missed-turns"></a>
### 5.13 A second map as witness for missed turns

*2 December 2026 · worked in part · counted: once*

**Question.** Where surface-m7 shows one step between two sheets, does atlas-mini-h show the turn it misses?

**What we did.** For every pair of neighbouring sheets in twelve slabs we counted the surfaces that HerculeX had traced on atlas-mini-h between them.

**Result.** Often, with false alarms. It shows a surface in about 60 to 84 % of the missed turns, but also in 11 to 17 % of the gaps that hold one turn.

**Limits.** The truth is our own careful turn numbering, inner turns only. The shares were read on five of the slabs, and only where both ends of the gap were traced on the second map too.

<a id="count-layers-straight-from-the-scan"></a>
### 5.14 Counting layers straight from the scan's brightness

*3 December 2026 · did not work · counted: once*

**Question.** Can the layers along a ray be counted from the scan itself, without a surface map?

**What we did.** On rays through a good part of PHerc 0211 we tried several simple counters: brightness peaks, peaks after shearing, and rising edges. The best was chosen on some slabs and compared with the public surface map (surface-m7) on others.

**Result.** The best counter agrees with the map on single layers at 0.37, where 1 is perfect and 0.9 was asked. The scan shows about 2 edges for each sheet of the map, because the fibre layers show up too.

**Limits.** The map is itself no perfect answer. One scroll at one voxel size.

**For others.** Bright and dark along one ray is mostly fibre and texture; a sheet has to be seen as a surface.

<a id="one-surface-for-a-wide-band"></a>
### 5.15 One surface in the middle of a wide band

*4 December 2026 · did not work · counted: first look*

**Question.** May a program lay one surface in the middle of a wide band of the surface map?

**What we did.** The public surface map says only yes or no at each voxel. Where a band is 11 voxels or more wide, HerculeX (Adam Betka's public tracer) finds no surface with our settings, because the smoothed band is flat. We built a changed copy that lays one surface in the middle of such bands, and tested it in a good slab of PHerc 0211 with known numbers.

**Result.** Of the new surface points 5.7-8.6 % lie between two numbered sheets, against 0.05 % of the normal ones. Bands of 6-16 voxels are often two sheets that the map has fused. So we did not use it: the hole was the safer answer.

**Limits.** Only a few in a hundred of the new points could be judged.

**For others.** A wide band in a yes-or-no map may be one thick sheet or two fused ones; only the scan or a map with grey values can tell.

<a id="net-through-a-pressed-band"></a>
### 5.16 A net to carry the count over a long stretch

*6 December 2026 · did not work · counted: once*

**Question.** Can a net learn to carry turn numbers up over a stretch where layers are pressed together?

**What we did.** As a first step we taught two sizes of a net on clean stretches: known numbers at the lower end, and the question which number each sheet has at the upper end.

**Result.** No. 87.9 % and 87.6 % of the answers were wrong, which is worse than going straight up (14-32 % right). The net had learned the order of the sheets but not their number.

**Limits.** Clean ground only; the pressed band itself was never tried.

**For others.** Check first that a net can see as far as the count has to travel; ours could not.

<a id="what-does-the-touch-net-look-at"></a>
### 5.17 Does the touch net look at the scan at all?

*6 December 2026 · not shown · counted: once*

**Question.** Which part of its input does the net for touching sheets live on?

**What we did.** We taught it again without the scan and again without the neighbouring pieces, and asked each version on lessons kept out in turn.

**Result.** Mostly on the outlines of the pieces. With everything it was right on 99.34 %, without the scan on 99.36 %. Of 59 hard cases it got 53 with everything, 51 without the scan and 45 without the neighbours.

**Limits.** That the scan helps is not shown; two cases more or less may be luck.

**For others.** Take the scan away once: a net for images may live on outlines alone.

<a id="teaching-a-net-to-say-neither"></a>
### 5.18 Teaching a net to say "neither"

*6 December 2026 · worked in part · counted: once*

**Question.** Does a net that may answer "neither" make fewer sure mistakes?

**What we did.** The net had to choose the better of two sheets. We took the true one out of many lessons, sometimes with a wrong sheet in its place, and gave the net a second question: is this the same sheet at all?

**Result.** Yes, on lessons kept out in turn. If the true sheet was missing, it was sure of a wrong one in 0.02 % of the cases (1 of 4,119) instead of 0.51 %. Its other answers stayed as good (99.38 %).

**Limits.** Measured on the lessons themselves, kept out in turn, not on new ground.

**For others.** A net that picks the better of two is always sure of something; teach it cases where none is right.

<a id="atlas-mini-h-where-sheets-touch"></a>
### 5.19 atlas-mini-h where sheets are pressed together

*6 December 2026 · did not work · counted: once*

**Question.** Does the public net atlas-mini-h follow single sheets where they are pressed together?

**What we did.** We ran atlas-mini-h with its public weights on small blocks of PHerc 0211: some where our own strips are good, and some where our links fail because the sheets touch.

**Result.** On good strips it agreed with ours, 0.949 of the points. In the pressed places it covered 0.131 of the gaps, where 0.50 was asked, and in 0.709 of the small cells one of its sheets held two or more layers.

**Limits.** A few dozen small blocks, no training on this scroll; our use may be the reason. Read once on the Mac's graphics chip.

Told at length on the page *turn-numbers*.

<a id="our-run-of-the-public-surface-net"></a>
### 5.20 Our own run of the public surface net

*7 December 2026 · not shown · counted: once*

**Question.** Does our own run of the public surface net give back the published surface map?

**What we did.** We wanted a finer map of sheets that touch. As a control we first ran the public net on one box of PHerc 0211 and compared the result with the published map (surface-m7).

**Result.** The two did not match: their overlap (Dice score) was 0.72, and 28 % of the marked points in either map were not marked in the other. We stopped there.

**Limits.** One box, one of the net's public weights, a compressed copy of the scan, read once on the Mac's graphics chip. Which of these made the difference is not known; our use may be the reason.

**For others.** Get the published result back before you build on your own run of a net.

<a id="another-public-surface-net"></a>
### 5.21 Another public surface net on PHerc 0211

*8 December 2026 · did not work · counted: once*

**Question.** Does a second public surface net show the sheets where our tracing has holes?

**What we did.** We ran the Challenge team's surface_recto_3dunet, which was taught on finer scans, on one small block of the coarse scan of PHerc 0211.

**Result.** Not in our use. Its answer was flat: half of the block lies below 0.343, and no voxel reaches 0.8, so no line of a sheet can be cut out of it.

**Limits.** One block, with windows half as wide as in its training and at a voxel size it was not made for. Our use may be the reason.

<a id="teach-the-surface-net-at-folds"></a>
### 5.22 Teaching the surface-map net at folds

*11 December 2026 · did not work · counted: once*

**Question.** Does the public net behind the surface map help our tracer round the bend after more lessons at folds?

**What we did.** We taught it further on places where our careful numbering shows the bend, then ran the same tracer once on 60 ends that had not been used.

**Result.** It gave a checkable answer at only 6 of the 60 ends, 5 / 6 right, exactly as before the lessons.

**Limits.** The tracer and its settings came from the test before.

Told at length on the page *turn-numbers*.

<a id="why-the-lessons-at-folds-did-nothing"></a>
### 5.23 Why the lessons at the folds did nothing

*11 December 2026 · did not work · counted: once*

**Question.** Can a surface-map net learn at all to leave a gap where two sheets touch at a fold?

**What we did.** We asked the taught net about its own lessons and then tried four other recipes with heavier labels, soft copies of the old net and made-up bends. A recipe had to improve at least on its own practice ends. The truth here is our own careful numbering.

**Result.** After the first lessons not one of 22 practice ends had changed, and none of the four recipes helped. The reason lies in the scan: where the path goes wrong the sheets touch, and brightness tells the sheet from the gap only at .43, where one half is guessing.

**Limits.** Few practice places, all in one part of the scroll.

**For others.** If a net can't fit its own lessons, look for the missing signal in the data before you add more lessons.

<a id="sheets-drawn-in-empty-air"></a>
### 5.24 Sheets drawn in empty air

*12 December 2026 · worked in part · counted: once*

**Question.** Does the public surface map show untraced papyrus outside our outermost traced turns?

**What we did.** We looked up the scan at every place where the map shows a layer beyond our tracing. Outside the scroll the published scan is blanked to zero.

**Result.** Most of it is no papyrus: 86.4 % of the layers just past our tracing and 94.3 % of those further out lie where the scan holds only zeros. Of 318 cm2 about 41 cm2 is left, mostly at the foot of the scroll.

**Limits.** If the blanking cuts off real outer turns, this scan can't show it.

**For others.** Check that the scan has a value at every place where a surface map draws a sheet.

<a id="a-small-net-that-counts-sheets"></a>
### 5.25 A small net that counts touching sheets

*22 December 2026 · not shown · counted: once*

**Question.** Can a small net, taught on contacts that we put together ourselves, tell two touching sheets from one?

**What we did.** Single sheets cut from scans of PHerc 0139 and 0814 were laid against each other, so the truth is known. The net learned from these stacks and was asked once about real places of PHerc 0139 it had not learned from.

**Result.** Not shown. It told contacts from single sheets in .913 of the pairs, the public surface map in .877: +.036 [-.034, +.097]. With every place counted only once it is ahead by +.017 [-.054, +.086].

**Limits.** The net mostly follows the thickness of the papyrus. The test had a few blocks of one scroll.

**For others.** Count every place once; places that came back several times made our net look better than it is.

<a id="does-an-orderly-map-promise-a-good-sheet"></a>
### 5.26 Does an orderly map promise a good sheet?

*25 December 2026 · did not work · counted: once*

**Question.** If the layers of the surface map all run one way at a place, will our program lay a right sheet there?

**What we did.** Before laying anything we asked the public map in a small box whether its layers run one way. On PHerc 0139 we then compared the answer with squares already laid.

**Result.** It doesn't tell there: 6 of 13 right squares lay at orderly places, and so did 4 of 6 wrong ones.

**Limits.** Few squares of one scroll. We kept the question all the same, because it saves loading.

**For others.** Test such a door on a scroll with known sheets before you count what it lets through.

<a id="following-a-sheet-with-a-winding-model"></a>
### 5.27 Following one sheet with a public winding model

*25 to 26 December 2026 · not shown · counted: once*

**Question.** Can the Challenge team's public winding model (WSM) guide a sheet through a place where our own program slips onto the neighbour?

**What we did.** We wrote a follower that joins the model's answers from block to block, tried it at an easy place of PHerc 0139 and then once at the hard place.

**Result.** Not in our hands. At the hard place .393 of its points lay on the published sheet, where .50 was the least we asked, and five of eight joins were refused. Our own program had .268 there.

**Limits.** One place, one try, with a program of our own round the model; our use may be the reason. It was version 3 of the model.

**Later.** With the same version others have laid long public strips of whole scrolls, joined in another way (see How to read it on the first page). So this test speaks about our follower, not about the model.

**For others.** If many joins between blocks are refused, don't trust the sheet.

<a id="winding-surface-model-on-our-mac"></a>
### 5.28 The winding surface model on one Mac

*25 to 26 December 2026 · stopped · counted: once*

**Question.** Does the Challenge team's winding surface model lay a sheet better than our own program?

**What we did.** We rewrote the public model's forward pass for a Mac and planned a small sample on PHerc 0139 against the public sheets, with a chain of steps that stops at the first bar it misses.

**Result.** The first step ended after 0.6 minutes because the graphics chip ran out of memory, and the rest of the chain never ran.

**Limits.** This says something about our use of the model on one Mac, and nothing about the model.

**Later.** A follower built round the model did run at one hard place and fell short (see: following a sheet with a winding model).

**For others.** Measure a net's memory on one block before you plan a chain of steps on it.

<a id="torn-map-or-torn-papyrus"></a>
### 5.29 Torn map or torn papyrus: who knows the way?

*26 December 2026 · not shown · counted: once*

**Question.** Where the public surface map looks disorderly, does the raw scan show better which way the sheet runs?

**What we did.** On PHerc 0139 we took 40 points on published turns, so the true direction is known, at places where our test calls the map disorderly. We asked the map, the raw scan, and the plain roundness of the roll.

**Result.** No better: within 10 degrees the map was right at 34 points, the raw scan at 33, roundness alone at 5. So the direction is not what is missing there.

**Limits.** The published turns were traced where they could be followed, which flatters both. On made-up solid papyrus the scan test took cracks for layers.

**For others.** Put the work into following and joining sheets, not into a better map of directions.

<a id="where-the-map-looks-orderly"></a>
### 5.30 Where does the public surface map look orderly?

*25 to 26 December 2026 · worked in part · counted: once*

**Question.** At how many random places of a scroll do the layers of the public surface map all run one way?

**What we did.** We drew hundreds of places by lot and looked at a small box of the public surface map at each. A place counts as orderly if the layers run one way and go on through the box.

**Result.** On PHerc 0826 it is .321 of the places, on PHerc 0211 .144, on PHerc 0268 .018. On PHerc 0139, where our laying works best, it is .490.

**Limits.** It measures the map, not the papyrus. An orderly place is not yet a sheet that can be laid right.

**For others.** Ask the surface map at random places before you choose a scroll to unroll.
