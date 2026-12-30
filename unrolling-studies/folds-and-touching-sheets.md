# 3. Folds and touching sheets

79 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 3.1 | [Do fibres show which layer belongs to which sheet?](#fibres-at-touching-sheets) | Too weak to use. The rule held for 59.3 % of 4,836 pairs, 65 % was needed. For tightly pressed pairs it held for 48.5 %, and the shifted control gave 46.8 %. | did not work | once |
| 3.2 | [The fibre rule in an ordinary scan](#fibres-in-an-ordinary-scan) | Only weakly. The link had a median of +0.088 on one part and +0.018 on the other; shuffled it was -0.006 and -0.012. | did not work | once |
| 3.3 | [Placing pressed sheets by equal thickness](#sheets-placed-by-equal-thickness) | No better than chance: 65.0 % within three voxels against 66.4 %. | did not work | once |
| 3.4 | [Are lines that hold two sheets thicker?](#are-doubled-lines-thicker) | No: 6.45 voxels against 6.92 in the outer third, and 6.42 against 6.46 further in. | did not work | once |
| 3.5 | [Fibre flips inside pressed bundles](#fibre-flips-inside-pressed-bundles) | No: it hit the border within 3 voxels at 0.285 of the places, a control at 0.315. | did not work | once |
| 3.6 | [Filling a sheet between two others](#filling-a-sheet-between-two) | No: 59.4 % of the fills were wrong with the simple rule and 64.5 % with the grouped one. | did not work | once |
| 3.7 | [Our own finders for missed sheets](#own-finders-for-missed-sheets) | Not at a fair price. They found 0.71 and 0.76 of them only by going off 5 and 8 times as often as the map. At its rate they found 0.22 and 0.08, the map 0.29 and 0.24. | did not work | once |
| 3.8 | [Finding folds by their turning point](#finding-folds-by-their-turning-point) | No: both arms of a fold could be followed at 3.7 % of them, at clean places at 2.1 %. Of 12 looked at, 1 was a real turn of a sheet. | did not work | once |
| 3.9 | [What our sheets do at folds](#what-sheets-do-at-folds) | It passes by: at 59.8 % of the lost surface it follows the smooth sheets round the fold, at 32.4 % it cuts straight through. | worked in part | once |
| 3.10 | [A faint sheet between two clear ones](#a-faint-sheet-between-two) | Placing works a little better than the middle between the neighbours: 0.042 against 0.068 of the spacing. The chain gave back only 0.227 and then 0.279 of the sheet; 0.90 was needed. | did not work | once |
| 3.11 | [Starting inside the folds](#starting-inside-folds) | No: 21 of 60 crossed to another sheet, 18 were unclear and 21 passed. | did not work | once |
| 3.12 | [Tell the two faces of a sheet by their fibres](#fibres-on-the-two-faces-of-a-sheet) | Not in this scan. In 0 of 16 clean strips could the two faces be told apart. On curved patches 121 of 229 known sheets had the right order, about what a coin gives. The question "face or sheet" got no answer. | did not work | void |
| 3.13 | [What are traced surfaces that lie on each other?](#surfaces-stacked-on-each-other) | Neither, mostly. Of 34,876 pairs only 2 were copies of one layer. 97 % of the shared area is surfaces that cross each other or are not parallel. | worked in part | once |
| 3.14 | [Follow a sheet round a sharp bend in one cut](#follow-a-sheet-round-a-sharp-bend) | Never: 0 of 98. It ran straight on into the neighbouring layers. | did not work | once |
| 3.15 | [Are layers that touch across a crease one turn?](#layers-that-touch-across-a-crease) ◊ | Not reliably. It held for 0.85 of the points in the best slab and 0.38 over all 18; 0.95 was asked. Pairing at equal depth was right in 0.17. | did not work | once |
| 3.16 | [Cross a fold only at heights where it is open](#cross-a-fold-where-it-is-open) ◊ | No version came near: 2 crossings right and 3 wrong, most starts without an answer. Even a perfect choice of height would not save it. At gaps under eight voxels the nearest piece ahead is the same sheet in only 45 % of the cases at one fold and 63 % at the other. | did not work | once |
| 3.17 | [Find loose plies by counting round a triangle](#plies-by-counting-round-a-triangle) ◊ | A weak sign. It found 6 of 16 split sheets and merged 3 of 371 pairs of real turns. The tracer's own solve finds 9 of 16 with 5 of 371. | not shown | first look |
| 3.18 | [Follow single fibres round a fold](#follow-single-fibres-round-a-fold) ◊ | It is careful and mostly stops. Through the inner folds it got 11 times rightly and 2 times wrongly, both with high confidence. Through the outer folds it never got (0 of 48), and never once round the roll (0 of 18). | did not work | once |
| 3.19 | [Follow the bright ridge across a fold](#ridge-follower-across-a-fold) ◊ | No. 0 of 12 pairs passed, and 12 of 27 traces came out on a wrong sheet. The controls passed about as often as the real starts. | did not work | once |
| 3.20 | [Is a closed bend in the map one sheet?](#closed-bends-in-the-surface-map) ◊ | Not by itself: 0.512 at one fold and 0.726 at the other. If one traced piece runs through both arms it is 0.964 and 0.982, if two different pieces 0.131 and 0.142. | worked in part | once |
| 3.21 | [Match torn sheet ends across a crack](#match-sheet-ends-across-a-crack) | No. The best partners were alike by 0.22 to 0.28, shifted ones by 0.18 to 0.26. That is chance. | did not work | first look |
| 3.22 | [Pair layers by their rank across a fold](#pair-layers-by-their-rank-across-a-fold) ◊ | Rarely: 433 of 1909 pairs were right at one fold (23 %), 194 of 758 at the other (26 %). | did not work | once |
| 3.23 | [Recognise a sheet by its pattern beyond a fold](#scan-pattern-through-a-fold) | No. The likeness through the fold was 0.06 to 0.18; a shift in height gives 0.05 to 0.22. Even 40 voxels along the same arm it is only 0.11 to 0.21. | did not work | once |
| 3.24 | [Spot the two plies of one sheet in a trace](#two-plies-of-one-sheet-in-the-trace) ◊ | No. It merged 2 of 173 pairs that are two turns, where 1 was allowed, and found 3 of 13 split sheets, where 7 were asked. | did not work | once |
| 3.25 | [The cheapest path round a fold](#cheapest-path-round-a-fold) | Never, 0 of 28. The path always cut across the fold, even when a step across the sheet cost 100 times as much. | did not work | once |
| 3.26 | [Which crossings of a fold can be trusted?](#which-crossings-of-a-fold-to-trust) ◊ | Not surely enough. The best rule left 10 crossings that could be scored, 9 of them right (90 %), against 55 % without a rule; 95 % was asked. It would not have caught the slip that made us look for one. | not shown | once |
| 3.27 | [Brightness along the height as a sheet's barcode](#brightness-pattern-as-a-barcode) ◊ | For outer sheets the right partner came first in 15 of 83 cases (18 %), where guessing gives about 20-30 %; for inner sheets in 64 of 179 (36 %). The control shows why: 40 voxels further along the same sheet its pattern still wins in 80 to 87 % of cases, 180 voxels further in only 22 to 34 %. | did not work | first look |
| 3.28 | [Cross where the fold is open, then follow down](#cross-where-the-fold-is-open) ◊ | Near the centre all 61 of 61 answers that could be judged were right, but it answered at only 64 of 221 places, and only 1 answer came from the part of the test that no earlier try had touched. Further out it hardly answers at all: 1 of 1437 sheets in one survey and 0 of 110 in another. | worked in part | once |
| 3.29 | [Going round the fold at its most rounded height](#cross-at-the-rounded-end) ◊ | Of 9472 sheet ends at one fold only 29 went round in the map and 25 more bent over to the other side. Both trial places gave wrong numbers, and even where two ways of crossing agreed the answer was 1 turn off. | did not work | once |
| 3.30 | [Matching the ends of pieces across a fold](#match-piece-ends-across-the-fold) ◊ | For the outer sheets the right partner was the first choice in 1 of 8 cases and was missing among the candidates in 4 of 8. The true partner had the longest contact with the trace in 0 of 5 cases; each time a wrong neighbour ran along it for longer. Partners of inner sheets end 2-32 voxels apart, those of outer sheets 100-135. | did not work | first look |
| 3.31 | [Matching the layers on two faces of a crack](#match-the-two-faces-of-a-crack) ◊ | Not one of the 120 planes gave a match that held on the planes beside it. The reason: the true partner lies on the other face at all in only 109 of 679 cases (16 %). And the three features tell true partners from strangers no better than guessing (0.528, guessing gives 0.5). | did not work | once |
| 3.32 | [Starting the trace again behind the fold](#start-again-behind-the-fold) ◊ | No rule found the right sheet: at every shift the landings scattered by 2 sheets to both sides. Of 116 clean landings 22 lay on the right sheet (19 %). Heights that agreed with each other agreed on the same wrong sheet 25 times and on the right one 3 times. | did not work | first look |
| 3.33 | [Train the team's sheet tracer on fold ends](#train-a-sheet-tracer-on-fold-ends) ◊ | No. In the one final test of the first round 16 of 57 starts came out on the right sheet, 10 more had points of another sheet in them, none came out wholly on a wrong one, 30 stopped before the fold and 1 lost its start. On the two easier sides 61 and 71 % of those that could be scored were right; 95 % was asked. A second round, read on practice folds only, went from 7 right to 9; its final test was never made. | did not work | once |
| 3.34 | [Where a sheet trace loses its sheet at a fold](#traces-slide-along-the-fold) ◊ | No trace from the outer sheets got round the fold. All 8 of 8 stayed on their sheet up to the fold and then slid outward along its crack; 0 of 8 had jumped to a neighbour before. Of 22 inner traces 19 slid along the crack too. | did not work | first look |
| 3.35 | [Do traced pieces run round the bends?](#do-pieces-run-round-the-bends) | Almost none: 0.6 % of the traced points at one bend and 2.2 % at the other lie in such pieces. Only 2 pieces go once round the roll. And in the outermost turns 86 % of the traced surface lies near a bend. | did not work | once |
| 3.36 | [Growers run along the crease in the outer turns](#growers-run-along-the-crease) | Mostly not. 99 % of the outer points lie in the bends. Further out 88-94 % of the parts are thin lines that run outward along the crease, across the sheets. | did not work | once |
| 3.37 | [Small signs that two sheets touch](#signs-of-a-touching-place) | Not well enough. The tracer's measures told such places from others at 0.62-0.77 and the width at 0.49-0.53, where guessing gives one half. The order of the pieces gave an answer at 17 % of the outer places. | did not work | once |
| 3.38 | [Where tracers slip to the next sheet](#where-tracers-slip) | 26 % were caught. At 94-96 % of 3,410 such places the two sheets touch, and the piece runs smoothly over. In the outer turns all three tools slip: 40-43 %, 28-39 % and 28-43 % of the pieces that could be tested. | worked in part | once |
| 3.39 | [A first net for touching sheets: lessons too easy](#net-for-touching-sheets-first-try) ◊ | Nothing shown. It was right on 60 of 61 cases, and always going straight on is right on 59 of 61. Only 2 hard cases were among them. | not shown | once |
| 3.40 | [A net that says which sheet goes on](#net-for-touching-sheets) ◊ | It was right on 99.66 %, straight on is right on 97.14 %. Of the 76 places where straight on is wrong it got 69. | worked in part | once |
| 3.41 | [Do fibres lead through a touching place?](#fibres-through-a-touching-place) ◊ | Not well enough: 69.3 % of the votes stayed on the right sheet. At 25 places where the tracer had really slipped, the fibres went along with the slip 9 times and against it 4 times. | did not work | once |
| 3.42 | [Following a sheet over the crease in the scan](#following-a-sheet-over-the-crease) ◊ | No: 34 of 292 were right (11.6 %), and 90 % had been asked for. So the net was not built. | did not work | once |
| 3.43 | [How long do two sheets touch?](#how-long-do-sheets-touch) | Mostly not far: 59 % part again within 16 voxels and 76 % within 32. 13 % stay together for 64 voxels or more. | worked in part | once |
| 3.44 | [Keeping a grower on its sheet at the bends](#keeping-a-grower-on-its-sheet) | In one slab 16 of 17 traces then stayed on one sheet, 2 of 17 before. In two others it was 12 of 13 and 7 of 8, none before. In a fourth slab it did not help: 3-4 of 21 at best. | worked in part | once |
| 3.45 | [Sending a sheet tracer through the crease](#sheet-tracer-through-the-crease) | It gave no new connection. Every trace that crossed slid by 230-265 voxels inside the crease, which is many sheets. | did not work | once |
| 3.46 | [The net for touching sheets further out](#touch-net-further-out) ◊ | Not shown. At 200 places it was right each time, but so is going straight on, and no hard case was among them. For the second test at most 4 places could be checked where 8 were needed. | not shown | once |
| 3.47 | [Walking round a touching place](#walking-round-a-touching-place) ◊ | Not surely enough. In one form 112 of 125 answers were right (90 %), in a second form 90 of 109 (83 %) where a real way round was needed. To teach or to number with it, 99 % would have been needed. | did not work | once |
| 3.48 | [Why the grower still failed in one slab](#why-the-grower-failed-in-one-slab) | 17 of 24 traces (71 %) then stayed on one sheet, against 1 of 24 before. | worked in part | once |
| 3.49 | [Turn numbers that grow outward along the folds](#growth-creeps-out-along-the-folds) | All 16 new outer pieces lay within 5 degrees of the tip of a fold. Pieces with 34.81 % of the points had to be taken back, and 7,906 of these 12,167 points were one turn off. | did not work | once |
| 3.50 | [Splitting traced pieces that hold two sheets](#split-pieces-that-hold-two-sheets) | In all 31 merged cases the program gave no answer. Among the others one case went badly wrong: 441 points were joined to the wrong sheet, a weighted share of 0.0719 where 0.01 was allowed. | did not work | once |
| 3.51 | [Cutting off the stretch where two pieces touch](#cut-off-the-touching-stretch) ◊ | Only 24.5 % of the points cut off were wrong, and 40 % had been asked. Mostly two sheets really touch there and both numbers are right. | did not work | once |
| 3.52 | [A detector for touching sheets](#a-detector-for-touching-sheets) | When it said "two sheets" it was right with a share of 0.796, and it found 0.274 of them; both numbers missed the bar. | test was faulty | once |
| 3.53 | [A small model that picks the next piece](#a-small-model-that-picks-the-next-piece) ◊ | On 102 ends it was right in 68.6 % of cases; the nearest piece was right in 57.8 %. That is no better than the best simple rules, so we did not go on to a large net. | did not work | once |
| 3.54 | [A small net that looks for hidden turns](#small-net-for-hidden-turns) ◊ | In its surer half it found 0 % of the 417 hidden turns, and 50 % had been asked. | did not work | once |
| 3.55 | [Can lines of text tell which sheet goes on?](#can-lines-of-text-decide-a-fold) | On that sheet the nearer spot fitted better in 2,327 of 2,329 pairs. But at 0 of the 134 fold ends there was anything to compare, so the way is closed with today's maps and surfaces. | did not work | once |
| 3.56 | [Do the signs at a fold fail together?](#do-signs-at-a-fold-fail-together) ◊ | If one sign from the scan or the surface map was wrong, the next one was wrong too in 0.79-0.85 of the cases. Agreement picked only the easy ends, where the nearest piece is right anyway. | did not work | once |
| 3.57 | [Following the sheet round the bend in the scan](#follow-the-sheet-round-the-bend) ◊ | The best was right 23 / 26 times, but gave a checkable answer at only 14.9 % of the ends; 95 % right had been asked. | did not work | once |
| 3.58 | [Is a gap inside a sheet or between two?](#fibre-angle-between-the-faces-of-a-gap) ◊ | They did not differ: telling the two kinds apart worked at 0.43 to 0.49, where one half is guessing. | did not work | first look |
| 3.59 | [Once round the roll as a check on two folds](#round-the-roll-and-back-to-the-start) | There were only 4 such rounds. To show 99 % one needs at least 299 of them, so we did not build the check. | stopped | first look |
| 3.60 | [One sheet split in two, or two sheets?](#one-sheet-split-in-two-or-two-sheets) ◊ | When it said "one sheet", it was right in 98.3 % of cases. But 98 % of the lines it wanted to merge were already counted as one by our best counter, so nothing was gained. | did not work | once |
| 3.61 | [Pairing the layers at a fold by their order](#pair-the-layers-at-a-fold-by-order) ◊ | Plain order was right for 13.6 % of the pairs, with gaps 18.2 %; 90 % had been asked. | did not work | once |
| 3.62 | [Rules that pick the next piece at a fold](#rules-for-the-next-piece-at-a-fold) ◊ | The best rule, the gapless path, was right 37 / 54 times, and 99 % had been asked. | did not work | once |
| 3.63 | [The net "same sheet or not?" at single ends](#same-sheet-net-at-single-ends) ◊ | It was right 64 / 80 times (80.0 %), too few for the certainty we had asked for. The nearest piece was right in 62.5 %. | did not work | twice |
| 3.64 | [VC3D's automatic grower at the folds](#the-automatic-grower-of-vc3d-at-folds) ◊ | At the 9 ends with no traced continuation nearby it was never right and landed on a wrong turn at five or six: it runs straight on. | did not work | first look |
| 3.65 | [What is missing in the tracing beside a fold?](#what-is-missing-beside-a-fold) ◊ | About half of the lines (48.9 %) had one traced layer, 15.8 % had two or more, and only some 7.5 % were real sheets without a trace. Adding them closed 30 of the 1,491 gaps between known turns: the missing turns can't be seen as separate lines in the map. | did not work | once |
| 3.66 | [Where the folds cannot be crossed](#where-the-folds-cannot-be-crossed) | In 239 of 497 cells (48 %) hardly anything runs through. Only in 3.4 % of these does the next slab have a clean crossing, so the bad places run as columns along the scroll. | worked in part | once |
| 3.67 | [Block the neighbouring sheets, then follow the bend](#block-the-neighbours-and-follow-the-bend) ◊ | On the pieces that we had cut it was right 160 / 160 times and answered 67.5 %. On real ends it was right 33/35 times, but gave a checkable answer at only 18.9 %. | worked in part | once |
| 3.68 | [How many sheets does a wide gap hide?](#how-many-sheets-does-a-gap-hide) | When the rule said one hidden sheet it was right in 0.799 of the gaps. When it said two it was right in only 0.248, mostly because there was only one. | test was faulty | once |
| 3.69 | [More ways round the fold that failed](#more-ways-round-the-fold) ◊ | The detour over the next slabs was right in 41.9 % of its answers. Chains of layers could help at 0/134 ends and matching the ends with one another at 1/134; the way round the other fold fell short too. | did not work | first look |
| 3.70 | [The layer spacing as a barcode](#layer-spacing-as-a-barcode) ◊ | The likeness fell from 0.41 nearby to 0.03 farther on, as low as between neighbours. Over the length of a bend it is already too weak. | did not work | first look |
| 3.71 | [The solver asked at single ends](#the-solver-at-single-ends) ◊ | At its surer ends it was right 50/52 times but answered only 28.4 % of the ends, where 30 % had been asked. The five other measures were no better. | did not work | once |
| 3.72 | [Voting through pieces that cross the fold](#vote-through-pieces-that-cross-the-fold) ◊ | At best 72 % of the answers were right, at 10-15 % of the ends. | did not work | first look |
| 3.73 | [What lies in the wide gaps between traced layers?](#what-lies-in-the-gaps-between-traced-layers) | They are full of material: only 0.3-0.7 % of the wide gaps hold no bright line at all, against 40 % of the normal ones. But the number of bright lines does not count sheets, for it finds 0.79 of them even between two sheets that lie next to each other. | worked in part | once |
| 3.74 | [A net that grows one sheet from a seed](#flood-filling-net-for-one-sheet) | It follows a sheet well, about 70 % of it, but 10 to 15 % of what it grows lies on the neighbouring sheet. We had allowed 5 %, and no round got there. | did not work | once |
| 3.75 | [Does a rough guide stop the net from hopping?](#telling-the-net-where-its-sheet-runs) | With the guide .045 of what it grew lay on the neighbour, without it .147. It also found more of the sheet, .776 against .660. | worked in part | first look |
| 3.76 | [Splitting touching sheets by the map's own directions](#splitting-sheets-by-their-directions) | On the scroll it changed nothing that can be told from chance. It covered .147 of the gaps (.131 before our step, .25 asked), and the merge rate was .687 (.709 before, .15 asked). | did not work | once |
| 3.77 | [ScrollFiesta where sheets touch, in our hands](#scrollfiesta-where-sheets-touch) | Not shown, the way we used it. We gave it single blocks without the step that joins them, so this says nothing about the tool. | not shown | once |
| 3.78 | [The same gap on PHerc 0211: not seen](#the-same-gap-on-pherc-0211) | No. The dip told the two kinds apart in .59 of the pairs [.55, .63]; we had asked for .75, and guessing gives half. | did not work | once |
| 3.79 | [Where two sheets touch, is the second one visible?](#is-the-second-sheet-in-the-scan) | Near the place where the sheets part, yes: the dip tells contact from single sheet in .93 of the pairs [.88, .96], at equal thickness in .84; guessing gives half. Deeper inside a contact the gap is left in only .35 to .46 of the columns, even in the sharper scan. | worked in part | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="fibres-at-touching-sheets"></a>
### 3.1 Do fibres show which layer belongs to which sheet?

*22 November 2026 · did not work · counted: once*

**Question.** Where two sheets touch, do the fibre directions show where one ends and the next begins?

**What we did.** A sheet has two layers with crossing fibres. In the sharp scan we looked at pairs of touching sheets and asked whether the directions sit as they should. The control shifted the pairs by half a sheet.

**Result.** Too weak to use. The rule held for 59.3 % of 4,836 pairs, 65 % was needed. For tightly pressed pairs it held for 48.5 %, and the shifted control gave 46.8 %.

**Limits.** One scroll and a few slices.

**For others.** Exactly where the help is needed, at pressed sheets, the fibres say least.

<a id="fibres-in-an-ordinary-scan"></a>
### 3.2 The fibre rule in an ordinary scan

*22 November 2026 · did not work · counted: once*

**Question.** Can the two fibre layers of a sheet be told apart in an ordinary, coarser scan?

**What we did.** The same rule about crossing fibre layers, tried on two parts of an ordinary scan of PHerc 0826, with a shuffled control.

**Result.** Only weakly. The link had a median of +0.088 on one part and +0.018 on the other; shuffled it was -0.006 and -0.012.

**Limits.** Two parts of one scroll.

<a id="sheets-placed-by-equal-thickness"></a>
### 3.3 Placing pressed sheets by equal thickness

*25 November 2026 · did not work · counted: once*

**Question.** If two outer sheets are known, can the ones pressed between them be placed at equal steps?

**What we did.** On PHerc 0343 we did so where sheets press together and compared it with equal steps that start at a random place.

**Result.** No better than chance: 65.0 % within three voxels against 66.4 %.

**Limits.** Measured against one published sheet of PHerc 0343.

<a id="are-doubled-lines-thicker"></a>
### 3.4 Are lines that hold two sheets thicker?

*26 November 2026 · did not work · counted: once*

**Question.** If the map draws two pressed sheets as one line, is that line thicker?

**What we did.** We measured the bright band in the scan where a count had come up one short, and elsewhere.

**Result.** No: 6.45 voxels against 6.92 in the outer third, and 6.42 against 6.46 further in.

**Limits.** The places come from a count that is itself often wrong.

<a id="fibre-flips-inside-pressed-bundles"></a>
### 3.5 Fibre flips inside pressed bundles

*26 November 2026 · did not work · counted: once*

**Question.** Does the change of fibre direction show where one pressed sheet ends?

**What we did.** We looked for the change inside bundles of pressed sheets with known borders.

**Result.** No: it hit the border within 3 voxels at 0.285 of the places, a control at 0.315.

**Limits.** A few bundles.

<a id="filling-a-sheet-between-two"></a>
### 3.6 Filling a sheet between two others

*26 November 2026 · did not work · counted: once*

**Question.** If a sheet is missing between two known ones, can it be put in where the scan has a weak line?

**What we did.** We took away sheets that were known and filled them in again by a simple and by a grouped rule.

**Result.** No: 59.4 % of the fills were wrong with the simple rule and 64.5 % with the grouped one.

**Limits.** PHerc 0211 only.

<a id="own-finders-for-missed-sheets"></a>
### 3.7 Our own finders for missed sheets

*26 November 2026 · did not work · counted: once*

**Question.** Can two small detectors of ours find sheets that the public map leaves out?

**What we did.** They looked for sheets in the gaps of the map, at places where the answer was known.

**Result.** Not at a fair price. They found 0.71 and 0.76 of them only by going off 5 and 8 times as often as the map. At its rate they found 0.22 and 0.08, the map 0.29 and 0.24.

**Limits.** PHerc 0211 only.

**For others.** Compare detectors at the same rate of false alarms.

<a id="finding-folds-by-their-turning-point"></a>
### 3.8 Finding folds by their turning point

*27 November 2026 · did not work · counted: once*

**Question.** Can a fold be found where the direction of a sheet turns back?

**What we did.** In slices of the scan we looked for ridges that turn against their surroundings, at known folds and at clean places.

**Result.** No: both arms of a fold could be followed at 3.7 % of them, at clean places at 2.1 %. Of 12 looked at, 1 was a real turn of a sheet.

**Limits.** Two slabs of PHerc 0211.

**For others.** These folds are crumples and contacts, not hairpins.

<a id="what-sheets-do-at-folds"></a>
### 3.9 What our sheets do at folds

*27 November 2026 · worked in part · counted: once*

**Question.** What happens to a grown sheet when it comes to a fold?

**What we did.** An AI model looked at 18 folds of PHerc 0211 where the sheet was lost while growing.

**Result.** It passes by: at 59.8 % of the lost surface it follows the smooth sheets round the fold, at 32.4 % it cuts straight through.

**Limits.** Few folds, judged by eye.

<a id="a-faint-sheet-between-two"></a>
### 3.10 A faint sheet between two clear ones

*28 November 2026 · did not work · counted: once*

**Question.** Can a sheet that is too faint for the map be found between two clear neighbours?

**What we did.** We dimmed known sheets to 20 % of their contrast. A program put them back by the scan, and then the whole chain had to use them.

**Result.** Placing works a little better than the middle between the neighbours: 0.042 against 0.068 of the spacing. The chain gave back only 0.227 and then 0.279 of the sheet; 0.90 was needed.

**Limits.** Sheets dimmed by us, not truly faint ones.

<a id="starting-inside-folds"></a>
### 3.11 Starting inside the folds

*27 and 28 November 2026 · did not work · counted: once*

**Question.** Can folds be opened by starting to grow inside them?

**What we did.** New starts were put into folds, and an AI model judged 60 of the new tiles.

**Result.** No: 21 of 60 crossed to another sheet, 18 were unclear and 21 passed.

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="fibres-on-the-two-faces-of-a-sheet"></a>
### 3.12 Tell the two faces of a sheet by their fibres

*29 November 2026 · did not work · counted: void*

**Question.** Do the fibre directions show which face of a sheet one looks at, and so whether a second layer is a second face or a second sheet?

**What we did.** A sheet has fibres along the lines on its front and across on its back. We read the direction just inside and just outside of known sheets, on flat and on curved patches.

**Result.** Not in this scan. In 0 of 16 clean strips could the two faces be told apart. On curved patches 121 of 229 known sheets had the right order, about what a coin gives. The question "face or sheet" got no answer.

**Limits.** The tries failed on known sheets, so the unknown places were not read.

**For others.** Try such a sign on sheets you know first. Here that alone ended it.

<a id="surfaces-stacked-on-each-other"></a>
### 3.13 What are traced surfaces that lie on each other?

*29 November 2026 · worked in part · counted: once*

**Question.** Where two traced pieces lie close on each other, are they two copies of one layer or two sheets?

**What we did.** In one tall slab we took all close pairs of pieces and read the scan between them. A pair counted as a copy or as two sheets only if brightness, shape and width agreed.

**Result.** Neither, mostly. Of 34,876 pairs only 2 were copies of one layer. 97 % of the shared area is surfaces that cross each other or are not parallel.

**Limits.** One slab, traced on atlas-mini-h.

**For others.** Where two traces cross, at least one of them has left its sheet. Such places are good spots to cut.

<a id="follow-a-sheet-round-a-sharp-bend"></a>
### 3.14 Follow a sheet round a sharp bend in one cut

*1 December 2026 · did not work · counted: once*

**Question.** Can a program follow one sheet round a sharp bend inside a single cut?

**What we did.** A public sheet traced by hand passes two sharp bends. Our best follower started on it a little before each bend, from both sides, in many cuts, and had to come out on the sheet's other arm.

**Result.** Never: 0 of 98. It ran straight on into the neighbouring layers.

**Limits.** One sheet and two bends. At this voxel size each bend is a closed wedge in every cut.

**For others.** The bend can't be read in the plane of one cut. The person who traced it went round in space.

<a id="layers-that-touch-across-a-crease"></a>
### 3.15 Are layers that touch across a crease one turn?

*1 to 2 December 2026 · did not work · counted: once*

**Question.** At a crushed fold, are the two layers that meet across the crease always the same turn?

**What we did.** At a fold every turn should be a V round the crease, so the first layers on both sides belong together. We tested this on numbered inner turns, and on a public sheet traced by hand by pairing layers at equal depth on both sides.

**Result.** Not reliably. It held for 0.85 of the points in the best slab and 0.38 over all 18; 0.95 was asked. Pairing at equal depth was right in 0.17.

**Limits.** The truth is our own careful turn numbering, inner turns only. One hand-traced sheet.

**For others.** The flattened roll has three creases or more, not two. A line across the upper stack crosses one, and counts on its two sides need not agree.

<a id="cross-a-fold-where-it-is-open"></a>
### 3.16 Cross a fold only at heights where it is open

*2 December 2026 · did not work · counted: once*

**Question.** A fold is easier at some heights than at others. Can a sheet be carried to such a height, across, and back?

**What we did.** The trace walks along the height on one side, crosses where the next piece ahead is near and clear, and returns on the other side. The good heights had to be found without known numbers.

**Result.** No version came near: 2 crossings right and 3 wrong, most starts without an answer. Even a perfect choice of height would not save it. At gaps under eight voxels the nearest piece ahead is the same sheet in only 45 % of the cases at one fold and 63 % at the other.

**Limits.** The truth is our own careful turn numbering, inner turns only. Only a crossing from piece to piece was tried, not one in the scan itself.

**For others.** Traced pieces stop just before a fold. What lies nearest behind it is often the neighbour.

<a id="plies-by-counting-round-a-triangle"></a>
### 3.17 Find loose plies by counting round a triangle

*2 December 2026 · not shown · counted: first look*

**Question.** Does a sheet between two others add one to the count when one goes past it, and a loose ply nothing?

**What we did.** For two pieces one step apart we took a third one further out and compared the count to it from both. If both counts are equal, the two pieces lie at the same level and are plies of one sheet.

**Result.** A weak sign. It found 6 of 16 split sheets and merged 3 of 371 pairs of real turns. The tracer's own solve finds 9 of 16 with 5 of 371.

**Limits.** The truth is our own careful turn numbering, inner turns only. Few split sheets, and the rule was made on them.

<a id="follow-single-fibres-round-a-fold"></a>
### 3.18 Follow single fibres round a fold

*2 December 2026 · did not work · counted: once*

**Question.** Can the Challenge team's fibre follower carry a sheet through a fold?

**What we did.** We ran the team's neural fibre follower on PHerc 0211 from starts just before folds and before a full lap, where the numbers on both sides are known. A trace passes if it comes out on the same sheet.

**Result.** It is careful and mostly stops. Through the inner folds it got 11 times rightly and 2 times wrongly, both with high confidence. Through the outer folds it never got (0 of 48), and never once round the roll (0 of 18).

**Limits.** The follower's own model for the starting direction was missing; we used a plain stand-in from the scan. So our use may be the reason. Run partly on the Mac's graphics chip.

**For others.** Its errors sat where two sheets touch at the bend. High confidence did not mark them.

<a id="ridge-follower-across-a-fold"></a>
### 3.19 Follow the bright ridge across a fold

*2 December 2026 · did not work · counted: once*

**Question.** Can a simple follower of the bright ridge cross a fold in one cut and come out on the right sheet?

**What we did.** From known sheets at two folds the follower ran across in two neighbouring cuts, frozen before. A crossing counted only if both cuts passed, in both orders. A control started one sheet off.

**Result.** No. 0 of 12 pairs passed, and 12 of 27 traces came out on a wrong sheet. The controls passed about as often as the real starts.

**Limits.** Two folds of one slab.

**For others.** One cut does not decide a fold. The sheets end on both sides of a dark crack.

<a id="closed-bends-in-the-surface-map"></a>
### 3.20 Is a closed bend in the map one sheet?

*1 to 2 December 2026 · worked in part · counted: once*

**Question.** If the surface map shows a closed bend at a fold, do its two arms belong to the same sheet?

**What we did.** In many cuts we listed every bend that the map closes and compared the numbers of its two arms, at the two big folds of the middle part of the roll.

**Result.** Not by itself: 0.512 at one fold and 0.726 at the other. If one traced piece runs through both arms it is 0.964 and 0.982, if two different pieces 0.131 and 0.142.

**Limits.** The truth is our own careful turn numbering, inner turns only. It was made partly from the same traced pieces, so the good case is too kind.

**For others.** At a fold, connected in the surface map does not mean one sheet. Mostly two neighbours touch there.

<a id="match-sheet-ends-across-a-crack"></a>
### 3.21 Match torn sheet ends across a crack

*2 December 2026 · did not work · counted: first look*

**Question.** Where the sheets end on both sides of a crack, can the ends be paired by how they change along the height?

**What we did.** Beside one crack we tracked the ends of the layers through some hundred cuts and compared their paths on both sides, against the same paths shifted in height.

**Result.** No. The best partners were alike by 0.22 to 0.28, shifted ones by 0.18 to 0.26. That is chance.

**Limits.** One crack. The traces end some voxels before it.

<a id="pair-layers-by-their-rank-across-a-fold"></a>
### 3.22 Pair layers by their rank across a fold

*2 December 2026 · did not work · counted: once*

**Question.** Is the layer that lies third from the crease on one side the third on the other side too?

**What we did.** On a line across the crease we numbered the layers on both sides from the middle outward and paired equal ranks, at the two big folds of inner turns.

**Result.** Rarely: 433 of 1909 pairs were right at one fold (23 %), 194 of 758 at the other (26 %).

**Limits.** The truth is our own careful turn numbering, inner turns only.

**Later.** A later try that lets layers be missing is on the page turn-numbers; it fell short as well.

**For others.** Ranks from the crease are a count, and one missing layer shifts them all.

<a id="scan-pattern-through-a-fold"></a>
### 3.23 Recognise a sheet by its pattern beyond a fold

*2 December 2026 · did not work · counted: once*

**Question.** Does the pattern of the scan along the height of a sheet go on through a fold, so that both arms can be matched?

**What we did.** On a public sheet traced by hand we compared the brightness along the height on both sides of one fold, and as a check at two places of the same arm.

**Result.** No. The likeness through the fold was 0.06 to 0.18; a shift in height gives 0.05 to 0.22. Even 40 voxels along the same arm it is only 0.11 to 0.21.

**Limits.** One fold of one sheet.

**For others.** The pattern is lost within a few dozen voxels along the sheet; folds are longer.

<a id="two-plies-of-one-sheet-in-the-trace"></a>
### 3.24 Spot the two plies of one sheet in a trace

*2 December 2026 · did not work · counted: once*

**Question.** Can the shape of the traced pieces alone show that two of them are plies of one sheet and not two turns?

**What we did.** Two plies should join somewhere, so a small piece that lies partly on a big one and partly beside it counted as its ply. The rule was fixed on seven slabs and run once on four others.

**Result.** No. It merged 2 of 173 pairs that are two turns, where 1 was allowed, and found 3 of 13 split sheets, where 7 were asked.

**Limits.** The truth is our own careful turn numbering, inner turns only. Few split sheets are known.

**For others.** Small loose pieces at a contact lie on both neighbours. Lying on a sheet does not mean belonging to it.

<a id="cheapest-path-round-a-fold"></a>
### 3.25 The cheapest path round a fold

*2 December 2026 · did not work · counted: once*

**Question.** Does the cheapest path through the scan follow a sheet round a fold?

**What we did.** Dark places and steps across the sheet cost extra. From one arm of a public hand-traced sheet the path had to find the other arm.

**Result.** Never, 0 of 28. The path always cut across the fold, even when a step across the sheet cost 100 times as much.

**Limits.** One sheet.

**For others.** A shortcut is always shorter. A path needs to know that it must go round.

<a id="which-crossings-of-a-fold-to-trust"></a>
### 3.26 Which crossings of a fold can be trusted?

*2 December 2026 · not shown · counted: once*

**Question.** Can a rule that needs no truth pick the crossings of one difficult fold that are right?

**What we did.** We had crossings by two tracing tools at one fold. Rules on the radius, the height and the shape of the pieces decided which stretch behind the fold to keep.

**Result.** Not surely enough. The best rule left 10 crossings that could be scored, 9 of them right (90 %), against 55 % without a rule; 95 % was asked. It would not have caught the slip that made us look for one.

**Limits.** The truth is our own careful turn numbering, inner turns only. The scored crossings come from few starts, and the rule was chosen on them.

**For others.** Keep only the first few degrees behind a fold. Most slips come later, where a trace slides out along the crease.

<a id="brightness-pattern-as-a-barcode"></a>
### 3.27 Brightness along the height as a sheet's barcode

*3 December 2026 · did not work · counted: first look*

**Question.** Can the pattern of fibres and cracks along the height show which sheet is which on both sides of a fold?

**What we did.** For sheets of PHerc 0211 with known numbers we took the brightness of the scan along the height in a narrow window before the fold and in one behind it. Then we asked which sheet behind the fold has the most similar pattern. As a control we did the same along one sheet without any fold.

**Result.** For outer sheets the right partner came first in 15 of 83 cases (18 %), where guessing gives about 20-30 %; for inner sheets in 64 of 179 (36 %). The control shows why: 40 voxels further along the same sheet its pattern still wins in 80 to 87 % of cases, 180 voxels further in only 22 to 34 %.

**Limits.** One scroll at one voxel size; whether the papyrus or the placing of the surface blurs the pattern was not told apart.

**For others.** Measure first how far a pattern keeps its likeness on one sheet without a fold; here that was far less than the way round the bend.

<a id="cross-where-the-fold-is-open"></a>
### 3.28 Cross where the fold is open, then follow down

*3 December 2026 · worked in part · counted: once*

**Question.** Can the turn be counted where the fold is open and then be carried to other heights?

**What we did.** In one part of PHerc 0211 single pieces of HerculeX (Adam Betka's public tracer) run right through the fold. We crossed there, followed the far side down slab by slab, and asked that two crossings agree. An answer was accepted only if a count of the turns on both sides of the roll fitted it. Rule and program were fixed first, and a separate checker scored one run.

**Result.** Near the centre all 61 of 61 answers that could be judged were right, but it answered at only 64 of 221 places, and only 1 answer came from the part of the test that no earlier try had touched. Further out it hardly answers at all: 1 of 1437 sheets in one survey and 0 of 110 in another.

**Limits.** It needs a height where one piece runs through the fold, and further out there was none.

**For others.** Ask for two separate crossings: every wrong answer of the earlier versions rested on a single one.

<a id="cross-at-the-rounded-end"></a>
### 3.29 Going round the fold at its most rounded height

*3 December 2026 · did not work · counted: once*

**Question.** Is there a height where the sheets visibly run round the end of the flattened roll?

**What we did.** In one view of PHerc 0211 the end of the roll looked rounded. We looked at every sheet end at the folds on many planes of the public surface map and sorted them into rounded, bent, frayed and cracked. Then we tried to cross at the two best places.

**Result.** Of 9472 sheet ends at one fold only 29 went round in the map and 25 more bent over to the other side. Both trial places gave wrong numbers, and even where two ways of crossing agreed the answer was 1 turn off.

**Limits.** One scroll, one of its two folds in detail.

**For others.** The rounded end that one sees belongs to other sheets than those that arrive at the crack.

<a id="match-piece-ends-across-the-fold"></a>
### 3.30 Matching the ends of pieces across a fold

*2 to 3 December 2026 · did not work · counted: first look*

**Question.** Does the end of a piece on one side of the fold show which piece goes on behind it?

**What we did.** In PHerc 0211 we took pieces of HerculeX (Adam Betka's public tracer) that end at the fold and looked for the piece on the other side whose end lies nearest. We also traced from both sides toward the fold and measured who meets whom.

**Result.** For the outer sheets the right partner was the first choice in 1 of 8 cases and was missing among the candidates in 4 of 8. The true partner had the longest contact with the trace in 0 of 5 cases; each time a wrong neighbour ran along it for longer. Partners of inner sheets end 2-32 voxels apart, those of outer sheets 100-135.

**Limits.** Very few outer cases, one scroll.

**For others.** Many sheets lean on the same crack, so meeting there says nothing about being the same sheet.

<a id="match-the-two-faces-of-a-crack"></a>
### 3.31 Matching the layers on two faces of a crack

*3 December 2026 · did not work · counted: once*

**Question.** Can a crack at the fold be bridged by laying the order of layers on its two faces over each other?

**What we did.** On 120 planes of PHerc 0211 we listed the layers along both faces of the crack at one fold, with their thickness, gap and brightness. Then we looked for the shift at which the two lists fit best. Afterwards we checked with known numbers why it came out as it did.

**Result.** Not one of the 120 planes gave a match that held on the planes beside it. The reason: the true partner lies on the other face at all in only 109 of 679 cases (16 %). And the three features tell true partners from strangers no better than guessing (0.528, guessing gives 0.5).

**Limits.** One crack in one scroll.

**For others.** Check first that both faces of a break carry the same sheets; here one side stops short of it.

<a id="start-again-behind-the-fold"></a>
### 3.32 Starting the trace again behind the fold

*2 to 3 December 2026 · did not work · counted: first look*

**Question.** Can a simple rule say where the same sheet goes on behind the fold?

**What we did.** In PHerc 0211 we stopped a trace where it met the fold and started it again on the other side. The new place came from the crack, from a mirror image or from the end of the sheet's own piece, with several shifts. We also let different heights vote on the landing.

**Result.** No rule found the right sheet: at every shift the landings scattered by 2 sheets to both sides. Of 116 clean landings 22 lay on the right sheet (19 %). Heights that agreed with each other agreed on the same wrong sheet 25 times and on the right one 3 times.

**Limits.** Practice places in one scroll.

**For others.** Agreement between heights proves nothing at a fold, because the same mistake repeats at every height.

<a id="train-a-sheet-tracer-on-fold-ends"></a>
### 3.33 Train the team's sheet tracer on fold ends

*2 to 3 December 2026 · did not work · counted: once*

**Question.** Does the Challenge team's neural sheet tracer learn to go round the fold ends of PHerc 0211?

**What we did.** We trained the tracer further on crossings where we knew the number on both sides, in two rounds. In the second the error was carried back through the whole path, so that the part inside the fold could learn too.

**Result.** No. In the one final test of the first round 16 of 57 starts came out on the right sheet, 10 more had points of another sheet in them, none came out wholly on a wrong one, 30 stopped before the fold and 1 lost its start. On the two easier sides 61 and 71 % of those that could be scored were right; 95 % was asked. A second round, read on practice folds only, went from 7 right to 9; its final test was never made.

**Limits.** All 7 starts on the outer sheets stopped. Practice folds of the inner turns. On the outer sheets almost nothing could be scored, and the best version was chosen on these same folds. Trained on the Mac's graphics chip. Our use may be the reason.

**For others.** If a tracer is taught step by step, it never learns the part of the path where no truth exists.

<a id="traces-slide-along-the-fold"></a>
### 3.34 Where a sheet trace loses its sheet at a fold

*2 to 3 December 2026 · did not work · counted: first look*

**Question.** Does a public sheet tracer get round the folds of a strongly flattened roll?

**What we did.** We ran the sheet tracer of the Challenge team (villa) with its public weights on PHerc 0211. The starts lay on sheets with a known number and the traces ran toward the two folds. Then we looked where each trace left its sheet.

**Result.** No trace from the outer sheets got round the fold. All 8 of 8 stayed on their sheet up to the fold and then slid outward along its crack; 0 of 8 had jumped to a neighbour before. Of 22 inner traces 19 slid along the crack too.

**Limits.** Few starts, one scroll, our own settings: our use may be the reason.

**For others.** At a flattened fold a trace follows the crack, not the sheet, so a stretch that runs straight outward there should be cut off.

<a id="do-pieces-run-round-the-bends"></a>
### 3.35 Do traced pieces run round the bends?

*5 December 2026 · did not work · counted: once*

**Question.** How many pieces of the public tracer run through a bend of a flattened roll?

**What we did.** We looked at all pieces that HerculeX (Adam Betka) had made with our settings in 34 slabs of PHerc 0211 and asked which ones cover a whole bend.

**Result.** Almost none: 0.6 % of the traced points at one bend and 2.2 % at the other lie in such pieces. Only 2 pieces go once round the roll. And in the outermost turns 86 % of the traced surface lies near a bend.

**Limits.** One strongly flattened scroll, one tracer, our settings. The numbers come from our notes of those days.

**For others.** In a flattened roll the outer turns are mostly bend, so a method that leaves the bends out leaves most of them out.

<a id="growers-run-along-the-crease"></a>
### 3.36 Growers run along the crease in the outer turns

*5 December 2026 · did not work · counted: once*

**Question.** Do the outermost points that two tracing tools give lie on sheets of papyrus?

**What we did.** We looked at all 528 readable traces of earlier rounds, made from sure starts with the VC3D grower and a sheet tracer of the Challenge team, and asked where their outer points lie.

**Result.** Mostly not. 99 % of the outer points lie in the bends. Further out 88-94 % of the parts are thin lines that run outward along the crease, across the sheets.

**Limits.** One strongly flattened scroll, with our starts and settings; our use may be the reason.

**For others.** Two tools that both follow a crack agree with each other, and that is no confirmation.

<a id="signs-of-a-touching-place"></a>
### 3.37 Small signs that two sheets touch

*5 December 2026 · did not work · counted: once*

**Question.** Can a place where two sheets touch be recognised inside one slab?

**What we did.** At the places where traced pieces slip we tried three signs: the tracer's own measures, the width of the bright layer in the scan, and the order of the neighbouring pieces.

**Result.** Not well enough. The tracer's measures told such places from others at 0.62-0.77 and the width at 0.49-0.53, where guessing gives one half. The order of the pieces gave an answer at 17 % of the outer places.

**Limits.** Hardly any of these places has a sure number, so we know how weak the signs are, not how often they are right. The files of this test are gone; the numbers come from our notes of those days.

<a id="where-tracers-slip"></a>
### 3.38 Where tracers slip to the next sheet

*5 December 2026 · worked in part · counted: once*

**Question.** How many traced pieces lie on two sheets, and where do they change over?

**What we did.** A piece is caught if it lies on both ends of a step between two layers. We looked at 13,811 pieces, or parts of pieces, of HerculeX (Adam Betka) in five slabs, and at two other tracing tools on the same ground.

**Result.** 26 % were caught. At 94-96 % of 3,410 such places the two sheets touch, and the piece runs smoothly over. In the outer turns all three tools slip: 40-43 %, 28-39 % and 28-43 % of the pieces that could be tested.

**Limits.** Found by a rule of our own, without an answer key. We ran the tools with our own settings. The numbers come from our notes of those days.

**For others.** Where two sheets touch, the tool is shown one layer, so stricter settings do not help.

<a id="net-for-touching-sheets-first-try"></a>
### 3.39 A first net for touching sheets: lessons too easy

*6 December 2026 · not shown · counted: once*

**Question.** Can a net learn which sheet goes on where two sheets touch?

**What we did.** The first net learned from 257 touching places with known numbers, all in the inner turns.

**Result.** Nothing shown. It was right on 60 of 61 cases, and always going straight on is right on 59 of 61. Only 2 hard cases were among them.

**Limits.** Our careful numbering leaves out the places where sheets are fused, so the hard cases are missing from such lessons. The numbers come from our notes of those days.

**For others.** Count the cases where the simple rule fails before you teach a net.

<a id="net-for-touching-sheets"></a>
### 3.40 A net that says which sheet goes on

*6 December 2026 · worked in part · counted: once*

**Question.** Does a net know better than "straight on" which sheet goes on where two touch?

**What we did.** It learned from touching places with known numbers and was asked at places kept back.

**Result.** It was right on 99.66 %, straight on is right on 97.14 %. Of the 76 places where straight on is wrong it got 69.

**Limits.** Inner turns only, and an older version had been asked at the same places before.

Told at length on the page *turn-numbers*.

<a id="fibres-through-a-touching-place"></a>
### 3.41 Do fibres lead through a touching place?

*6 December 2026 · did not work · counted: once*

**Question.** If two sheets touch, do the fibres show which one goes on?

**What we did.** We followed the fibre lines of the Challenge team's public fibre net through 584 touching places with known numbers.

**Result.** Not well enough: 69.3 % of the votes stayed on the right sheet. At 25 places where the tracer had really slipped, the fibres went along with the slip 9 times and against it 4 times.

**Limits.** The net ran once on the Mac's graphics chip, which sometimes spoils answers, and we followed the lines with a simple program of ours and not with the team's own tracer. The files of this test are gone; the numbers come from our notes of those days.

<a id="following-a-sheet-over-the-crease"></a>
### 3.42 Following a sheet over the crease in the scan

*6 December 2026 · did not work · counted: once*

**Question.** Can a program follow a sheet over the crease by the brightness of the scan alone?

**What we did.** At 292 places with known numbers on both sides our program followed the sheet from one side to the other. This was the check before we built a net for folds.

**Result.** No: 34 of 292 were right (11.6 %), and 90 % had been asked for. So the net was not built.

**Limits.** Another program of ours did better but answered at few places; see the page turn-numbers. The numbers come from our notes of those days.

<a id="how-long-do-sheets-touch"></a>
### 3.43 How long do two sheets touch?

*6 December 2026 · worked in part · counted: once*

**Question.** How far up or down the roll must one go until two touching sheets part again?

**What we did.** At the places where traced pieces slip in the outer turns, we followed both sheets up and down the roll.

**Result.** Mostly not far: 59 % part again within 16 voxels and 76 % within 32. 13 % stay together for 64 voxels or more.

**Limits.** Seen through traced pieces of one scroll, not in the scan itself. The files of this test are gone; the numbers come from our notes of those days.

**For others.** Most touching places are small patches, so a way round them exists; that it leads to the right sheet is another question.

<a id="keeping-a-grower-on-its-sheet"></a>
### 3.44 Keeping a grower on its sheet at the bends

*6 December 2026 · worked in part · counted: once*

**Question.** Why does VC3D's grower change sheets, and can it be kept from it?

**What we did.** It hopped mostly at or just after a bend. We gave it a smaller box, stopped it before the bends, and kept only what still passes its own start. The rest of the grower stayed as it is.

**Result.** In one slab 16 of 17 traces then stayed on one sheet, 2 of 17 before. In two others it was 12 of 13 and 7 of 8, none before. In a fourth slab it did not help: 3-4 of 21 at best.

**Limits.** One sheet means here: one piece of another tracer. No turn numbers were used, and the trace is much smaller than before.

**For others.** Stop a grower before the bend; most of what it brings from behind it lies on another sheet.

<a id="sheet-tracer-through-the-crease"></a>
### 3.45 Sending a sheet tracer through the crease

*6 December 2026 · did not work · counted: once*

**Question.** Does a fresh trace through the fold connect the two sides of a sheet?

**What we did.** In two slabs we started 325 traces of a sheet tracer of the Challenge team shortly before the crease and let them run into it.

**Result.** It gave no new connection. Every trace that crossed slid by 230-265 voxels inside the crease, which is many sheets.

**Limits.** Two slabs of one strongly flattened scroll, with our own starts and settings; our use may be the reason.

**For others.** A trace that crosses a fold is no proof that both ends lie on one sheet.

<a id="touch-net-further-out"></a>
### 3.46 The net for touching sheets further out

*6 December 2026 · not shown · counted: once*

**Question.** Can the net be tested in the outer turns, where it is needed?

**What we did.** First we asked it at the few touching places there that have a sure number. Then we looked for a second, separate way to check its answers at the edge of the known ground.

**Result.** Not shown. At 200 places it was right each time, but so is going straight on, and no hard case was among them. For the second test at most 4 places could be checked where 8 were needed.

**Limits.** The hard outer places are the ones without a sure number.

Told at length on the page *turn-numbers*.

<a id="walking-round-a-touching-place"></a>
### 3.47 Walking round a touching place

*6 December 2026 · did not work · counted: once*

**Question.** If two sheets touch, does a way round the touching place show which sheet goes on?

**What we did.** At 257 touching places with known numbers we cut the touching spot out of the traced surface and looked which sheet can still be reached.

**Result.** Not surely enough. In one form 112 of 125 answers were right (90 %), in a second form 90 of 109 (83 %) where a real way round was needed. To teach or to number with it, 99 % would have been needed.

**Limits.** All these places lie in the inner turns, and in the first form more than half of the cases got no answer.

**For others.** The way round often runs into the next touching place.

<a id="why-the-grower-failed-in-one-slab"></a>
### 3.48 Why the grower still failed in one slab

*6 December 2026 · worked in part · counted: once*

**Question.** Why did the mended grower fail in one slab, and does a better start help?

**What we did.** In that slab the starts lay in a band where the surface map shows fused layers. We moved the starts and the box out of the band. The rule was written down before and tried on 24 fresh starts.

**Result.** 17 of 24 traces (71 %) then stayed on one sheet, against 1 of 24 before.

**Limits.** Judged by another tracer's pieces, not by turn numbers. It needs a clean band close by. The files of this test are gone; the numbers come from our notes of those days.

**For others.** Look at the surface map around a start: thick, fused lines there make a bad start.

<a id="growth-creeps-out-along-the-folds"></a>
### 3.49 Turn numbers that grow outward along the folds

*7 December 2026 · did not work · counted: once*

**Question.** What happens when turn numbers grow outward past the known ground?

**What we did.** We let the numbering of PHerc 0211 grow outward along our net's same-sheet links. A guard stopped it because it began to contradict known pieces. We replayed it up to the stop and looked at every new outer piece.

**Result.** All 16 new outer pieces lay within 5 degrees of the tip of a fold. Pieces with 34.81 % of the points had to be taken back, and 7,906 of these 12,167 points were one turn off.

**Limits.** One ring in one part of the scroll. "One turn off" is judged from the order of the sheets, not from an outside key.

**For others.** On a flattened roll the growth leaves through the folds: check it there first.

<a id="split-pieces-that-hold-two-sheets"></a>
### 3.50 Splitting traced pieces that hold two sheets

*9 December 2026 · did not work · counted: once*

**Question.** Can a program split a traced piece that holds two touching sheets and give each part to its sheet?

**What we did.** We made 59 test cases from real pieces on two slabs of PHerc 0211: two sheets merged into one piece, or a piece that jumps from one sheet to the next. The bars were written down before.

**Result.** In all 31 merged cases the program gave no answer. Among the others one case went badly wrong: 441 points were joined to the wrong sheet, a weighted share of 0.0719 where 0.01 was allowed.

**Limits.** The cases were made by program, and most of the merged places were very small.

<a id="cut-off-the-touching-stretch"></a>
### 3.51 Cutting off the stretch where two pieces touch

*10 December 2026 · did not work · counted: once*

**Question.** Where two pieces of our careful numbering with different numbers lie on each other, is the touching stretch the wrong part of one of them?

**What we did.** We cut the touching stretch off 37 such pieces, on paper only, and compared its points with the careful number of the place. The bars were set first.

**Result.** Only 24.5 % of the points cut off were wrong, and 40 % had been asked. Mostly two sheets really touch there and both numbers are right.

**Limits.** The careful numbering covers only a small part of these stretches.

**For others.** Two numbers at one spot can both be right: look for two sheets before you look for an error.

<a id="a-detector-for-touching-sheets"></a>
### 3.52 A detector for touching sheets

*11 December 2026 · test was faulty · counted: once*

**Question.** Can decision trees learn from a sharper scan to tell one thick sheet from two that touch?

**What we did.** They learned from 4,673 places of PHerc 0139 where a sharper scan shows the answer, and every block of the scan was left out once.

**Result.** When it said "two sheets" it was right with a share of 0.796, and it found 0.274 of them; both numbers missed the bar.

**Limits.** On PHerc 0211 it was not tested, because the bar was missed before.

**Later.** On 22 December we found that the peaks it counted are mostly the two halves of one sheet (see: close layers were halves of one sheet).

Told at length on the page *turn-numbers*.

<a id="a-small-model-that-picks-the-next-piece"></a>
### 3.53 A small model that picks the next piece

*11 December 2026 · did not work · counted: once*

**Question.** Does a small model with sixteen hand-made signs pick the continuing piece at a fold better than simple rules do?

**What we did.** Decision trees learned from known folds and from pieces that we had cut on purpose. Every slab was left out once and asked. The truth here is our own careful numbering.

**Result.** On 102 ends it was right in 68.6 % of cases; the nearest piece was right in 57.8 %. That is no better than the best simple rules, so we did not go on to a large net.

**Limits.** No known fold lies in the outer turns, so there were neither lessons nor tests where the problem is largest.

<a id="small-net-for-hidden-turns"></a>
### 3.54 A small net that looks for hidden turns

*11 December 2026 · did not work · counted: once*

**Question.** Can a small net tell from the scan profile between two layers whether one more turn hides there?

**What we did.** It was taught on profiles between layers whose turn difference our careful numbering gives, and was tried once on twelve new heights. The bar was set beforehand.

**Result.** In its surer half it found 0 % of the 417 hidden turns, and 50 % had been asked.

**Limits.** Hidden turns are about four in a hundred gaps and look like ordinary wide gaps in such a profile.

Told at length on the page *turn-numbers*.

<a id="can-lines-of-text-decide-a-fold"></a>
### 3.55 Can lines of text tell which sheet goes on?

*11 December 2026 · did not work · counted: once*

**Question.** Where a sheet is lost at a fold, could the height of the text lines on both sides tell which piece continues it?

**What we did.** On the sheet with the published lines we compared the line heights of near and far spots. Then we asked at how many of 134 fold ends the existing ink maps show a line rhythm at all, more than on the turned back.

**Result.** On that sheet the nearer spot fitted better in 2,327 of 2,329 pairs. But at 0 of the 134 fold ends there was anything to compare, so the way is closed with today's maps and surfaces.

**Limits.** All pairs on that sheet come from one place, and most fold ends lie on no surface with an ink map. The maps are single runs on a Mac's graphics chip.

**For others.** Text can tell sheets apart only where someone has already traced both of them well.

<a id="do-signs-at-a-fold-fail-together"></a>
### 3.56 Do the signs at a fold fail together?

*11 December 2026 · did not work · counted: once*

**Question.** If several signs name the same next piece at a fold, is it then surely the right one?

**What we did.** We compared five signs, end by end, and tried about fifty-seven ways of asking for agreement. The truth here is our own careful numbering.

**Result.** If one sign from the scan or the surface map was wrong, the next one was wrong too in 0.79-0.85 of the cases. Agreement picked only the easy ends, where the nearest piece is right anyway.

**Limits.** Practice places only. Our net for touching layers seemed to fail on its own, but it had been given the right piece among its choices.

**For others.** Signs read at the same spot are one witness, not several.

Told at length on the page *turn-numbers*.

<a id="follow-the-sheet-round-the-bend"></a>
### 3.57 Following the sheet round the bend in the scan

*11 December 2026 · did not work · counted: once*

**Question.** Where a traced piece ends at a fold, can a program follow the sheet round the bend in the scan itself?

**What we did.** Two programs, one that seeks the cheapest path and one that steps along the ridge, ran in several neighbouring cuts and voted. They were tuned and asked on ends in the practice slabs. The truth here is our own careful numbering.

**Result.** The best was right 23 / 26 times, but gave a checkable answer at only 14.9 % of the ends; 95 % right had been asked.

**Limits.** Where the surface map stops before the bend, the scan shows a weak ridge at most.

Told at length on the page *turn-numbers*.

<a id="fibre-angle-between-the-faces-of-a-gap"></a>
### 3.58 Is a gap inside a sheet or between two?

*11 December 2026 · did not work · counted: first look*

**Question.** Do the fibres on the two faces of a gap tell whether it runs inside one split sheet or between two sheets?

**What we did.** We measured the fibre direction on both faces of 216 gaps inside split sheets and 900 gaps between sheets, as our careful numbering has them. In a split sheet the two layers of fibres should cross.

**Result.** They did not differ: telling the two kinds apart worked at 0.43 to 0.49, where one half is guessing.

**Limits.** At this scan size the grain is faint. The kinds of gap come from our numbering, which can be wrong just where a sheet is split.

<a id="round-the-roll-and-back-to-the-start"></a>
### 3.59 Once round the roll as a check on two folds

*11 December 2026 · stopped · counted: first look*

**Question.** If we follow a sheet through both folds and round to its starting angle, does it arrive exactly one layer further out?

**What we did.** We counted how often both folds on the way are places where our net can choose between two pieces.

**Result.** There were only 4 such rounds. To show 99 % one needs at least 299 of them, so we did not build the check.

**Limits.** Counted on half of the slabs.

<a id="one-sheet-split-in-two-or-two-sheets"></a>
### 3.60 One sheet split in two, or two sheets?

*11 December 2026 · did not work · counted: once*

**Question.** Can the same small net at least tell a single sheet that shows as two lines from two real sheets?

**What we did.** We used the net that had failed on hidden turns only for this easier question, and asked how much a count along rays would gain if such double lines were merged. The truth here is our own careful numbering.

**Result.** When it said "one sheet", it was right in 98.3 % of cases. But 98 % of the lines it wanted to merge were already counted as one by our best counter, so nothing was gained.

**Limits.** The threshold was chosen after a first look at the same net.

**For others.** Before you build a mender, check that its fault is one your program still makes.

<a id="pair-the-layers-at-a-fold-by-order"></a>
### 3.61 Pairing the layers at a fold by their order

*11 December 2026 · did not work · counted: once*

**Question.** If the layers on both sides of a fold are lined up in order, do the same turns stand opposite each other?

**What we did.** We paired them from the inside outward, once only where both sides have about the same number of layers, and once with gaps allowed and pieces that cross the fold as fixed points. The truth here is our own careful numbering.

**Result.** Plain order was right for 13.6 % of the pairs, with gaps 18.2 %; 90 % had been asked.

**Limits.** Practice places in the inner turns.

Told at length on the page *turn-numbers*.

<a id="rules-for-the-next-piece-at-a-fold"></a>
### 3.62 Rules that pick the next piece at a fold

*11 December 2026 · did not work · counted: once*

**Question.** If a piece ends at a fold, can a simple rule pick the piece that continues the same sheet?

**What we did.** We tried six rules on ends whose continuation our careful numbering knows: joining what the tracer had cut because of a flipped normal, the nearest piece, a piece at the kink, a gapless path in the surface map.

**Result.** The best rule, the gapless path, was right 37 / 54 times, and 99 % had been asked.

**Limits.** Practice places only, all in the inner turns.

Told at length on the page *turn-numbers*.

<a id="same-sheet-net-at-single-ends"></a>
### 3.63 The net "same sheet or not?" at single ends

*11 December 2026 · did not work · counted: twice*

**Question.** Does our net for touching layers also pick the right continuation where a piece ends at a fold?

**What we did.** The net was used as it was, without new lessons, once on ends in slabs that had not served for this question before. The bar was set first. The truth here is our own careful numbering.

**Result.** It was right 64 / 80 times (80.0 %), too few for the certainty we had asked for. The nearest piece was right in 62.5 %.

**Limits.** It can only choose where two pieces are traced; many ends have no traced continuation nearby.

Told at length on the page *turn-numbers*.

<a id="the-automatic-grower-of-vc3d-at-folds"></a>
### 3.64 VC3D's automatic grower at the folds

*11 December 2026 · did not work · counted: first look*

**Question.** Does the automatic grower of VC3D, the Challenge team's tool, cross a fold where our tracing stops?

**What we did.** We started it at 17 ends of pieces, with two settings of our own, and looked which piece the new sheet touches behind the end. The truth here is our own careful numbering.

**Result.** At the 9 ends with no traced continuation nearby it was never right and landed on a wrong turn at five or six: it runs straight on.

**Limits.** Very few ends, and settings of ours; another use of the tool may do better.

Told at length on the page *turn-numbers*.

<a id="what-is-missing-beside-a-fold"></a>
### 3.65 What is missing in the tracing beside a fold?

*11 December 2026 · did not work · counted: once*

**Question.** The two sides of a fold rarely have the same number of traced layers; what is missing, and can it be filled in from the surface map?

**What we did.** We held the traced layers on both sides against the lines of the surface map and followed each line over the whole width of the zone. Then we added every line that had no trace and counted again. The truth here is our own careful numbering.

**Result.** About half of the lines (48.9 %) had one traced layer, 15.8 % had two or more, and only some 7.5 % were real sheets without a trace. Adding them closed 30 of the 1,491 gaps between known turns: the missing turns can't be seen as separate lines in the map.

**Limits.** Our first two ways of counting were wrong and fell only because we also counted between layers where nothing can be missing.

**For others.** Count your fault also where it can't occur; that exposed two of our measures.

<a id="where-the-folds-cannot-be-crossed"></a>
### 3.66 Where the folds cannot be crossed

*11 December 2026 · worked in part · counted: once*

**Question.** At how many places of the two folds of the flattened roll does our tracing run through, and could a neighbouring slab help where it does not?

**What we did.** We cut both folds into cells by slab and radius and measured how much of the traced area at the fold belongs to pieces that run through it.

**Result.** In 239 of 497 cells (48 %) hardly anything runs through. Only in 3.4 % of these does the next slab have a clean crossing, so the bad places run as columns along the scroll.

**Limits.** In the upper middle of the scroll the centre line is not sure, so the angles there are not reliable.

**For others.** A fold that cannot be crossed at one height can hardly ever be crossed next door.

<a id="block-the-neighbours-and-follow-the-bend"></a>
### 3.67 Block the neighbouring sheets, then follow the bend

*12 December 2026 · worked in part · counted: once*

**Question.** Does a program find its way round a fold better if the sheets that run beside it are closed off as walls?

**What we did.** It follows the ridge in the scan with a memory of its direction, may not enter a parallel neighbour, and must find the way back from the other side as well. We tried it on traced pieces that run through a fold and that we had cut there, and on real ends, where our careful numbering knows the answer.

**Result.** On the pieces that we had cut it was right 160 / 160 times and answered 67.5 %. On real ends it was right 33/35 times, but gave a checkable answer at only 18.9 %.

**Limits.** We had asked for checkable answers at three ends in ten; many real ends have no traced continuation nearby. A second program, written anew from the description, got like results with this part.

**For others.** Closing off the wrong neighbours helps more than a better trail.

<a id="how-many-sheets-does-a-gap-hide"></a>
### 3.68 How many sheets does a wide gap hide?

*12 December 2026 · test was faulty · counted: once*

**Question.** If the width of a gap is divided by the usual distance of the layers, does that give the number of hidden sheets?

**What we did.** We counted this way in thousands of filled gaps in coarse scans of PHerc 0814 and 0139. A sharper scan of the same spots was the judge.

**Result.** When the rule said one hidden sheet it was right in 0.799 of the gaps. When it said two it was right in only 0.248, mostly because there was only one.

**Limits.** In most gaps the sheets touch even in the sharper scan, and those could not be scored.

**Later.** On 22 December we found that the peaks it counted are mostly the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** Do not turn the width of a gap into a number of sheets: beyond one it is mostly wrong.

<a id="more-ways-round-the-fold"></a>
### 3.69 More ways round the fold that failed

*12 December 2026 · did not work · counted: first look*

**Question.** Can the continuation at a fold be found by a detour: over the next slab, round the other fold, or by matching all ends at once?

**What we did.** Each idea was tried on the same 134 ends in the practice slabs, where our careful numbering knows the answer.

**Result.** The detour over the next slabs was right in 41.9 % of its answers. Chains of layers could help at 0/134 ends and matching the ends with one another at 1/134; the way round the other fold fell short too.

**Limits.** One look each, on ends that had been used many times before.

**For others.** Count first at how many ends a detour can be used at all.

<a id="layer-spacing-as-a-barcode"></a>
### 3.70 The layer spacing as a barcode

*12 December 2026 · did not work · counted: first look*

**Question.** Does the pattern of layer distances along the height go on round the bend, so that it names the sheet?

**What we did.** We compared the pattern of the same sheet at growing distances along the sheet, and with that of the neighbouring sheet. The truth here is our own careful numbering.

**Result.** The likeness fell from 0.41 nearby to 0.03 farther on, as low as between neighbours. Over the length of a bend it is already too weak.

**Limits.** Flat stretches only.

Told at length on the page *turn-numbers*.

<a id="the-solver-at-single-ends"></a>
### 3.71 The solver asked at single ends

*12 December 2026 · did not work · counted: once*

**Question.** Can the solver name the piece that goes on at a single end, and does it know when it is sure?

**What we did.** We measured how sure it is by the share of its evidence that agrees, and tried five other measures: repeats with part of the evidence left out, separate paths, the lead over the next number, the amount of evidence, and mixtures of solvers. The truth here is our own careful numbering.

**Result.** At its surer ends it was right 50/52 times but answered only 28.4 % of the ends, where 30 % had been asked. The five other measures were no better.

**Limits.** Practice ends only.

Told at length on the page *turn-numbers*.

<a id="vote-through-pieces-that-cross-the-fold"></a>
### 3.72 Voting through pieces that cross the fold

*12 December 2026 · did not work · counted: first look*

**Question.** Can the few pieces that run through a fold somewhere else tell which layers belong together here?

**What we did.** Their word was carried along the scroll from slab to slab and counted as votes at each end. The truth here is our own careful numbering.

**Result.** At best 72 % of the answers were right, at 10-15 % of the ends.

**Limits.** Practice places only. Some of the crossing pieces change sheet in the bend.

Told at length on the page *turn-numbers*.

<a id="what-lies-in-the-gaps-between-traced-layers"></a>
### 3.73 What lies in the wide gaps between traced layers?

*12 December 2026 · worked in part · counted: once*

**Question.** Where two traced layers lie too far apart, is there air between them or papyrus that nobody traced?

**What we did.** On our rays we looked at the scan and at the surface map inside every such gap, and inside normal gaps for comparison.

**Result.** They are full of material: only 0.3-0.7 % of the wide gaps hold no bright line at all, against 40 % of the normal ones. But the number of bright lines does not count sheets, for it finds 0.79 of them even between two sheets that lie next to each other.

**Limits.** How many sheets lie in a gap was only reckoned from its width.

**For others.** Before you count peaks between sheets, count them where you know there is no sheet.

<a id="flood-filling-net-for-one-sheet"></a>
### 3.74 A net that grows one sheet from a seed

*13 to 14 December 2026 · did not work · counted: once*

**Question.** Can a small flood-filling net grow one sheet of PHerc 0211 without hopping to its neighbour?

**What we did.** The net sees the scan, the public surface map and what it has grown so far, and it learned from our own traced pieces. We asked it on blocks that were left out of its lessons. Three rounds of lessons were tried, the last with half of the lessons at places where sheets touch.

**Result.** It follows a sheet well, about 70 % of it, but 10 to 15 % of what it grows lies on the neighbouring sheet. We had allowed 5 %, and no round got there.

**Limits.** The last check, on hand-made sheets, was never made, because no round reached the bar.

**For others.** Don't expect a net that grows one sheet to part touching sheets by itself.

Told at length on the page *turn-numbers*.

<a id="telling-the-net-where-its-sheet-runs"></a>
### 3.75 Does a rough guide stop the net from hopping?

*14 December 2026 · worked in part · counted: first look*

**Question.** Does the flood-filling net hop less if it is told roughly where its own sheet runs?

**What we did.** On practice blocks we gave the net a spoilt copy of the right sheet as a guide: smoothed, shifted by up to 3 voxels and tilted by up to 4 degrees.

**Result.** With the guide .045 of what it grew lay on the neighbour, without it .147. It also found more of the sheet, .776 against .660.

**Limits.** The guide was made from the right answer, so this shows what a good guide could do, not that we have one.

**For others.** Where the scan can't part two touching sheets, a rough order of the whole roll may help more than further lessons.

<a id="splitting-sheets-by-their-directions"></a>
### 3.76 Splitting touching sheets by the map's own directions

*15 December 2026 · did not work · counted: once*

**Question.** Can touching sheets be parted by the strength and the direction that a public surface model gives for every voxel?

**What we did.** We took stored answers of the public model atlas-mini-h for blocks of PHerc 0211 and cut each thick band to its ridge. Two points were joined only if their directions agree. On drawn sheets this worked: the merge rate went from .218 to 0.

**Result.** On the scroll it changed nothing that can be told from chance. It covered .147 of the gaps (.131 before our step, .25 asked), and the merge rate was .687 (.709 before, .15 asked).

**Limits.** One try on blocks of one scroll. It says that our step found no sign of the gap in these stored answers, not what another model or a finer scan would show.

**For others.** A step that works on drawn sheets can only cut where the scan leaves a sign.

<a id="scrollfiesta-where-sheets-touch"></a>
### 3.77 ScrollFiesta where sheets touch, in our hands

*16 December 2026 · not shown · counted: once*

**Question.** Do the meshes of ScrollFiesta keep touching sheets of PHerc 0211 apart better than a simple follower on the same map?

**What we did.** We tried ScrollFiesta (Hob3rMallow) on small blocks where sheets touch, with the public surface map as input and one fixed spacing of 16.5 voxels. A first round hinted that its single mesh pieces do well, so we asked again on 30 other blocks. Beside it stood a simple follower that takes one layer of the map for each column.

**Result.** Not shown, the way we used it. We gave it single blocks without the step that joins them, so this says nothing about the tool.

**Limits.** One fixed spacing and a map that only says yes or no.

**For others.** Put a very simple method beside every tool before you judge it.

<a id="the-same-gap-on-pherc-0211"></a>
### 3.78 The same gap on PHerc 0211: not seen

*22 December 2026 · did not work · counted: once*

**Question.** Does the dark dip between touching sheets also give away sheets we have missed on PHerc 0211?

**What we did.** We averaged the dip over 11,847 small patches between two traced sheets. Some had a practice sheet in the middle, in the others none was traced. Only patches of equal width were compared.

**Result.** No. The dip told the two kinds apart in .59 of the pairs [.55, .63]; we had asked for .75, and guessing gives half.

**Limits.** The known answers are weak there: some of the sheets in the middle may be the second layer of the same sheet.

**For others.** A sign that works on one scroll must be tested again on the next.

<a id="is-the-second-sheet-in-the-scan"></a>
### 3.79 Where two sheets touch, is the second one visible?

*22 December 2026 · worked in part · counted: once*

**Question.** Where two sheets touch, does the usual scan still show a gap between them?

**What we did.** On PHerc 0139 and 0814 a sharper scan shows where two sheets come together and part again. At 67 such short contacts we looked for a dark dip in the usual scan and compared them with papyrus that stays single.

**Result.** Near the place where the sheets part, yes: the dip tells contact from single sheet in .93 of the pairs [.88, .96], at equal thickness in .84; guessing gives half. Deeper inside a contact the gap is left in only .35 to .46 of the columns, even in the sharper scan.

**Limits.** The dip finds no more contacts than the public surface map does. A first page of the same day claimed more and was withdrawn. Whether both parts are whole sheets each time is open; flakes and split sheets are not ruled out.

**For others.** Look for the second sheet from the place where the two part, not from the middle of the contact.
