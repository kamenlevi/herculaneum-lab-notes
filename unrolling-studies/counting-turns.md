# 2. Counting turns

186 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 2.1 | [Are numbering faults single broken points?](#are-the-faults-single-points) | No. The faults are spread out: a median of 0.8 turns per disc of 0.22 mm and 3.6 per disc of 0.75 mm. | did not work | once |
| 2.2 | [Counting turns by weighing the papyrus](#counting-turns-by-mass) | No. The count drifted by 1.2 to 1.6 turns in the median and 2.2 to 3.9 in the worst tenth. The mass between a sheet and the next varied by 0.315 from place to place; 0.15 was the limit. | did not work | once |
| 2.3 | [Does a wide gap in the map hide a sheet?](#does-a-wide-gap-hide-a-sheet) | Mostly not: a sheet showed in only 22, 13 and 16 % of them in the three thirds. The rest is air. | did not work | once |
| 2.4 | [One number for each turn, slice by slice](#one-number-per-turn-by-a-tracer) | Partly. In every slice at least 90.7 % of the sheet's points got one and the same number, but only 26 of 66 slices passed all rules. | worked in part | once |
| 2.5 | [Solvers that vote on turn numbers](#solvers-that-vote-on-turn-numbers) | None was good enough. The best got 0.849, 0.802 and 0.821 of the steps right in the inner, middle and outer third. | did not work | once |
| 2.6 | [Turn numbers from a spiral fit](#numbers-from-a-spiral-fit) | No. In no part did more than 0.78 of the steps fit; 0.90 was needed. | did not work | once |
| 2.7 | [Counting layers along a ray](#counting-layers-in-the-outer-third) | No: it agreed at 33.8 and 25.4 %, the plain guess at 39.2 %. | did not work | once |
| 2.8 | [Small gains in the vote solver](#small-gains-in-the-vote-solver) | A little: the share by area rose from 0.622 to 0.720. Other changes were noise. | worked in part | once |
| 2.9 | [Splitting pieces to number more](#splitting-pieces-to-number-more) | More surface got a number, +36.2 % in one slab, but 3 of 48 tiles crossed to another sheet; 5 % was the limit. | did not work | once |
| 2.10 | [Two numberings that can't be joined](#two-numberings-that-cant-be-joined) | No: 6.5 % were equal, 45 % lay one turn apart and 38 % two. | did not work | once |
| 2.11 | [Copying numbers along rays](#copying-numbers-along-rays) | It looked perfect in the first test, 0.9935 and 0.9915 right in two slabs, because a neighbour on the same sheet still had the answer. With the whole turn gone it was 0.8594 and 0.8978. | did not work | once |
| 2.12 | [Numbers passed between touching pieces](#numbers-passed-between-touching-pieces) | In the middle third the mend raised the share of right numbers from 0.872 to 0.963. In the outer third, tried later, it stayed below the 0.98 we had set. | worked in part | once |
| 2.13 | [Does the centre line cause wrong numbers?](#does-the-centre-line-cause-faults) | Not shown: they were only a little worse (+0.056), and that comes by chance with p 0.195. | not shown | once |
| 2.14 | [Neighbours that were two numbers apart](#neighbours-two-numbers-apart) | The fit had squeezed in turns that do not exist: near the centre they lay 7.9 to 16.0 voxels apart, the sheets 19 to 21. A repair cut the faulty steps from 27.6 to 3.11 %, but the two ways did not give the same numbers. | worked in part | once |
| 2.15 | [Repair a badly numbered slab with the tracer's steps](#relabel-one-bad-slab) | Not enough. The errors fell from 31.0 to 19.2 %, that is 0.62 of what they were; half was asked. Votes from shuffled numbers gave 42.1 %. | did not work | once |
| 2.16 | [A program that only writes down proven numbers](#numbers-only-where-proven) | It proved nothing: of 390.2 cm² of traced pieces 0 got a certified number. 37,359 of 55,058 relations contradicted stronger ones. A first count of 43.0 cm² was taken back the same day. | did not work | once |
| 2.17 | [Are sheets with neighbouring turn numbers really neighbours?](#next-turn-lies-one-sheet-away) | Both places passed: 18.5 voxels inside and 18.6 outside at the first, 14.2 and 17.3 at the second. | worked in part | first look |
| 2.18 | [Count all layers along long rays](#layers-along-long-rays) | Neither is steady. On 48 to 63 % of the rays the count changed by more than one from cut to cut, with both maps. atlas-mini-h shows 17 to 28 % more layers. | not shown | once |
| 2.19 | [Do labels hold from one cut to the next?](#labels-from-cut-to-cut) | The most common label held, but 4 to 48 % of the places differed by one from cut to cut. | did not work | first look |
| 2.20 | [Does a smooth spiral follow single sheets?](#does-a-smooth-spiral-follow-single-sheets) | Not closely enough. It stayed right on 0.883 of the edges; 0.95 was the lower of two bars. It slipped inward as often as outward. | did not work | once |
| 2.21 | [Does one slab show more layers than the next?](#does-one-slab-show-extra-layers) | No. On both sides of the border the counts are the same, for example 12.16 against 12.13 and 10.60 against 10.55 per degree. | not shown | first look |
| 2.22 | [Does the count close after one lap?](#does-the-count-close-after-one-lap) | Hardly ever. The share of right steps in the five slabs was 0.00, 0.01, 0.68, 0.28 and 0.06. | did not work | first look |
| 2.23 | [Give each piece the spiral's most common number](#spiral-number-for-whole-pieces) | No. On the pieces from atlas-mini-h they did in 0.614 of the pairs, with the tracer's own numbers in 0.778. On surface-m7 it was no better. | did not work | once |
| 2.24 | [Is one bright layer one turn?](#is-one-bright-layer-one-turn) | Open. None of the three signs showed plies: the crossed fibres appeared in 1 of 20 pairs. But inside the closed laps we counted 1.81 layers a turn. | not shown | once |
| 2.25 | [Label layers only where the stack is clear](#count-layers-only-where-clear) | 0.689 of the columns were clear and 0.125 held touching sheets. A version that certified 20.2 % of the points failed on the made-up stacks and was withdrawn. The one that made no mistake there certified 0.59 %. | did not work | once |
| 2.26 | [Let several traces vote on each step](#vote-over-several-traces) | Hardly: 0.898 right against 0.886 for one run. A vote that knew only the average and nothing about the place got 0.972. | did not work | once |
| 2.27 | [Number a slab from links alone](#number-a-slab-from-links-alone) | All three drifted or merged turns. With links alone the order outward held in 0.6 % of the places, with the tracer's own numbers in 99.8 %. With the cut pieces 23 and 33 % of the steps over a full spacing counted as no step; with the tracer's own numbers, slightly corrected, 3.7 and 7.6 %. | did not work | once |
| 2.28 | [Number a slab from order and height alone](#count-from-order-and-height) | No. The first made two slabs agree on 0.70 of the crossings (0.80 asked) and got 0.84 and 0.81 of the links it had not seen right (0.95 asked). With links along the layer it got worse. | did not work | once |
| 2.29 | [One run of the tracer across a slab border](#one-run-across-the-border) | Neither held. The numbers agreed on 0.324 of the matched places with the first map and on 0.487 with the second; 0.80 was asked. | did not work | once |
| 2.30 | [Pieces that go round once and prove the count](#closed-laps-as-a-truth) | A few. Of the first 22 only one was clean, and another lap we had trusted turned out to be a bridge across the start ray. After the cutting 23 passed the first check and 11 the strict one. | worked in part | once |
| 2.31 | [Repair strip numbers by counting between strips](#repair-steps-by-counting-between-strips) | No. The agreement at the border went from 0.399 to 0.351, with 0.80 asked. A wrong number planted on purpose was found and undone in both slabs. | did not work | once |
| 2.32 | [Rescale the tracer's count by closed laps](#rescale-the-count-by-closed-laps) | It traded one fault for another. On one map the steps that came too early fell from 40 % to 27-29 %, but the steps that were swallowed rose from 2.1-2.7 % to 4.4-5.2 %. | not shown | first look |
| 2.33 | [Tie two numbered slabs with one whole number](#one-offset-between-slabs) | No, at none of the four. The best single difference explained 0.29 to 0.40 of the matched places; 0.80 was asked. Across a border 59 to 72 % of the neighbouring pairs contradicted each other, inside a slab 22 to 39 %. | did not work | once |
| 2.34 | [Tiny patches instead of long traced pieces](#tiny-patches-instead-of-long-pieces) | No. Tiny patches rarely slide (5.9 %), but joining them merged the turns: the step outward was right in 19.5 % of the places left out. With the look at the scan it was 64.7 %, still below the tracer's own numbers with 85.5 %. | did not work | once |
| 2.35 | [Where along a ray does the numbering slip?](#where-the-numbers-slip) | It changed at 25 to 48 % of the steps, mostly by one, and drifted with the distance from the centre. In 66 to 74 % of these places both slabs saw the same layers and only the label was wrong. In 26 to 34 % one of them had missed or added a layer. | worked in part | first look |
| 2.36 | [Do layers come in pairs further out?](#do-layers-come-in-pairs-further-out) | Not shown. Gaps don't alternate: neighbours are slightly alike, +0.081 outside and +0.079 inside. But they don't alternate inside known closed laps either, where one turn holds 1.81 to 2.20 fine layers. | not shown | once |
| 2.37 | [Do two surface maps give the same numbers?](#do-two-maps-give-the-same-numbers) | Not shown. With the first table the two agreed on 0.385 of the places, no better than the tracer's own numbers (0.397). A wider spacing gave 0.557, but most of that seems to come from counting coarser: the tracer's numbers taken in twos or threes give 0.531 and 0.606. | not shown | once |
| 2.38 | [Is every bright layer a turn of its own?](#same-marks-on-neighbouring-layers) | The next layer is marked in 19 of 292 cases, the one after it in 15 of 202. The ratio, 0.88, passes the rule (0.7) and speaks for a turn in every layer, but its range runs from 0.41 to 1.97. Where two traced sheets lay only 7 to 11 voxels apart, 7 of 10 pairs had the same marks: one sheet traced twice. | worked in part | once |
| 2.39 | [One solver that may leave parts unnumbered](#one-program-that-may-leave-parts-open) | On the simplest simulated roll 1.00 of the area it answered was right. On the real slab the solver ran out of time, 26, 3 and 15 % of the steps ran backwards, and almost nothing was resolved. | did not work | once |
| 2.40 | [Turn numbers from the grid of a public mesh](#turn-numbers-from-a-packed-mesh) | Our count was wrong and was taken back within minutes: rows came out 102 to 106 turns wide, while the mesh's own file says 81.4. Its columns are places where patches were packed, not places along the papyrus. | did not work | withdrawn |
| 2.41 | [Count dark gaps on the flat sides](#count-dark-gaps-on-the-flat-sides) | No. The count was right for 0.378 of 11,121 pairs; 0.95 was asked. On practice ground it had looked like 0.99, but that was an error in our own scoring. | did not work | once |
| 2.42 | [Count sheets by their two plies along a line](#count-sheets-by-their-two-plies) | No. On pairs one turn apart on a public hand-traced sheet it was right in 0.16 of 119 cases (0.90 asked), on pairs of our own steps in 0.05 of 1,417 (0.85 asked). Mostly it read nothing. | did not work | once |
| 2.43 | [Do two surface maps lead to the same turn?](#two-traces-same-turn-number) | The numbers agree for 90.5 %, 84.0 % and 88.1 % of the pairs. The two chains of slabs had their zeros about 36 turns apart, so numbers can be compared inside one chain only. | worked in part | once |
| 2.44 | [Marks through the depth: every layer or every second?](#marks-through-the-depth) | 12 spots could answer: in 8 the marked layers follow each other (0.67 [0.39, 0.86]), in 2 a silent layer lies between. Marked layers lie 14.3 voxels apart and bright layers 14.4, which speaks for a turn in every bright layer. | worked in part | once |
| 2.45 | [One turn or two in a gap, by a net](#read-a-gap-with-a-small-net) ◊ | Better than the width of the gap. Where the width can't decide, it ranked two turns above one with 0.90 (width alone 0.67) and was right in 0.85 of the gaps (always one turn: 0.76). Of the gaps it called surely one turn, 7 % held two. | worked in part | once |
| 2.46 | [A net on the gap between two layers](#a-net-on-the-gap-between-two-layers) ◊ | In part. With 0.02 false alarms it found 0.814, 0.749 and 0.892 of the missed turns in three slabs, but only 0.24 in two others together. | worked in part | once |
| 2.47 | [Closed laps in the lower and upper parts](#closed-laps-in-the-lower-and-upper-parts) | No. The upper part had 7 in 6 slabs, at most 2 in one, the lower part 6 in 6, at most 1. So no count was begun there. | did not work | once |
| 2.48 | [Copy a sheet onto the next with the team's model](#the-teams-copy-model) ◊ | Not in our hands. After one step 0.654 of the points were right, no more than with a plain straight step. After three steps 0.207. | did not work | once |
| 2.49 | [Count the surface map between two known sheets](#count-the-map-on-short-rays) ◊ | In 0.828 of the answers; 0.90 was asked. 18 of 21 errors were one too few: the map does not show a sheet there on any ray of the bundle. | did not work | once |
| 2.50 | [Do miscounts average out along the height?](#do-miscounts-average-out-along-the-height) | No. The most common count appeared in only 0.19 to 0.23 of the cuts, and the counts ran from 10 to 31. | did not work | first look |
| 2.51 | [Does a second tool close a hand-traced lap?](#a-second-tool-on-a-hand-traced-sheet) | Yes in 52 of 68 cuts, both ways, over 177 to 195 degrees, with at least 0.9 of the points within 4 voxels. At the thin ends of the sheet it failed. | worked in part | once |
| 2.52 | [Follow the sheet only, never count outward](#follow-the-sheet-and-never-count) ◊ | No. All layers fell onto one turn, 0.07 right, and not one link was violated. Neighbouring sheets are joined by 8 to 25 small steps through places where they touch. | did not work | once |
| 2.53 | [Look for a layer that appears and ends](#a-layer-that-appears-and-ends) ◊ | Too often it is something else. With 0.02 false alarms it found 0.06 of the places (0.70 asked). On practice ground 0.934 of its false alarms were one sheet split in two, which looks the same. | did not work | once |
| 2.54 | [One plain step to the next sheet](#one-plain-step-to-the-next-sheet) ◊ | In 0.65 of the cases, in both slabs tried. 99 % of the errors skip a sheet, because the trace of the next one has a hole there. | did not work | once |
| 2.55 | [Order the sheets of a flat stack in space](#order-the-sheets-of-a-flat-stack-in-space) | No. Further out the two blocks agreed on 0.169 of the points, with 0.9 asked. The same cut even got other numbers when the solver saw a taller block (0.39 the same). | did not work | once |
| 2.56 | [Peel one sheet after another](#peel-one-sheet-after-another) ◊ | Hardly one step. Over 32 cuts 0.83 of the points were right after one step, 0.65 after two and 0.50 after three. The first cut we had tried still had 0.96 after four steps, but it was a clean one. | did not work | once |
| 2.57 | [Predict where the next turn lies from the spacing](#predict-the-next-turn-from-the-spacing) ◊ | For one turn mostly, then no longer: within half a turn in 82 % of the cases one turn out, in 56 % two out, in 25 % five out. | did not work | once |
| 2.58 | [The glued seams of the roll as a barcode](#glued-seams-as-a-barcode) ◊ | None did: 0 seams in 66 cm of sheet. The search itself works; it finds 80 to 95 % of the double layers we planted. | did not work | once |
| 2.59 | [The inner end of the roll as the zero](#inner-end-of-the-roll-as-zero) ◊ | Only roughly. In 12 % of the best numbered cuts it ends a whole turn deeper, and over all numbered cuts the end wanders over 3.5 turns. Loose torn pieces lie in the hollow core. | did not work | once |
| 2.60 | [The length of a turn as a ruler](#length-of-a-turn-as-a-ruler) ◊ | Not yet. The growth scatters by 0.40 with the better way of measuring and 0.80 with the coarse one; 0.2 was needed. Without known numbers no closed lap could be measured at all. | not shown | first look |
| 2.61 | [The same net where a layer was never traced](#the-same-net-where-a-layer-was-never-traced) ◊ | Narrowly not: 0.666 and 0.766 of the missed turns in two slabs, with 0.70 asked in both. | did not work | once |
| 2.62 | [The team's phase field as a sign of missed turns](#the-teams-phase-field-as-witness) ◊ | Too rarely. No slab of 5 reached the 0.70 asked with 0.02 false alarms; the worst had 0.077. | did not work | once |
| 2.63 | [The team's spiral fitter with our numbers](#the-teams-spiral-fitter-with-our-numbers) ◊ | No. At best 0.81 and 0.78 of the points in two left-out slabs were right. Within 6 voxels of a numbered patch 0.94 to 0.97 were right, beyond 50 voxels 0.05 to 0.07. | did not work | once |
| 2.64 | [The team's winding model as a sign of missed turns](#the-teams-winding-model) ◊ | Only on inner turns. Further out it broke down: 20 to 23 % and then 33 to 34 % of single steps raised an alarm. As it is it found 0.12 of the missed turns with 0.02 false alarms. After the training it found 0.965, 0.702 and 0.951 in three inner parts (0.70 asked). | worked in part | once |
| 2.65 | [Two small nets for turns the map misses](#two-nets-for-a-turn-the-map-misses) ◊ | Not well enough. With 0.02 false alarms they found 0.17 and 0.229 of the missed turns; 0.90 was asked. | did not work | once |
| 2.66 | [Which gap between two known sheets hides a turn?](#which-gap-between-two-known-sheets-hides-a-turn) ◊ | Not surely enough: 92.19 and 96.15 % right in two of four slabs, with 99.5 % asked. Where nothing was missing all 575 steps were right; every error came from placing a missing turn. | did not work | once |
| 2.67 | [A dark valley in the scan means the next turn](#a-dark-valley-means-the-next-turn) ◊ | Next turn held: 1 wrong answer in 5,305 (99.98 %). Same sheet did not: 97.95 % of 1,509, and 28 of the 31 mistakes were really the next turn, so the test as a whole was missed. On practice places, where the distance was right but no valley could be seen, next turn was right in only 61.2 %. | worked in part | once |
| 2.68 | [Counting inward from the outside of the roll](#count-in-from-the-outside) ◊ | The total is not one number: along the height it spreads over 7-11 turns. Neighbouring rays that end on the same outer piece give different totals in about 80 % of cases. With the best total 290 of 3021 checked sheets got a wrong number (9.6 %), where none was allowed. | did not work | first look |
| 2.69 | [Counting the turns between two sheets along many rays](#count-turns-along-many-rays) ◊ | It answered 81 of 92 questions (88.0 %). Of these 73 were exact (90.1 %, where 90 % was asked), and all 81 were at most 1 off. Where a loose extra layer lay between the sheets, only 6 of 12 were exact. | worked | once |
| 2.70 | [Counting turns on a second surface map](#count-on-a-second-surface-map) | Where the slabs had been traced before, 2 of 22 counts were wrong (9 %), in the newly traced slabs 5 of 40 (12.5 %). All 7 mistakes were counts that came out too high. In some of the new slabs the second map was so sparse that no pair could be counted (0 pairs). | did not work | once |
| 2.71 | [Same sheet or next turn: a rule for each pair](#same-sheet-or-next-turn) ◊ | It missed its goal by number, not by mistakes: only 233 answers said same sheet, where 300 were asked for, and all 233 were right. Of 6,079 answers in all 99.507 % were right, for next turn 99.49 % of 5,846. On practice places it answered only 5.7 % of the pairs. | worked in part | once |
| 2.72 | [Short steps outward from a known sheet, with three checks](#one-to-three-sheets-outward) ◊ | All 91 steps that could be judged were right: 67 one sheet out, 19 two and 5 three sheets out. But it seldom answers: 95 steps from 141 starts in the test, and 77 of 1,125 possible steps (6.8 %) on practice places. | worked | once |
| 2.73 | [The same count of turns further out](#the-same-count-further-out) ◊ | On one side only 19 of 46 counts were exact; 18 were 1 too high and 9 were 2 too high. On the other side 24 of 32 counts ran 1 too high. Most extra lines belong to large pieces that the tracer had found but nobody had numbered. | did not work | first look |
| 2.74 | [The same count on both sides of the roll](#same-count-on-both-sides) ◊ | Both sides answered at 103 of 129 places and agreed at 90 of them, and all 90 counts were exact. Of 185 false questions 14 were accepted (7.6 %, where 10 % was the most allowed). One side alone was exact in 95 and 93 %. | worked | once |
| 2.75 | [What spoils a count of turns further out](#what-spoils-a-count-further-out) | Clean steps fall slowly outward: 50 % near known ground, then 49, 46 and 43 %. In the next turns outward the most frequent fault is not the hole (4.8 %) but two layers that lie too close together (31 %). Holes become frequent only in the outermost turns (12.7 %). | worked in part | first look |
| 2.76 | [Agreement of three re-cuts of the same trace](#agreement-of-three-recuts) ◊ | It failed. One block was 99.965 % right, the other only 64.1 %, although 19 doubtful sectors had been left out and the rest agreed in all three. The comparison with the neighbouring slab did raise the alarm (0.663 and 0.593 agreement). | did not work | once |
| 2.77 | [Carrying sure numbers three slabs further up](#count-carried-three-slabs-up) ◊ | The numbers died out: 15,618 points in the first slab, 4,626 in the second, 2,821 in the third. All 1,543 points that could be compared agreed, but only 176 test pairs were left where 200 were needed. Nothing of it was used. | not shown | once |
| 2.78 | [Climbing outward in rounds with looser rules](#a-looser-climb-in-rounds) ◊ | The best looser rule reached 29.0 % of the traced surface in the next turns, 11.2 % in those after and 3.4 % beyond, with 33 of 80,334 judged points wrong. Mistakes don't stay small by themselves: a wrong run becomes sure ground for the next round. In one version 61 of 82 mistakes began near one of the two folds. | worked in part | first look |
| 2.79 | [Closed loops as a proof of the turn number](#closed-loops-as-proof) ◊ | It didn't reach its goals, so we made no test. On the slabs it was tuned on, the cut raised the share of right numbers from 97 to 99.9 % and lowered the numbered share from 86 to 27 %. On the other slabs it was 99.49 % right with whole pieces wrong, and on all slabs together 98.60 %. | did not work | first look |
| 2.80 | [Counting sheets by the direction of their fibres](#fibre-direction-across-a-sheet) | No. Fibres can be seen along a sheet, but its two faces do not differ: 0.29-0.45 of the pairs cross by more than 60 degrees, and 0.33 is guessing. One face is about 4-5 voxels thick, and the scan blurs over about 2. | did not work | once |
| 2.81 | [Keeping only runs that touch a sure sheet](#only-next-to-sure-ground) ◊ | No mistake was found: 15,353 of 15,353 points in the test, then 218,722 of 218,722 and 39,700 of 39,700 when the climb was repeated on ground with known numbers. The price is reach. In several rounds on practice places it numbered 13.1 % of the traced surface in the next turns outward, 1.6 % in those after and 0.01 % beyond. | worked in part | once |
| 2.82 | [Numbering a block of slabs without any known number](#number-a-block-from-nothing) ◊ | In the test block 99.970 % of the judged points were right apart from the common shift, in a second block 100 % of 22,644. On a practice block it was 99.889 % of 349,839. It reaches only the inner turns. | worked in part | once |
| 2.83 | [One sure spot gives a whole piece its number](#whole-piece-takes-its-number) ◊ | One slab further 99.32 % were right (716 wrong of 104,757), two slabs further 90.8 %. Stricter versions were wrong too, at the latest from the second slab on, and the program's own check found nothing wrong in these two slabs. | did not work | once |
| 2.84 | [Several solves that agree on the outer turns](#several-solves-that-agree) ◊ | The test was missed: 193,046 of 193,212 points were right, but two whole pieces lay one turn too low. On practice places 70,675 of 70,688 had been right. Two single solves had agreed on only 62-63 % just outside the sure turns and on 16-27 % further out. | did not work | once |
| 2.85 | [The answer that stays the same over many settings](#the-answer-that-stays-the-same) ◊ | The test was missed. One slab gave the same numbers over 300 degrees and was only 90.94 % right, with 5 wrong pieces. On practice slabs 99.931 % of 711,658 points had been right, but the widest range of one slab had been only 55.8 % right there too. | did not work | once |
| 2.86 | [The numbering program at both ends of the scroll](#the-same-program-at-the-scroll-ends) | In the slab where it starts it numbered 23.6 % of the traced inner points of the lower block and 9.6 % of the upper one. With turned zones it was 27.9 and 10.3 %. Whether the numbers are right was not shown. | not shown | first look |
| 2.87 | [The tracer's own turn numbers as further anchors](#the-tracers-own-numbers-as-anchors) ◊ | Further out it gained nothing: the numbered share was .0695 without the extra anchors and .0692 with them. Near the centre it rose from .393 to .563 on the first practice block, at 99.953, 99.950 and 99.955 % right on the three. | worked in part | first look |
| 2.88 | [Two separate starts give two different counts](#two-starts-two-answers) | It failed: every direct joint was refused. Two separate solves of the same papyrus gave different numbers on 44 % of what they share. The differences are whole sectors of the roll, exactly one turn off, across 5-17 pieces, while a check inside one block had found 0 bad steps in 1,005. | did not work | once |
| 2.89 | [Which joints go wrong when the count reaches further out?](#a-guard-for-the-wider-start) ◊ | Wrong joints are rare, 2.0 % of 2,595, and in 47 of 52 cases just one turn off (1). No rule parts them from the right ones: those that stop most of the wrong mass cost 10-35 % of the right one. Whether a block fails depends on the order of joining. | did not work | first look |
| 2.90 | [A small net that counts the step between two sheets](#small-net-counts-one-step) ◊ | The net was right on 91.7 % of the pairs, the plain count on 95.0 %. Where the two differ, the net was right on only 41 %, and 70 % had been asked for. A second, heavier lesson was broken off. | did not work | once |
| 2.91 | [A spiral fitted to the whole roll](#spiral-fitter-beyond-the-core) ◊ | Not in our use: 31.9 % right on the flat sides and 45.6 % at the bends, where 99.5 % had been asked for. | did not work | once |
| 2.92 | [Bringing the centre line back into a crushed core](#centre-line-back-into-the-core) | No. They ended 159 voxels apart, and 150 had been allowed. They do suggest that our centre line runs beside the core there, about 100 voxels off. | did not work | once |
| 2.93 | [The team's Lasagna map as a second layer counter](#lasagna-as-second-counter) ◊ | Surface map 94.1 % right, density 86.7 %, peaks 59.4 %. Where surface map and density agree, 98.9 % are right. Where a traced piece slips to the next sheet, Lasagna shows two layers at 29 % of the places, against 9 % at random ones. | worked in part | once |
| 2.94 | [A chain that stops when its evidence gets thin](#chain-that-stops-itself) | On known ground it ended itself after 15, 16 and 19 good steps, on new ground after 7. In all four runs the two ways differed on a single piece, so this safeguard caught next to nothing. | worked in part | once |
| 2.95 | [Climbing up with two tracing tools as witnesses](#climb-one-slab-up) ◊ | 15,818 of 15,824 known points came out right, and all 14,539 in a second check. The third witness agreed in all 21 chains, but that was too few, so the new numbers stayed candidates. | worked in part | once |
| 2.96 | [Does every turn show two fibre bands?](#two-bands-in-every-turn) ◊ | Not as a rule. 45 % of the turns show two bright bands. Of 314 turns with two clear bands only 25.5 % have the two directions. | did not work | once |
| 2.97 | [First try to count outward with the net](#touch-net-drives-the-count) ◊ | It gained ground, with 9,120 right points on the flat sides instead of 6,155. But in one slab 125 of 4,593 points were wrong (2.72 %), so it failed. The wrong links were ones the net was sure of (0.997 and more). | did not work | once |
| 2.98 | [Let the count grow only where two signs agree](#grow-only-with-two-witnesses) ◊ | The strict rule stays right and soon stands still: 99.91 % right, but ring by ring outward it reaches 46, 18, 7.5 and 2.2 % of the pieces. Every rule that got further was 50-86 % right a few links out. | worked in part | once |
| 2.99 | [Numbering the lowest part from a start of its own](#lowest-part-with-its-own-start) | Not shown. In the last round all 1,511 points that could be checked were right, where 2,000 were needed, and 4 chains between the two slabs agreed, where 6 were needed. | not shown | once |
| 2.100 | [Two slabs of the top part as each other's check](#top-part-from-two-slabs) | In the first round one of the slabs got no number at all. In the second the two shared 11 pairs, all with the expected step, but 2,000 were needed. In the third round all 4,939 known points were right and all 8 chains gave the expected step, but one bar for the shape was missed: 2.33 % of the points ran along the fold, 2.15 % were allowed. | worked in part | once |
| 2.101 | [A net that counts sheets along a ray](#a-net-that-counts-along-a-ray) | 1,326 pieces had enough such rays, where 10,000 were needed. Known ground ends about halfway out to the typical outer piece. We stopped before any training. | stopped | once |
| 2.102 | [All links at once or step by step](#all-links-at-once-or-step-by-step) ◊ | One step from known ground one version of the solver was right on 97.73 %, step by step on 99.5 %; two steps out it was 92.27 against 94.3 %. At steps three and four it was ahead, 81.25 against 67.3 % on 52 pieces, but the main version was not. None reached our bar of 96.31 % at the second step. | did not work | once |
| 2.103 | [Checking outer turn numbers by ladders to the last wrap](#ladders-to-the-last-wrap) | There were 913 ladders where 2,000 were needed, spread over several directions. With same-sheet links as extra rungs there were 2,887, but only 1,318 lay in directions with enough of them. Our net "same sheet or not?" added little: 190 of its 6,180 sure answers were steps to the next sheet. | did not work | once |
| 2.104 | [Counting turns from the outer wrap inward](#counting-from-the-outside-in) | Rays 0.25 degrees apart gave the same count in only 29 to 37 % of the cases, rays a little higher or lower in 12 to 27 %. The count would need 99.5 %. A clean outer edge was found on about 25 % of the rays. | did not work | once |
| 2.105 | [Denser rays give more steps, and more wrong ones](#a-ray-from-every-point) | The ladders to the last wrap rose from 2,687 to 7,557, which was enough. But on one side 3.88 % of the loops failed, against 2.06 % before. Good filters brought the error down to 0.58 % at best where enough ladders stayed; we could bear at most 0.25 %. | worked in part | once |
| 2.106 | [Do public line tracks go round the roll?](#public-line-tracks-round-the-roll) | It takes 26.3 tracks in the middle zone and 44.3 further out, where 17 would have been good enough. In these zones no single track went once round; the longest made 0.79 of a turn. | did not work | once |
| 2.107 | [Layer gaps as a barcode along the height](#gaps-between-layers-as-a-barcode) | Only very close by, and weakly. 16 planes apart the right shift won in 0.32-0.48 of the cases, 288 planes apart in 0.07-0.13. Guessing gives 0.077. | did not work | once |
| 2.108 | [Outer numbers from ladders to both ends](#ladders-to-both-ends) | No piece had such short ladders to both ends, where 10,000 were needed. The inner half alone took 11 steps by the median. | did not work | once |
| 2.109 | [Public spiral-fit sheets as a witness for turn numbers](#spiral-fit-sheets-as-a-witness) ◊ | The offset was not fixed: 20 turns of the fit covered only about 15 to 18 of ours. None of the 7 places gave a usable offset, so we did not use the sheets as a witness. | did not work | once |
| 2.110 | [Settings for carrying numbers from slab to slab](#settings-for-carrying-numbers) | No setting won: the looser ones broke the checks of order. 58 % of the cells that held any known point held fewer than 5. Larger pieces did not help either: 2.6 times the size carried only 0.01 more of the slab. | did not work | once |
| 2.111 | [A numbering that agrees with itself and is worse](#numbers-that-agree-and-are-worse) | Contradictions fell from 13.14 % to 1.42 %. But the share of neighbouring sheets in the wrong order rose from 19.34 % to 43.33 %, because the solver had put two sheets on one number. A third version that knew the order was unstable: only 10.0 % of its changes came out the same from both halves of the evidence. | did not work | once |
| 2.112 | [Best-guess numbers carried by majority over the roll](#majority-numbers-over-the-whole-roll) ◊ | In the middle of the scroll 0.234 of the shared places disagreed, against 0.164 for numbers at most four steps from known ground, and the share grew with the number of steps. At the lower and the upper end not one of 13,433 and 7,600 pieces passed all our checks. After we kept only the first four steps, the numbered area went from 1,668.1 to 449.5 cm². | did not work | once |
| 2.113 | [Counting only along rays without a flaw](#only-rays-without-a-flaw) | Of 3,540 rays a share of 0.042 had five clean sheets on end, 0.0037 had ten and none had fifteen. Only 47 % of the gaps had the usual width. | did not work | once |
| 2.114 | [Denser measuring lets more pieces be checked](#denser-pairs-for-more-checks) | Yes, in this slab: 321 of 628 pieces without a check then had at least 20 pairs, 70 before. | worked in part | first look |
| 2.115 | [Is a number right when two methods agree?](#two-ways-that-agree) ◊ | Only 18 pieces were left where we could look, and 14 of them were right. | did not work | once |
| 2.116 | [Is the check at fault, or the turn numbers?](#neighbour-check-or-the-numbers) ◊ | Both halves gave the same word on 90.5 % of the pieces. Of the estimated pieces 10.0 % passed, of the freshly solved ones 42.6 % on pairs they had not seen. | worked in part | once |
| 2.117 | [Keep only pieces that agree with their neighbours](#pieces-that-agree-with-their-neighbours) ◊ | Of 47 passed pieces 45 were right (0.957). In the whole estimate only 28.1 of 3,040.7 cm2 passed. | did not work | once |
| 2.118 | [Solving all turn numbers at once from the map](#solve-all-numbers-from-the-map) ◊ | Of the points in passed pieces 0.98102 were right, and we had asked for 0.995. In the worst of the six stretches it was 0.70413. | did not work | once |
| 2.119 | [Two counts that should meet in the crushed middle](#two-counts-that-meet-in-the-middle) ◊ | They agreed on only 4.4 to 10.0 % of the shared pieces, by height. That is no better than chance. The most common offset held for no more than 13.3 % of the pairs. | did not work | once |
| 2.120 | [Where new sure ground would help most](#where-new-sure-ground-helps-most) | A ring next to known ground would bring 0.3 to 0.7 cm² for each proven cm² in most of the height we looked at. A small patch far from it would bring about 25 cm² by the median. | not shown | first look |
| 2.121 | [A program that finds and mends wrong numbers](#program-that-mends-numbers) ◊ | Of 371 pieces 40 were wrong before and 40 after. Two versions changed none of them, one changed a single piece, wrongly. | did not work | once |
| 2.122 | [A second tracing as a judge of the check](#second-trace-as-control) | It was no judge: clean pieces were flagged in 75.4 % of cases, all pieces in 73.0 %. But where the second tracing could decide, our estimated numbers contradicted each other on 1,853 of 3,335 joins (56 %). | did not work | once |
| 2.123 | [A strict rule for letting in new turn numbers](#strict-rule-for-new-numbers) ◊ | In the innermost turns no number let in was wrong: 0 of 1,456, 1,442 and 1,065. With misread links the plain solve alone was wrong 105 times. One ring further out only 111 numbers were let in, too few to judge. | worked in part | once |
| 2.124 | [A trained net numbers the whole middle of the scroll](#trained-net-numbers-the-whole-map) | In one go 89.8 % of the checked pieces failed the check, in windows 70.5 %; the rule was to stop above 30 %. Two thirds of the broken contacts were satisfied by the plain solve, so mostly it was the net that erred. | did not work | once |
| 2.125 | [Closed loops as a check of the turn count](#loops-of-a-turn-graph) ◊ | Of the loops made of careful regions only, 179 / 2,124 (8.4 %) did not close, though single contacts were wrong in only 0.84 % of cases. After dropping weak contacts it was 1.3 %, but with the threshold chosen on one half of the slabs this did not hold on the other half. | did not work | once |
| 2.126 | [Does the neighbour check catch a wrong turn number?](#planted-turn-errors) | Errors in a stretch or a piece were caught nearly always (0.998-1.000 and 0.995-1.000). A whole region moved together was caught only 0-22 % of the time. | worked in part | once |
| 2.127 | [Finding a region that is only partly shifted](#find-a-half-shifted-region) | To find a patch of a fifth of the region (0.20) with a chance of 0.95 it needs about 60 contacts. Only 59 of the regions we could test had so many, so we did not run it. | stopped | first look |
| 2.128 | [Finding whole regions that are one turn off](#whole-region-one-turn-off) ◊ | Only 197 regions touch such ground, and five of them looked one turn off; the second look confirmed 3 of the 5. The test found the planted shift in 133 / 197 regions (67.5 %), far fewer than we had asked for. | did not work | once |
| 2.129 | [Growing known ground in rounds](#grow-known-ground-in-rounds) | It never ran. Where the checks had been passed there was nothing left to number, and further out there was no new sure ground to start from. | built, never tested | first look |
| 2.130 | [How much of two hand-made sheets had careful numbers?](#check-at-two-hand-made-sheets) ◊ | On the first sheet 3,803 of 5,091 points had a careful number (74.7 %), on the second 3,781 of 6,246 (60.5 %). | worked in part | once |
| 2.131 | [How often does the check blame a right number?](#false-alarms-of-the-check) ◊ | In the innermost turns it blamed 35 of 1,820 stretches (1.9 %) in the first part and 4 of 424 (0.94 %) in the second. | worked in part | once |
| 2.132 | [Mending flagged pieces one by one](#mend-flagged-pieces-one-by-one) | 9 of the 277 were mended, and a second run with only the good repairs confirmed them; for 227 the program found no clear shift. The net mended 4 of 354. 284 of 310 pieces failed under every single shift from two turns down to two turns up, so one part of the piece is right and another wrong. | did not work | once |
| 2.133 | [One ring outward from the careful numbering](#one-ring-outward) ◊ | On the ground left out it was never wrong (0 of 1,161 and 0 of 158). In the ring itself it could number only 57 of 5,783 pieces, about one in a hundred, though we had expected at least 500. | did not work | once |
| 2.134 | [One solve over all evidence for doubtful pieces](#one-solve-over-all-evidence) ◊ | The gate let 61 changes through. Only one could be judged, and it was wrong; the bar was 0.95 right. Without the gate, in the larger of two test groups, 2 of 9 changes were right and 6 right pieces were broken. | did not work | once |
| 2.135 | [Settling ties in larger and larger groups](#settle-ties-in-larger-groups) ◊ | It was no better than the majority: 26.8 % of its numbers were wrong, against 27.2 %. An earlier test without planted errors had shown 5 wrong of 4,590; it had measured agreement, not the power to correct. | did not work | once |
| 2.136 | [The check over the whole roll](#check-map-whole-roll) | Of 323.8 M points 24.1 M fit their neighbours, 58.6 M do not, 31.4 M have too few pairs, and 209.7 M had no number at all. | worked in part | once |
| 2.137 | [Trying every shift of a region and keeping the best](#try-all-shifts-of-a-region) ◊ | It made no mistake, but it answered in only 6 of 287 regions, where at least 183 were needed. In the open part of the scroll it accepted none of 592 regions. | did not work | once |
| 2.138 | [Turn numbers that change when links are added](#numbers-that-change-with-more-links) | Only 9,730 of 17,076 shared pieces, 57 %, kept their number. With the surer links 17 of 138 agreed. These numbers were not used. | did not work | once |
| 2.139 | [Two separate paths as proof of a turn number](#two-separate-paths-as-proof) ◊ | None of 1,091 safe regions was wrong. But when half of a region was shifted and it was still called safe, it was wrong every time (19 / 19), and in the whole scroll the rule brought only 19 new regions, about 0.45 cm2. | worked in part | once |
| 2.140 | [A promising group that was a miscount](#a-promising-group-that-was-a-miscount) | None could enter: 31 hang on pieces of their own, as others had before, and the other 2 have no link at all. The survey had missed this, and we withdrew the 50.8 cm2 it had promised. | did not work | withdrawn |
| 2.141 | [A second witness for regions with a single link](#a-second-witness-for-single-links) ◊ | The first kind confirmed 3 of the 103 regions and was itself off in 28 of 93 cases. The second confirmed 16 of 103. | did not work | once |
| 2.142 | [Climbing outward from slab to slab](#climb-from-slab-to-slab) ◊ | Within four links 108 of 1,032 numbers were wrong, within two links 3 / 482. In the short-step version 5/644 were wrong in the test, but in the open part of the scroll it ran out of links that pass the check after five steps. | did not work | once |
| 2.143 | [Counting turns by weighing the papyrus](#weigh-the-papyrus) ◊ | Only 5.8 % of the crossings came out within half a turn; counting bright peaks gave 12.3 %. The weight of single turns along one ray scattered by 0.32 of its value. | did not work | once |
| 2.144 | [How far does a known turn number reach?](#how-far-a-known-number-reaches) ◊ | One link away 96.8 % were right, three links away 76.5 %; we had asked for 99 %. | did not work | once |
| 2.145 | [Joining two countings that drift apart](#join-two-countings-at-a-seam) | Only 0.2258 and 0.2324 of the links fitted. The difference grows with the radius, so no single shift per zone holds. | did not work | once |
| 2.146 | [More evidence for pieces the check cannot judge](#more-evidence-for-the-check) ◊ | With all three sources 15 of 2002 passed pieces turned into flags, too many. All 15 came from the added neighbour pairs; without them it was 0 of 2002, but one of the folds then missed its bar, so we did not use it. | did not work | once |
| 2.147 | [Regions that hang on a single careful piece](#regions-that-hang-on-one-piece) ◊ | None of 196 regions was wrong. But of 288 regions that had been let in, the check would have kept out only 89 after a planted shift, so it does not protect against a wrong link. | did not work | once |
| 2.148 | [Regions that vouch for each other](#regions-that-vouch-for-each-other) ◊ | It kept out only 0.75 of 136 regions, whatever the shift: the others passed because their neighbours had moved along with them. With the stricter rule too few regions were left to judge (about 62 of the 100 needed). | did not work | once |
| 2.149 | [Shifting whole regions by one turn](#shift-a-whole-region-by-one-turn) | All 5 regions failed: in the largest, 7 flags went and 7 new ones came. The wide search cleared 60 of 66,539 flags. | did not work | once |
| 2.150 | [Splitting a region where its links disagree](#split-a-region-at-its-contradiction) | A test needed at least 100 such halves and there were 39, so we stopped before it. In the scroll the cut would have opened 3.88 cm2. | stopped | first look |
| 2.151 | [The layer spacing as a gate for new numbers](#layer-spacing-as-a-gate) ◊ | Planted shifts of one turn were caught in 98.1 % of cases, but 5.8 % of the right regions were blamed too, where 2 % was the most we had allowed. | did not work | once |
| 2.152 | [The public winding-surface net as a second witness](#winding-surface-net-as-a-witness) ◊ | 30.9 % of the steps were right as they came and 86.4 % at best after fitting the scale of the net. The order of neighbouring sheets was right in 98.8 %. | did not work | once |
| 2.153 | [When the check blames our careful numbering](#flags-on-our-careful-numbering) ◊ | The disagreement was not scattered: it went almost entirely to one neighbouring piece, and the two lay one turn too far apart. In 12 of the 37 flags the contacts said the same, so one of the two pieces is probably off by a turn. | worked in part | once |
| 2.154 | [Who was wrong when the climb was stopped?](#who-was-wrong-when-the-climb-stopped) | In the first run the older estimate was wrong in 2 cases, the climb in 1, and 1 stayed open. In the second run the estimate was wrong in 3 cases and the climb in 2. | worked in part | first look |
| 2.155 | [Why each traced piece has no careful number](#why-each-piece-has-no-careful-number) ◊ | Careful numbers cover 360 cm2. On 5,340 cm2 the check speaks against the estimated number, 3,711 cm2 have no link to a careful piece, and 2,062 cm2 have no estimate at all. | worked in part | once |
| 2.156 | [A fresh start elsewhere in the scroll](#a-fresh-start-elsewhere-in-the-scroll) ◊ | It agreed with them on .845 of the points, and .99 had been asked. In six of the eight slabs one flat side came out a whole turn too low, and the surface map misses the same turn, so the check did not notice. | did not work | once |
| 2.157 | [Carrying numbers from slab to slab](#carry-numbers-from-slab-to-slab) ◊ | After the first slab 96.2 % were right, after the last 66.7 %. | did not work | once |
| 2.158 | [Carrying turn numbers up the scroll at a fixed angle](#carry-numbers-up-at-a-fixed-angle) ◊ | After about a hundred pixels only 65 % of the numbers were right, and within 500 pixels 42 %. We had expected 99 %. | did not work | once |
| 2.159 | [Copying the turn number from above or below](#copy-the-number-from-above-or-below) | All 2,061.6 cm2 got a number this way, but the check blamed 99.5 % of the pieces it could judge. | did not work | once |
| 2.160 | [Counting layers by the air between them](#air-gaps-as-a-layer-count) ◊ | At normal spacing the dark gaps alone were right in 63.9 % of the steps, the traced layers alone in 89.7 % and both together in 78.8 %. The best way, which lets neighbouring rays help, reached 95.4 %. | did not work | once |
| 2.161 | [Counting layers outward along rays](#count-layers-along-rays) ◊ | The best way was right for 98.4 % of the answers one layer out, but for only 78.0 % at ten to nineteen; 99 % had been asked. | did not work | once |
| 2.162 | [Counting sheets by their fibre directions](#fibre-directions-as-a-layer-count) ◊ | The right number of steps came out in 41.1 % of cases at wide spacing and 60.0 % at narrow spacing, against 98 % asked. | did not work | once |
| 2.163 | [Following a sheet once round in a single cut](#close-one-lap-in-a-single-cut) ◊ | Of 56 closed laps 2 were right, and 97 % of the starts never closed. | did not work | once |
| 2.164 | [How much would one more known number open?](#what-one-more-known-number-opens) ◊ | By this reckoning 50 new numbers would open about 222 cm2 one link away and 659 cm2 within two links. That is far more than we had guessed beforehand. | not shown | first look |
| 2.165 | [How some pressed places got their careful numbers](#how-pressed-places-got-their-numbers) ◊ | No: the 315 pieces came the same ways as all the others. They are pressed pockets inside well known ground, and the same ways could reach at most some 17 cm2 more. | did not work | once |
| 2.166 | [Letting in whole regions that agree inside](#let-in-whole-regions) ◊ | The run let in 76.8 cm2. A count afterwards showed that 108/123 of the regions rested on pieces of their own, so the two links were not separate, and we took that area out again. With honest links the last run let in 3.15 cm2. | did not work | once |
| 2.167 | [Only counts that pass every check on the way](#let-in-only-counts-that-pass-every-check) ◊ | Still 1.20 % of the numbers let in were wrong one layer out and 10.35 % at four to nine; 1 % at most had been asked. | did not work | once |
| 2.168 | [What blocks the numbering: pressed layers or distance?](#what-blocks-the-numbering) ◊ | Only 604 cm2 (5.4 %) of that area lies within 15 layers of a known piece. Closely pressed layers hold only 523 cm2 (4.7 %). | worked in part | once |
| 2.169 | [When may a counted number count as known?](#when-may-a-counted-number-count-as-known) ◊ | With planted mistakes only 0.28 % of the numbers let in were wrong. With the real counter it was 14 of 212 (6.6 %), because its mistakes come in patches: a hidden turn over 30 mm was caught in only 49.3 % of cases. | did not work | once |
| 2.170 | [A slip at the seam of the angle](#a-slip-at-the-seam-of-the-angle) ◊ | Before the mending that fold scored 0 %, always off by exactly 2 turns; after it both folds came out at 95 to 97 %. | worked in part | first look |
| 2.171 | [Are there mistakes in our own careful numbers?](#mistakes-in-our-own-careful-numbers) ◊ | By our rules none was a proven mistake. But 25 pairs are two separate sheets, one layer apart, with the same number, on 2.04 cm2, and the scan could not tell whether they are two turns or one sheet split in two. | not shown | once |
| 2.172 | [Ask for a clear lead before a big change](#ask-for-a-clear-lead-before-a-big-change) ◊ | 98.1 % of the pairs were then right, before it 96.7 %. No new test was made. | not shown | first look |
| 2.173 | [Counting layers across a fold fails on both scrolls](#counting-layers-across-a-fold) | Rarely. On PHerc 0211 each side has some 70 layers, and the two sides agree within one layer at 9 % of the folds. The count fails on PHerc 1447 too. | did not work | once |
| 2.174 | [Does a solve that agrees with itself show its errors?](#does-inner-agreement-show-errors) ◊ | No: the worst known part of the roll had 13.2 % contradictions, and parts that are nearly free of errors 11.5-12.8 %. The parts of the scroll where nothing can be checked look just as good as the tested part, which proves nothing. | did not work | once |
| 2.175 | [Each turn may occur only once on a ray](#each-turn-only-once-on-a-ray) ◊ | It is a real but weak sign: pieces with many such steps were wrong 36 % of the time, others 8 %. In an untested part of the scroll the share of such steps is 11.3-13.6 %, in the tested part 7.0-8.1 %. | worked in part | once |
| 2.176 | [Finding the centre of a flattened roll by program](#finding-the-centre-of-a-flattened-roll) | The programs missed the centre by 160 to 270 px and by 494 to 584 px. Both rules for the direction failed as well. | did not work | once |
| 2.177 | [Finding wrong numbers without knowing the answer](#find-wrong-numbers-without-the-answer) ◊ | They tell right from wrong at .74 and .65, where one half is guessing. A wrong number is as steady as a right one. | did not work | once |
| 2.178 | [How much of the solver's success is the tracer's?](#how-much-of-it-is-the-tracers-own-work) ◊ | In the part of the scroll where the solver had been tested the tracer alone was right in 91.2 % of cases and the solver in 98.3 %, and that lead came from one slab of five. In another part the tracer was nearly always wrong and the solver nearly always right. | worked in part | once |
| 2.179 | [One solve for all turn numbers at the folds](#one-solve-for-all-turn-numbers) ◊ | 896 of 910 pairs were right; 0.90 had been asked as the lower bound. | worked | twice |
| 2.180 | [Rebuilding a method from its description alone](#rebuild-a-method-from-its-description) ◊ | The global solve came out the same, but the choice at single ends did not: 47/50 right at 27.0 % of the ends, against 59/61 at 33.0 % in the original. We had asked for 95 % at 30 %, so we did not go on to new ends. | did not work | once |
| 2.181 | [Where the solver corrects the tracer](#where-the-solver-corrects-the-tracer) ◊ | 143/168 pairs were right (85.1 %), and 0.90 had been asked as the lower bound. The tracer was right on none of them. | did not work | twice |
| 2.182 | [How often does our count slip by a turn?](#turn-slips-along-hand-made-sheets) | It slipped on 20 % of the one sheet and 8 % of the other, mostly by one turn. Our own check, carrying the numbers along the roll and back again, had kept 95.2 % of the points on their turn. | worked in part | once |
| 2.183 | [A program that confirms turns by columns of text](#a-program-that-confirms-turns-by-columns) | With very clear made-up columns it confirmed .16 to .39 of the surface, .98 to .99 of it rightly, where always saying 'fine' would give .95 to .97. With fainter ones it stayed silent. | built, never tested | first look |
| 2.184 | [Can the columns of text count the turns?](#columns-of-text-as-a-turn-counter) | The columns come every 77 to 78 mm in 4 of 6 strips, so the rhythm is there. On four strips the program gave a turn to .38 of the papyrus, .99 of it rightly, but it mended none of the wrong guesses. | not shown | once |
| 2.185 | [Column gaps as a barcode for the turn](#column-gaps-as-a-barcode) | On the strip that counts it found the right turn in .43 of the cases, where chance gives .29. We had asked for .70. | did not work | twice |
| 2.186 | [One missing sheet or two: the program can't tell](#one-missing-sheet-or-two) | On one patch they agreed on only .088 of the ground, as they should, but on the other on .438. That is too much for a sure sign. | did not work | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="are-the-faults-single-points"></a>
### 2.1 Are numbering faults single broken points?

*22 November 2026 · did not work · counted: once*

**Question.** Does the field of turns break at single points, as in a crystal, so that each could be mended alone?

**What we did.** On PHerc 0826 we walked around small discs of the winding field and counted how many turns were missing or left over.

**Result.** No. The faults are spread out: a median of 0.8 turns per disc of 0.22 mm and 3.6 per disc of 0.75 mm.

**Limits.** One scroll and one kind of field.

<a id="counting-turns-by-mass"></a>
### 2.2 Counting turns by weighing the papyrus

*22 November 2026 · did not work · counted: once*

**Question.** If every turn holds the same papyrus, can turns be counted by adding up mass along a ray?

**What we did.** We added up scan density along rays and compared it with the turns of a fitted spiral and with hand-traced sheets.

**Result.** No. The count drifted by 1.2 to 1.6 turns in the median and 2.2 to 3.9 in the worst tenth. The mass between a sheet and the next varied by 0.315 from place to place; 0.15 was the limit.

**Limits.** One scroll and a few slices.

<a id="does-a-wide-gap-hide-a-sheet"></a>
### 2.3 Does a wide gap in the map hide a sheet?

*25 November 2026 · did not work · counted: once*

**Question.** If two sheets of the surface map lie unusually far apart, is there a missed sheet between them?

**What we did.** At wide gaps we looked in the scan itself.

**Result.** Mostly not: a sheet showed in only 22, 13 and 16 % of them in the three thirds. The rest is air.

**Limits.** PHerc 0211 only.

**For others.** Don't add a turn because of a wide gap alone.

<a id="one-number-per-turn-by-a-tracer"></a>
### 2.4 One number for each turn, slice by slice

*25 November 2026 · worked in part · counted: once*

**Question.** Can a tracer that follows the surface map give every turn of PHerc 0211 one number of its own?

**What we did.** A tracer followed the lines of the public map through 66 slices, and we compared its numbers with a published sheet.

**Result.** Partly. In every slice at least 90.7 % of the sheet's points got one and the same number, but only 26 of 66 slices passed all rules.

**Limits.** PHerc 0211 only. One published sheet as the truth.

**Later.** Later numbers came from other methods; see the page turn-numbers.

<a id="solvers-that-vote-on-turn-numbers"></a>
### 2.5 Solvers that vote on turn numbers

*25 November 2026 · did not work · counted: once*

**Question.** If many small counts vote, can a solver give every piece of sheet the right number?

**What we did.** Three solvers got the same votes, counts of sheets between neighbouring pieces, in one slab of PHerc 0211.

**Result.** None was good enough. The best got 0.849, 0.802 and 0.821 of the steps right in the inner, middle and outer third.

**Limits.** The judge is a count in the scan by another program of ours, not a proof.

<a id="numbers-from-a-spiral-fit"></a>
### 2.6 Turn numbers from a spiral fit

*25 November 2026 · did not work · counted: once*

**Question.** Can a spiral fit tell which turn of PHerc 0211 a piece of sheet belongs to?

**What we did.** We checked along rays whether the next sheet always gets the next number.

**Result.** No. In no part did more than 0.78 of the steps fit; 0.90 was needed.

**Limits.** PHerc 0211 only. Our settings may be the reason.

<a id="counting-layers-in-the-outer-third"></a>
### 2.7 Counting layers along a ray

*26 November 2026 · did not work · counted: once*

**Question.** Does counting the layers of the scan along a ray give the number of turns in the outer third?

**What we did.** The count was compared with our numbers at 2,458 pairs, next to a plain guess: distance divided by the usual spacing.

**Result.** No: it agreed at 33.8 and 25.4 %, the plain guess at 39.2 %.

**Limits.** Our own numbers, themselves unsure there, were the measure.

<a id="small-gains-in-the-vote-solver"></a>
### 2.8 Small gains in the vote solver

*26 November 2026 · worked in part · counted: once*

**Question.** Do better votes lift the numbering of the middle third?

**What we did.** We mended the slipping rays and gave the counts along rays two and four times the weight.

**Result.** A little: the share by area rose from 0.622 to 0.720. Other changes were noise.

**Limits.** The judge is a count in the scan by another program of ours, not a proof.

<a id="splitting-pieces-to-number-more"></a>
### 2.9 Splitting pieces to number more

*26 November 2026 · did not work · counted: once*

**Question.** If a piece carries two numbers, can it be split so that both parts can be used?

**What we did.** Pieces with several numbers were cut where the number changes. The new parts were judged by an AI model.

**Result.** More surface got a number, +36.2 % in one slab, but 3 of 48 tiles crossed to another sheet; 5 % was the limit.

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="two-numberings-that-cant-be-joined"></a>
### 2.10 Two numberings that can't be joined

*26 November 2026 · did not work · counted: once*

**Question.** Do two numberings of the same slab differ by one fixed step, so that they can be joined?

**What we did.** We compared the numbers that two of our methods gave to the same pieces.

**Result.** No: 6.5 % were equal, 45 % lay one turn apart and 38 % two.

**Limits.** One slab of PHerc 0211.

<a id="copying-numbers-along-rays"></a>
### 2.11 Copying numbers along rays

*27 November 2026 · did not work · counted: once*

**Question.** Can a missing turn number be copied from pieces further along a ray?

**What we did.** First we took the number from single pieces and asked for it back. Then we took it from all pieces of a whole turn at once.

**Result.** It looked perfect in the first test, 0.9935 and 0.9915 right in two slabs, because a neighbour on the same sheet still had the answer. With the whole turn gone it was 0.8594 and 0.8978.

**Limits.** The truth is our own tracer's numbers.

**For others.** Take away the whole sheet, not single pieces, or the test answers itself.

<a id="numbers-passed-between-touching-pieces"></a>
### 2.12 Numbers passed between touching pieces

*27 November 2026 · worked in part · counted: once*

**Question.** Can turn numbers be passed on through pieces of sheet that touch each other?

**What we did.** A graph of touching pieces carried the numbers of our tracer to pieces whose number was taken away. A mend left out pieces whose neighbours disagree.

**Result.** In the middle third the mend raised the share of right numbers from 0.872 to 0.963. In the outer third, tried later, it stayed below the 0.98 we had set.

**Limits.** The truth is our own tracer's numbers, not a checked one.

<a id="does-the-centre-line-cause-faults"></a>
### 2.13 Does the centre line cause wrong numbers?

*28 November 2026 · not shown · counted: once*

**Question.** Do wrong turn numbers sit where the scroll's centre line jumps?

**What we did.** We compared strips that cross a jump of the centre line with clean strips of the same slabs.

**Result.** Not shown: they were only a little worse (+0.056), and that comes by chance with p 0.195.

**Limits.** PHerc 0211 only.

<a id="neighbours-two-numbers-apart"></a>
### 2.14 Neighbours that were two numbers apart

*27 and 28 November 2026 · worked in part · counted: once*

**Question.** Why did neighbouring sheets in one slab get numbers that differ by two?

**What we did.** We compared the turns of the spiral fit that gave the numbers with the sheets of the map. Then we took the extra turns out in two ways.

**Result.** The fit had squeezed in turns that do not exist: near the centre they lay 7.9 to 16.0 voxels apart, the sheets 19 to 21. A repair cut the faulty steps from 27.6 to 3.11 %, but the two ways did not give the same numbers.

**Limits.** One slab. The repair was not used.

**For others.** Compare the spacing of a fit with the spacing of the sheets before you take its numbers.

<a id="relabel-one-bad-slab"></a>
### 2.15 Repair a badly numbered slab with the tracer's steps

*28 November 2026 · did not work · counted: once*

**Question.** Can the wrong turn numbers of one slab be repaired by shifting whole strips the way the tracer's local steps say?

**What we did.** In one tall slab many of our old strips carried the wrong number. Each strip got one shift, voted by the steps HerculeX showed around it.

**Result.** Not enough. The errors fell from 31.0 to 19.2 %, that is 0.62 of what they were; half was asked. Votes from shuffled numbers gave 42.1 %.

**Limits.** One slab, and strips that were replaced later.

**For others.** A strip that lies on two sheets can't be repaired by one shift. Cut it first.

<a id="numbers-only-where-proven"></a>
### 2.16 A program that only writes down proven numbers

*29 November 2026 · did not work · counted: once*

**Question.** Can turn numbers be given only where the laws of a roll prove them?

**What we did.** We wrote down what must hold in a roll: a sheet never crosses itself, the next sheet out is the next turn, a closed lap adds one. A program gave a number only where two separate chains of such relations met. It ran on one tall slab.

**Result.** It proved nothing: of 390.2 cm² of traced pieces 0 got a certified number. 37,359 of 55,058 relations contradicted stronger ones. A first count of 43.0 cm² was taken back the same day.

**Limits.** One tall slab of PHerc 0211.

**For others.** Two rules that look safe, one piece is one turn and one bright layer is one turn, were both broken in the traced data.

<a id="next-turn-lies-one-sheet-away"></a>
### 2.17 Are sheets with neighbouring turn numbers really neighbours?

*29 November 2026 · worked in part · counted: first look*

**Question.** If our numbers call two sheets one turn apart, does the lower one lie just inside and the higher one just outside?

**What we did.** At two places of one slab of PHerc 0211 we measured the distance from a sheet to the sheets numbered one lower and one higher, along the line from the centre of the roll. The rule, written down before: opposite sides, 8 to 60 voxels away, and the same direction at both places. The numbers were an early version of ours.

**Result.** Both places passed: 18.5 voxels inside and 18.6 outside at the first, 14.2 and 17.3 at the second.

**Limits.** Two places, not drawn by lot. It says that neighbours are neighbours there, not that the numbers are right elsewhere.

**For others.** This check needs no truth: any numbering of turns must pass it.

<a id="layers-along-long-rays"></a>
### 2.18 Count all layers along long rays

*29 November 2026 · not shown · counted: once*

**Question.** Which of two surface maps gives the steadier number of layers along a long ray?

**What we did.** We counted the layers of atlas-mini-h and surface-m7 on the same rays, cut after cut, in three blocks.

**Result.** Neither is steady. On 48 to 63 % of the rays the count changed by more than one from cut to cut, with both maps. atlas-mini-h shows 17 to 28 % more layers.

**Limits.** It can't say which map is closer to the truth. A fourth block gave no usable ray.

<a id="labels-from-cut-to-cut"></a>
### 2.19 Do labels hold from one cut to the next?

*29 November 2026 · did not work · counted: first look*

**Question.** Inside one slab, do the labels of the layers stay the same from one cut to the next?

**What we did.** We compared the labels of neighbouring cuts inside five tall slabs, with the program we had used across the borders.

**Result.** The most common label held, but 4 to 48 % of the places differed by one from cut to cut.

**Limits.** Labels of that time, made plane by plane.

<a id="does-a-smooth-spiral-follow-single-sheets"></a>
### 2.20 Does a smooth spiral follow single sheets?

*29 November 2026 · did not work · counted: once*

**Question.** Is the turn number of a smooth spiral, fitted to a whole slab, right from point to point on one sheet?

**What we did.** A spiral had been fitted to one tall slab. We read its turn number along the edges inside the tracer's pieces, where the number must not change.

**Result.** Not closely enough. It stayed right on 0.883 of the edges; 0.95 was the lower of two bars. It slipped inward as often as outward.

**Limits.** One slab. The tracer's pieces were the yardstick, and some of them slide.

**For others.** A smooth spiral cuts across the sheets of a crushed roll.

<a id="does-one-slab-show-extra-layers"></a>
### 2.21 Does one slab show more layers than the next?

*29 November 2026 · not shown · counted: first look*

**Question.** Do the numbers of two slabs drift apart because the surface map shows more layers in one of them?

**What we did.** We counted the crossings of the surface map per degree and distance in four tall slabs.

**Result.** No. On both sides of the border the counts are the same, for example 12.16 against 12.13 and 10.60 against 10.55 per degree.

**Limits.** It rules out one cause only.

**For others.** The drift came from the labelling, not from the map.

<a id="does-the-count-close-after-one-lap"></a>
### 2.22 Does the count close after one lap?

*29 November 2026 · did not work · counted: first look*

**Question.** After one full lap round the roll, does the number go up by exactly one?

**What we did.** The old labels had been made with the roll cut open along one ray. In five tall slabs we compared the labels on both sides of that cut.

**Result.** Hardly ever. The share of right steps in the five slabs was 0.00, 0.01, 0.68, 0.28 and 0.06.

**Limits.** Labels of that time.

**For others.** One lap must add one. This check needs no truth, so run it on any numbering first.

<a id="spiral-number-for-whole-pieces"></a>
### 2.23 Give each piece the spiral's most common number

*29 November 2026 · did not work · counted: once*

**Question.** Does the spiral's number become right if each traced piece takes the most common one on it?

**What we did.** Same spiral, same slab: each piece got the number most of its points had. We compared neighbours outward, which must differ by one.

**Result.** No. On the pieces from atlas-mini-h they did in 0.614 of the pairs, with the tracer's own numbers in 0.778. On surface-m7 it was no better.

**Limits.** One slab.

**For others.** The spiral was off by whole turns over whole pieces, so averaging did not help.

<a id="is-one-bright-layer-one-turn"></a>
### 2.24 Is one bright layer one turn?

*29 November 2026 · not shown · counted: once*

**Question.** Does each bright layer in the scan stand for one turn, or do the two plies of one sheet show as two layers?

**What we did.** Three signs in one tall slab: do the gaps alternate between short and long, is there a second group of half-heavy layers, do neighbours have fibres crossed as on two plies. Then closed laps, where one turn is known.

**Result.** Open. None of the three signs showed plies: the crossed fibres appeared in 1 of 20 pairs. But inside the closed laps we counted 1.81 layers a turn.

**Limits.** One tall slab, and few closed laps. The number of layers depends on how strongly one smooths.

**Later.** On PHerc 0139 and 0814 bright layers 8 to 9 voxels apart were found on 22 December to be mostly the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** Don't take a layer for a turn before you have counted layers inside a lap you are sure of.

<a id="count-layers-only-where-clear"></a>
### 2.25 Label layers only where the stack is clear

*29 November 2026 · did not work · counted: once*

**Question.** Can layers be counted column by column and labelled only where two routes agree?

**What we did.** In one tall slab we set short columns of scan across the stack, kept layers that stand out in both halves of the data, and linked them from column to column. Each version first had to pass on made-up stacks with touching sheets.

**Result.** 0.689 of the columns were clear and 0.125 held touching sheets. A version that certified 20.2 % of the points failed on the made-up stacks and was withdrawn. The one that made no mistake there certified 0.59 %.

**Limits.** Small windows of one slab.

**For others.** Two sheets closer than about three voxels are one band in this scan, and no local rule can tell.

<a id="vote-over-several-traces"></a>
### 2.26 Let several traces vote on each step

*29 November 2026 · did not work · counted: once*

**Question.** Does a vote of several runs of the tracer give better steps outward than one run?

**What we did.** For each step from sheet to sheet in one tall slab we let the run on the other map, other heights and the neighbouring block vote.

**Result.** Hardly: 0.898 right against 0.886 for one run. A vote that knew only the average and nothing about the place got 0.972.

**Limits.** Closed after the first of four slabs.

**For others.** If a check rewards the answer "one step" everywhere, a vote that always says so wins it. Test your check with such a vote.

<a id="number-a-slab-from-links-alone"></a>
### 2.27 Number a slab from links alone

*29 November 2026 · did not work · counted: once*

**Question.** Can a whole slab be numbered from same-sheet links between overlapping traces?

**What we did.** Three ways: links alone, links between pieces cut wherever they slide, and links through small frames of scan followed layer by layer.

**Result.** All three drifted or merged turns. With links alone the order outward held in 0.6 % of the places, with the tracer's own numbers in 99.8 %. With the cut pieces 23 and 33 % of the steps over a full spacing counted as no step; with the tracer's own numbers, slightly corrected, 3.7 and 7.6 %.

**Limits.** One tall slab. The check is the spacing of the layers, no truth.

**For others.** Same-sheet links merge turns on a crushed roll. The count must come from something that goes round.

<a id="count-from-order-and-height"></a>
### 2.28 Number a slab from order and height alone

*29 November 2026 · did not work · counted: once*

**Question.** Can a slab be numbered from the order of its layers and from how they go on in height, without old labels?

**What we did.** Every crossing of the surface map was linked to the next cut and to its neighbour outward, and a solver looked for the numbers that fit best. We built three versions.

**Result.** No. The first made two slabs agree on 0.70 of the crossings (0.80 asked) and got 0.84 and 0.81 of the links it had not seen right (0.95 asked). With links along the layer it got worse.

**Limits.** One border between two slabs.

**For others.** Links between neighbouring points, weighted high, merge sheets that touch.

<a id="one-run-across-the-border"></a>
### 2.29 One run of the tracer across a slab border

*29 November 2026 · did not work · counted: once*

**Question.** Does one run of the tracer over the border of two slabs give numbers that hold on both sides?

**What we did.** HerculeX traced a block that reaches over the border, once on atlas-mini-h with double layers merged, once on surface-m7. Our strips on both sides took its numbers.

**Result.** Neither held. The numbers agreed on 0.324 of the matched places with the first map and on 0.487 with the second; 0.80 was asked.

**Limits.** One border, only just over a hundred matched places.

**For others.** Inside a piece the count held. The pieces were too short to carry it across.

<a id="closed-laps-as-a-truth"></a>
### 2.30 Pieces that go round once and prove the count

*29 November 2026 · worked in part · counted: once*

**Question.** Are there traced pieces that go once round the roll and meet themselves one turn further on, so that they count one turn for sure?

**What we did.** In one tall slab, on both maps, we took the pieces that reach a full lap, threw out those that meet themselves too early, and cut pieces open where a slide could sit.

**Result.** A few. Of the first 22 only one was clean, and another lap we had trusted turned out to be a bridge across the start ray. After the cutting 23 passed the first check and 11 the strict one.

**Limits.** One slab. Laps wider than the search distance are not found.

**For others.** Closed laps are the only free truth inside an unopened roll. Unroll the angle along the piece itself, never from the tracer's number.

<a id="repair-steps-by-counting-between-strips"></a>
### 2.31 Repair strip numbers by counting between strips

*29 November 2026 · did not work · counted: once*

**Question.** Do two slabs agree better after each is repaired with a count of the layers between its own strips?

**What we did.** In two neighbouring slabs we counted the layers between strips in the scan and in the surface map, kept the pairs where both gave the same number, and solved for the smallest repair. Each slab was repaired by itself.

**Result.** No. The agreement at the border went from 0.399 to 0.351, with 0.80 asked. A wrong number planted on purpose was found and undone in both slabs.

**Limits.** One border.

**For others.** A repair that undoes a planted error can still make the real numbers worse.

<a id="rescale-the-count-by-closed-laps"></a>
### 2.32 Rescale the tracer's count by closed laps

*29 November 2026 · not shown · counted: first look*

**Question.** If the tracer counts too many layers as turns, can the width of closed laps set the scale?

**What we did.** In one tall slab two neighbouring pieces became one turn apart only if their distance was at least half of the lap width measured nearby.

**Result.** It traded one fault for another. On one map the steps that came too early fell from 40 % to 27-29 %, but the steps that were swallowed rose from 2.1-2.7 % to 4.4-5.2 %.

**Limits.** Judged by spacing only, without a truth.

<a id="one-offset-between-slabs"></a>
### 2.33 Tie two numbered slabs with one whole number

*29 November 2026 · did not work · counted: once*

**Question.** Can the turn numbers of two neighbouring slabs be tied by one and the same whole number?

**What we did.** Each tall slab had been numbered by itself. At four borders we matched the strips on both sides and took the most common difference. A count of layers in the scan checked it.

**Result.** No, at none of the four. The best single difference explained 0.29 to 0.40 of the matched places; 0.80 was asked. Across a border 59 to 72 % of the neighbouring pairs contradicted each other, inside a slab 22 to 39 %.

**Limits.** Numbers of that time, replaced since. Two borders had fewer than a hundred matched places.

**For others.** The border between two slabs was easy to match. The numbers inside each slab were the problem.

<a id="tiny-patches-instead-of-long-pieces"></a>
### 2.34 Tiny patches instead of long traced pieces

*29 November 2026 · did not work · counted: once*

**Question.** Is a slab numbered better from tiny patches than from long traced pieces that may slide onto another sheet?

**What we did.** We ignored the tracer's pieces, cut the traced surface of one tall slab into tiny overlapping patches and joined them where they overlap. In a second version a join was allowed only where the scan shows no dark gap between.

**Result.** No. Tiny patches rarely slide (5.9 %), but joining them merged the turns: the step outward was right in 19.5 % of the places left out. With the look at the scan it was 64.7 %, still below the tracer's own numbers with 85.5 %.

**Limits.** One tall slab, traced on atlas-mini-h. Right means one turn between neighbours outward, which takes one bright layer for one turn.

**For others.** Overlaps that agree and circles that close can't see a slide between sheets. The strongest help was to ask the scan for a dark gap.

<a id="where-the-numbers-slip"></a>
### 2.35 Where along a ray does the numbering slip?

*29 November 2026 · worked in part · counted: first look*

**Question.** If two slabs don't differ by one number, where does the difference change?

**What we did.** At the same four borders we followed the matched layers outward and looked at each place where the difference between the two numberings changed.

**Result.** It changed at 25 to 48 % of the steps, mostly by one, and drifted with the distance from the centre. In 66 to 74 % of these places both slabs saw the same layers and only the label was wrong. In 26 to 34 % one of them had missed or added a layer.

**Limits.** Looked at after the test, at the same borders.

**For others.** Most slips were made by the labelling program, not by the surface map.

<a id="do-layers-come-in-pairs-further-out"></a>
### 2.36 Do layers come in pairs further out?

*30 November 2026 · not shown · counted: once*

**Question.** Do two bright layers make one turn in the outer part of the roll?

**What we did.** If layers came in pairs, narrow and wide gaps would alternate. We measured the gaps on 30,000 lines in each of five distances from the centre, over five tall slabs.

**Result.** Not shown. Gaps don't alternate: neighbours are slightly alike, +0.081 outside and +0.079 inside. But they don't alternate inside known closed laps either, where one turn holds 1.81 to 2.20 fine layers.

**Limits.** The number of layers per turn hangs on the smoothing: with a coarser one it is 1.21 to 1.43. A second measure failed its own check and was not used.

**Later.** On PHerc 0139 and 0814 bright layers 8 to 9 voxels apart were found on 22 December to be mostly the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** Try such a sign first where you know the answer. Here it is silent there too.

<a id="do-two-maps-give-the-same-numbers"></a>
### 2.37 Do two surface maps give the same numbers?

*30 November to 1 December 2026 · not shown · counted: once*

**Question.** Does a solver for whole slabs give the same turn numbers whether the traces come from one surface map or another?

**What we did.** The solver uses the spacing of the layers and the closed laps. We ran it on traces from atlas-mini-h and from surface-m7 and compared the numbers at the same places, over twelve pairs of traces, with several tables of the spacing.

**Result.** Not shown. With the first table the two agreed on 0.385 of the places, no better than the tracer's own numbers (0.397). A wider spacing gave 0.557, but most of that seems to come from counting coarser: the tracer's numbers taken in twos or threes give 0.531 and 0.606.

**Limits.** Agreement is no truth. Three control runs were stopped.

**For others.** Agreement between two maps rises when you count coarser. Compare only at the same fineness.

<a id="same-marks-on-neighbouring-layers"></a>
### 2.38 Is every bright layer a turn of its own?

*30 November 2026 · worked in part · counted: once*

**Question.** Bright layers lie closely packed in the scan. Is each of them a turn of the roll, or do two belong to one sheet?

**What we did.** If two bright layers were the front and the back of one sheet, only every second one should carry marks. We took spots outside the middle of PHerc 0211 where Reader V3 marks something and asked whether the next layer and the one after it are marked too. The rule was written down before.

**Result.** The next layer is marked in 19 of 292 cases, the one after it in 15 of 202. The ratio, 0.88, passes the rule (0.7) and speaks for a turn in every layer, but its range runs from 0.41 to 1.97. Where two traced sheets lay only 7 to 11 voxels apart, 7 of 10 pairs had the same marks: one sheet traced twice.

**Limits.** Marks are few there and not spread evenly, and many may be structure and not ink. The maps were read once on the Mac's graphics chip.

**Later.** Bright layers 8 to 9 voxels apart were later found to be mostly the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** Two traced sheets that lie closer than sheets usually do are probably one sheet counted twice.

<a id="one-program-that-may-leave-parts-open"></a>
### 2.39 One solver that may leave parts unnumbered

*30 November 2026 · did not work · counted: once*

**Question.** Can one whole-number program number a slab if it may call a piece a loose layer or leave it open?

**What we did.** The program gives each piece one whole number and a flag, sheet or loose layer. It had been built and tried on a simulated crushed roll. We ran it unchanged on three traces of one tall slab.

**Result.** On the simplest simulated roll 1.00 of the area it answered was right. On the real slab the solver ran out of time, 26, 3 and 15 % of the steps ran backwards, and almost nothing was resolved.

**Limits.** No sign was found on PHerc 0211 that tells a loose layer from a sheet, so that input was a coin toss.

**For others.** A simulated roll is kinder than a real one. Measure the inputs on the real scan first.

<a id="turn-numbers-from-a-packed-mesh"></a>
### 2.40 Turn numbers from the grid of a public mesh

*30 November to 1 December 2026 · did not work · counted: withdrawn*

**Question.** Can turn numbers be read off the grid of the public sheet that HerculeX made of the whole roll?

**What we did.** We followed the angle round the centre line along the rows of the mesh and counted laps.

**Result.** Our count was wrong and was taken back within minutes: rows came out 102 to 106 turns wide, while the mesh's own file says 81.4. Its columns are places where patches were packed, not places along the papyrus.

**Limits.** This says nothing about the mesh itself, only about our reading of its grid.

**For others.** Neighbours in the grid of a packed mesh need not be neighbours on the sheet.

<a id="count-dark-gaps-on-the-flat-sides"></a>
### 2.41 Count dark gaps on the flat sides

*1 December 2026 · did not work · counted: once*

**Question.** On the flat sides of the roll, does the number of dark gaps give the number of turns?

**What we did.** We laid the flat sides of one tall slab out as pictures, kept only dark gaps that run on for a long way, and counted them between points known to be one turn apart on a public hand-traced sheet.

**Result.** No. The count was right for 0.378 of 11,121 pairs; 0.95 was asked. On practice ground it had looked like 0.99, but that was an error in our own scoring.

**Limits.** One slab. A gap between the plies of one sheet looks like a gap between two sheets.

**For others.** Score a count by walking the line and counting crossings, not by counting the names of regions.

<a id="count-sheets-by-their-two-plies"></a>
### 2.42 Count sheets by their two plies along a line

*1 December 2026 · did not work · counted: once*

**Question.** Can whole sheets be counted along a line by their fibres, first along, then across?

**What we did.** A letter for the fibre direction was read at every depth. One change from along to across, inside one layer or over two, counted as one sheet.

**Result.** No. On pairs one turn apart on a public hand-traced sheet it was right in 0.16 of 119 cases (0.90 asked), on pairs of our own steps in 0.05 of 1,417 (0.85 asked). Mostly it read nothing.

**Limits.** Inner and middle turns.

**Later.** A later try with the fibre directions of whole runs is on the page turn-numbers; it fell short as well.

**For others.** Over thousands of lines the plies show. On a single line they don't.

<a id="two-traces-same-turn-number"></a>
### 2.43 Do two surface maps lead to the same turn?

*1 December 2026 · worked in part · counted: once*

**Question.** If the same papyrus is traced on two different surface maps, does it get the same turn number?

**What we did.** On three slabs of PHerc 0211 we compared the inner sheets traced on the public surface map (surface-m7) with those traced on a second one, wherever the two lie on the same papyrus. We also compared two chains of slabs, numbered upward and downward from one start.

**Result.** The numbers agree for 90.5 %, 84.0 % and 88.1 % of the pairs. The two chains of slabs had their zeros about 36 turns apart, so numbers can be compared inside one chain only.

**Limits.** Only the inner part of the roll, with an early numbering of ours. Agreement doesn't prove a number: both traces can slip together.

**For others.** Trace the same papyrus on two surface maps. Where the numbers differ, at least one is wrong.

<a id="marks-through-the-depth"></a>
### 2.44 Marks through the depth: every layer or every second?

*1 December 2026 · worked in part · counted: once*

**Question.** Going straight through the roll, does a reader mark neighbouring bright layers or only every second one?

**What we did.** At 42 spots outside the middle of PHerc 0211 we cut a thick stack of layers and read it at many depths with a public offshoot of Reader V3 (by broekzak). The rule was written down before: at least 60 % of the spots that can answer must show marks on neighbouring layers.

**Result.** 12 spots could answer: in 8 the marked layers follow each other (0.67 [0.39, 0.86]), in 2 a silent layer lies between. Marked layers lie 14.3 voxels apart and bright layers 14.4, which speaks for a turn in every bright layer.

**Limits.** Only 12 of 42 spots could answer, two stricter settings decided nothing, and farthest out the test can't tell. Read once on the Mac's graphics chip.

**Later.** Bright layers 8 to 9 voxels apart were later found to be mostly the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** A reader's marks through the depth can test a count of turns without any known truth.

<a id="read-a-gap-with-a-small-net"></a>
### 2.45 One turn or two in a gap, by a net

*1 December 2026 · worked in part · counted: once*

**Question.** Can a small net tell whether a gap between two traced sheets holds one turn or two?

**What we did.** The net sees the shape of the traces around the gap and a few lines of the scan. It learned from places where two surface maps confirm each other, and was tried on inner turns with known numbers that it had not learned from.

**Result.** Better than the width of the gap. Where the width can't decide, it ranked two turns above one with 0.90 (width alone 0.67) and was right in 0.85 of the gaps (always one turn: 0.76). Of the gaps it called surely one turn, 7 % held two.

**Limits.** The truth is our own careful turn numbering, inner turns only. Further out it was not shown to hold. Most of the gain came from the shape of the traces, not from the scan.

**For others.** Labels from two maps miss the sheets that both maps miss.

<a id="a-net-on-the-gap-between-two-layers"></a>
### 2.46 A net on the gap between two layers

*2 December 2026 · worked in part · counted: once*

**Question.** Can a stronger net on the scan find turns that the surface map misses?

**What we did.** The net reads the scan across the gap in small blocks and pools them along the sheet. It learned on six slabs. Told at length on the page turn-numbers.

**Result.** In part. With 0.02 false alarms it found 0.814, 0.749 and 0.892 of the missed turns in three slabs, but only 0.24 in two others together.

**Limits.** The truth is our own careful turn numbering, inner turns only. It did not make the numbering program surer.

Told at length on the page *turn-numbers*.

<a id="closed-laps-in-the-lower-and-upper-parts"></a>
### 2.47 Closed laps in the lower and upper parts

*2 December 2026 · did not work · counted: once*

**Question.** Are there enough closed laps in the lower and the upper part of the roll to begin a count there?

**What we did.** We searched all slabs of both parts for pieces that go once round and pass the strict check, near the centre. The rule to go on: five laps a slab in at least three slabs.

**Result.** No. The upper part had 7 in 6 slabs, at most 2 in one, the lower part 6 in 6, at most 1. So no count was begun there.

**Limits.** Laps wider than the search distance would be missed, and the core is crushed there.

<a id="the-teams-copy-model"></a>
### 2.48 Copy a sheet onto the next with the team's model

*2 December 2026 · did not work · counted: once*

**Question.** Can the Challenge team's learned copy model carry the count from one sheet to the next?

**What we did.** The model gets a piece of sheet and draws the next one outward from the scan. We started it on strips of known inner turns and let it make three steps, each from its own last copy.

**Result.** Not in our hands. After one step 0.654 of the points were right, no more than with a plain straight step. After three steps 0.207.

**Limits.** The truth is our own careful turn numbering, inner turns only. Our Mac could run it only on blocks much smaller than it was trained on, on a scan with voxels about twice as large. So our use may be the reason.

**For others.** Give a model the block size it was trained on. With the smallest blocks its answer was nonsense, with larger ones plausible, and it may change again.

<a id="count-the-map-on-short-rays"></a>
### 2.49 Count the surface map between two known sheets

*2 December 2026 · did not work · counted: once*

**Question.** How often is a careful count of the surface map between two known sheets exactly right?

**What we did.** Between pairs of known inner sheets we counted the layers of surface-m7 on a bundle of rays and heights and took the most common answer. It could abstain.

**Result.** In 0.828 of the answers; 0.90 was asked. 18 of 21 errors were one too few: the map does not show a sheet there on any ray of the bundle.

**Limits.** The truth is our own careful turn numbering, inner turns only. The setting was chosen on the same pairs.

**For others.** If the map misses a sheet it misses it on the whole bundle. More rays don't help.

<a id="do-miscounts-average-out-along-the-height"></a>
### 2.50 Do miscounts average out along the height?

*2 December 2026 · did not work · counted: first look*

**Question.** If one cut miscounts the layers between two sheets, do many cuts give the right number?

**What we did.** We followed two layers of the flat lower stack through the height of the slab and counted the layers of the surface map between them in every cut.

**Result.** No. The most common count appeared in only 0.19 to 0.23 of the cuts, and the counts ran from 10 to 31.

**Limits.** The two layers themselves may have been lost on the way.

**For others.** Where two layers merge in the map they stay merged for hundreds of cuts. More cuts don't vote the error away.

<a id="a-second-tool-on-a-hand-traced-sheet"></a>
### 2.51 Does a second tool close a hand-traced lap?

*2 December 2026 · worked in part · counted: once*

**Question.** If a program steps one sheet outward from a hand-traced sheet, does it land on that sheet's own next lap?

**What we did.** A public sheet of PHerc 0211 traced by hand runs past itself by about half a turn. Our peeling program stepped from its inner lap outward and from its outer lap inward, without seeing the other lap.

**Result.** Yes in 52 of 68 cuts, both ways, over 177 to 195 degrees, with at least 0.9 of the points within 4 voxels. At the thin ends of the sheet it failed.

**Limits.** One place of the roll and one lap. Neighbouring cuts are not independent.

**For others.** Two tools of different kinds that close the same lap are good evidence for that one place.

<a id="follow-the-sheet-and-never-count"></a>
### 2.52 Follow the sheet only, never count outward

*1 to 2 December 2026 · did not work · counted: once*

**Question.** If one only follows the sheet through space and never counts outward, does the turn number come out by itself?

**What we did.** We ignored the tracer's pieces, joined surface points that lie in one plane, and let the angle round the centre line add up along the sheet. No rule spoke of neighbours outward.

**Result.** No. All layers fell onto one turn, 0.07 right, and not one link was violated. Neighbouring sheets are joined by 8 to 25 small steps through places where they touch.

**Limits.** The truth is our own careful turn numbering, inner turns only. A rule that outer means later stopped the collapse but left the count free further out.

**For others.** In a crushed roll contacts are everywhere in space. A solve without any contradiction can be entirely wrong.

<a id="a-layer-that-appears-and-ends"></a>
### 2.53 Look for a layer that appears and ends

*2 December 2026 · did not work · counted: once*

**Question.** Does a missed turn show as a layer that appears between two others and ends?

**What we did.** Near each gap we looked for a traced sheet that lies between the two layers a little further on and stops before the gap. Told at length on the page turn-numbers.

**Result.** Too often it is something else. With 0.02 false alarms it found 0.06 of the places (0.70 asked). On practice ground 0.934 of its false alarms were one sheet split in two, which looks the same.

**Limits.** The truth is our own careful turn numbering, inner turns only.

**For others.** A split sheet and a missed turn change the count in opposite directions and look alike on the spot.

Told at length on the page *turn-numbers*.

<a id="one-plain-step-to-the-next-sheet"></a>
### 2.54 One plain step to the next sheet

*2 December 2026 · did not work · counted: once*

**Question.** Does a straight step along the sheet's normal land on the next sheet?

**What we did.** From many points of known inner turns we went straight outward and took the traced sheet whose distance fits the gap to the sheet before. No label was used for the choice.

**Result.** In 0.65 of the cases, in both slabs tried. 99 % of the errors skip a sheet, because the trace of the next one has a hole there.

**Limits.** The truth is our own careful turn numbering, inner turns only. Two slabs.

**For others.** A copy made from a surface map inherits the holes of the map.

<a id="order-the-sheets-of-a-flat-stack-in-space"></a>
### 2.55 Order the sheets of a flat stack in space

*2 December 2026 · did not work · counted: once*

**Question.** Can the order of the sheets on a flat side of the roll be solved from all cuts of a block at once?

**What we did.** Layers of the surface map were linked to sheets that may never cross themselves, and a solver ordered them. Two neighbouring blocks were solved apart and compared at their common border.

**Result.** No. Further out the two blocks agreed on 0.169 of the points, with 0.9 asked. The same cut even got other numbers when the solver saw a taller block (0.39 the same).

**Limits.** The lower stack of one tall slab.

**For others.** Solve the same place twice with different surroundings. If the numbers change, the solve is not finished.

<a id="peel-one-sheet-after-another"></a>
### 2.56 Peel one sheet after another

*1 to 2 December 2026 · did not work · counted: once*

**Question.** Starting from a known turn, how far out can one step from sheet to sheet along the surface map?

**What we did.** Along a known turn we unrolled a narrow band of the surface map and laid the next sheet as one smooth line through it, then the next from that one.

**Result.** Hardly one step. Over 32 cuts 0.83 of the points were right after one step, 0.65 after two and 0.50 after three. The first cut we had tried still had 0.96 after four steps, but it was a clean one.

**Limits.** The truth is our own careful turn numbering, inner turns only. The peel follows the surface map and misses the turns that the map misses.

**For others.** One good cut says little. Try many cuts before you believe a step.

<a id="predict-the-next-turn-from-the-spacing"></a>
### 2.57 Predict where the next turn lies from the spacing

*2 December 2026 · did not work · counted: once*

**Question.** Can the spacing of the known inner turns tell where the next ones lie?

**What we did.** From the last three gaps of known turns on a ray we predicted the place of the turns further out. Told on the page turn-numbers.

**Result.** For one turn mostly, then no longer: within half a turn in 82 % of the cases one turn out, in 56 % two out, in 25 % five out.

**Limits.** The truth is our own careful turn numbering, inner turns only.

Told at length on the page *turn-numbers*.

<a id="glued-seams-as-a-barcode"></a>
### 2.58 The glued seams of the roll as a barcode

*2 December 2026 · did not work · counted: once*

**Question.** A roll is glued from sheets. Do the seams show in the scan, so that their spacing could tie parts of the count together?

**What we did.** A seam is double papyrus at one place along the roll over its full height. On numbered inner turns we looked for three signs of that and asked that a seam found in the lower half show again in the upper.

**Result.** None did: 0 seams in 66 cm of sheet. The search itself works; it finds 80 to 95 % of the double layers we planted.

**Limits.** The truth is our own careful turn numbering, inner turns only. A seam that is fused or crushed would not show as double.

<a id="inner-end-of-the-roll-as-zero"></a>
### 2.59 The inner end of the roll as the zero

*2 December 2026 · did not work · counted: once*

**Question.** Can the innermost sheet serve as the zero of the count in other parts of the scroll?

**What we did.** In the middle part, where the inner turns are numbered, we looked cut by cut at which turn the innermost sheet ends.

**Result.** Only roughly. In 12 % of the best numbered cuts it ends a whole turn deeper, and over all numbered cuts the end wanders over 3.5 turns. Loose torn pieces lie in the hollow core.

**Limits.** The truth is our own careful turn numbering, inner turns only. Part of the wandering is missing numbers.

**For others.** Use the wall of the hollow core as a hint of plus or minus one turn, never as a zero.

<a id="length-of-a-turn-as-a-ruler"></a>
### 2.60 The length of a turn as a ruler

*2 December 2026 · not shown · counted: first look*

**Question.** Papyrus does not stretch. Does the length of a turn grow so evenly that it tells which turn it is?

**What we did.** On closed inner laps with known numbers we measured the length along the sheet and how much it grows from turn to turn at the same height.

**Result.** Not yet. The growth scatters by 0.40 with the better way of measuring and 0.80 with the coarse one; 0.2 was needed. Without known numbers no closed lap could be measured at all.

**Limits.** The truth is our own careful turn numbering, inner turns only. Few laps.

**For others.** The length is not misled by loose plies and air gaps, as every count is. But it needs a trace that goes round the folds first.

<a id="the-same-net-where-a-layer-was-never-traced"></a>
### 2.61 The same net where a layer was never traced

*2 December 2026 · did not work · counted: once*

**Question.** Does the net also find missed turns in gaps where the map shows a layer that nobody traced?

**What we did.** About half of the missed turns sit beside such untraced layers. We cut these gaps at the layers of the surface map and asked the unchanged net about each part.

**Result.** Narrowly not: 0.666 and 0.766 of the missed turns in two slabs, with 0.70 asked in both.

**Limits.** The truth is our own careful turn numbering, inner turns only.

<a id="the-teams-phase-field-as-witness"></a>
### 2.62 The team's phase field as a sign of missed turns

*2 December 2026 · did not work · counted: once*

**Question.** Does the Challenge team's phase field (Lasagna) show turns that the surface map misses?

**What we did.** The field gives a wave that should rise and fall once from sheet to sheet. We read the number of waves in each gap. Told at length on the page turn-numbers.

**Result.** Too rarely. No slab of 5 reached the 0.70 asked with 0.02 false alarms; the worst had 0.077.

**Limits.** The truth is our own careful turn numbering, inner turns only. We used the published field as it is, so our use may be the reason.

Told at length on the page *turn-numbers*.

<a id="the-teams-spiral-fitter-with-our-numbers"></a>
### 2.63 The team's spiral fitter with our numbers

*2 December 2026 · did not work · counted: once*

**Question.** Does the Challenge team's spiral fitter carry our certain inner numbers to slabs without numbers?

**What we did.** The fitter got the traced pieces of the tracer as patches and our certain numbers on two slabs. Other slabs were left out as the check. Told at length on the page turn-numbers.

**Result.** No. At best 0.81 and 0.78 of the points in two left-out slabs were right. Within 6 voxels of a numbered patch 0.94 to 0.97 were right, beyond 50 voxels 0.05 to 0.07.

**Limits.** The truth is our own careful turn numbering, inner turns only. We had none of the hand-checked patches through the folds that the team's recipe uses, and made shorter runs, on the Mac's graphics chip. So our use may be the reason.

**For others.** The fit is right where it is pinned. It does not carry a count.

Told at length on the page *turn-numbers*.

<a id="the-teams-winding-model"></a>
### 2.64 The team's winding model as a sign of missed turns

*2 December 2026 · worked in part · counted: once*

**Question.** Can the Challenge team's winding model see turns that the surface map misses?

**What we did.** The model reads the scan along a line and says how many turns lie between two points. We used it as it is, then trained it for less than an hour on certain inner turns of five slabs.

**Result.** Only on inner turns. Further out it broke down: 20 to 23 % and then 33 to 34 % of single steps raised an alarm. As it is it found 0.12 of the missed turns with 0.02 false alarms. After the training it found 0.965, 0.702 and 0.951 in three inner parts (0.70 asked).

**Limits.** The truth is our own careful turn numbering, inner turns only. On two other slabs, higher up, it stayed far below the bar. Run on the Mac's graphics chip.

**For others.** Before you use a model further out, count its alarms on steps that are surely single.

<a id="two-nets-for-a-turn-the-map-misses"></a>
### 2.65 Two small nets for turns the map misses

*2 December 2026 · did not work · counted: once*

**Question.** Can a small net on the scan see that a narrow gap holds two turns although the surface map shows one?

**What we did.** Two nets of different design, one with a narrow view across the gap, one with a wider view along the sheet, learned on six slabs with known inner numbers and were tried once on two others.

**Result.** Not well enough. With 0.02 false alarms they found 0.17 and 0.229 of the missed turns; 0.90 was asked.

**Limits.** The truth is our own careful turn numbering, inner turns only. Those numbers were shaky in just these two slabs.

**For others.** Averaging over neighbours does not help: the errors sit together in the same squeezed regions.

<a id="which-gap-between-two-known-sheets-hides-a-turn"></a>
### 2.66 Which gap between two known sheets hides a turn?

*2 December 2026 · did not work · counted: once*

**Question.** If the map counts one turn too few between two known sheets, can the net say in which gap it is missing?

**What we did.** Between two known sheets the total is fixed. If the count was one short, the turn went to the gap the net thought likeliest. Told at length on the page turn-numbers.

**Result.** Not surely enough: 92.19 and 96.15 % right in two of four slabs, with 99.5 % asked. Where nothing was missing all 575 steps were right; every error came from placing a missing turn.

**Limits.** The truth is our own careful turn numbering, inner turns only. The net sees only about half of the gaps where a turn is missing.

**For others.** Counting between two known sheets is safe if the sum fits. Guessing where the missing turn lies is not.

Told at length on the page *turn-numbers*.

<a id="a-dark-valley-means-the-next-turn"></a>
### 2.67 A dark valley in the scan means the next turn

*3 December 2026 · worked in part · counted: once*

**Question.** Does the brightness between two traced layers show whether they are two turns or one sheet?

**What we did.** A second program, written without a look at the first, answered the same question for PHerc 0211 mainly from the scan. It says next turn if a dark valley runs between two pieces on most rays they share and their distance is normal. Same sheet had to come from the shape of a single piece. It was fixed first; a separate checker scored one run on test places.

**Result.** Next turn held: 1 wrong answer in 5,305 (99.98 %). Same sheet did not: 97.95 % of 1,509, and 28 of the 31 mistakes were really the next turn, so the test as a whole was missed. On practice places, where the distance was right but no valley could be seen, next turn was right in only 61.2 %.

**Limits.** Further out it seldom answers, and there its answers can hardly be judged.

**For others.** A dark valley along a whole pair of pieces is a strong sign of two turns; no valley says nothing, because turns that touch show none.

<a id="count-in-from-the-outside"></a>
### 2.68 Counting inward from the outside of the roll

*3 December 2026 · did not work · counted: first look*

**Question.** Can the outermost sheet serve as a second fixed point for the turn numbers?

**What we did.** If the outer surface were one sheet all round, the number of turns from the centre to the outside would be the same along a whole side of the roll. In PHerc 0211 we counted it on rays from sheets with known numbers to the outer surface. Then we numbered sheets from the outside in and compared.

**Result.** The total is not one number: along the height it spreads over 7-11 turns. Neighbouring rays that end on the same outer piece give different totals in about 80 % of cases. With the best total 290 of 3021 checked sheets got a wrong number (9.6 %), where none was allowed.

**Limits.** One scroll whose outer layers are loose, torn and pressed into the corners.

**For others.** The outside of a damaged roll is no fixed point: different turns end there at different places.

<a id="count-turns-along-many-rays"></a>
### 2.69 Counting the turns between two sheets along many rays

*3 December 2026 · worked · counted: once*

**Question.** Can the turns between two known sheets be counted from the lines of the public surface map?

**What we did.** One ray often misses a turn, because the map draws two touching sheets as one line. So in PHerc 0211 we counted the lines of the public surface map (surface-m7) on several hundred rays between the same two sheets and took the largest count that at least a fifth of them hold. Rule and goal were written down first, and a separate checker scored one run on test places.

**Result.** It answered 81 of 92 questions (88.0 %). Of these 73 were exact (90.1 %, where 90 % was asked), and all 81 were at most 1 off. Where a loose extra layer lay between the sheets, only 6 of 12 were exact.

**Limits.** Only near the centre and only just over the goal.

**For others.** Count on many rays between the same two sheets and take a high count, not the average: the map loses layers more often than it invents them.

<a id="count-on-a-second-surface-map"></a>
### 2.70 Counting turns on a second surface map

*3 December 2026 · did not work · counted: once*

**Question.** Does a second, separately made surface map confirm the number of sheets between two pieces?

**What we did.** All our checks on PHerc 0211 read the same public surface map, so its mistakes slip past all of them. We ran HerculeX (Adam Betka's public tracer) on a second surface map as well, also in slabs where that was still missing, and counted the layers between known pairs there. Program and settings were fixed before the first look.

**Result.** Where the slabs had been traced before, 2 of 22 counts were wrong (9 %), in the newly traced slabs 5 of 40 (12.5 %). All 7 mistakes were counts that came out too high. In some of the new slabs the second map was so sparse that no pair could be counted (0 pairs).

**Limits.** The counts were held against our own step counts, not against an outside key.

**For others.** A second map helps only if it doesn't draw the two fibre layers of a sheet as two sheets.

<a id="same-sheet-or-next-turn"></a>
### 2.71 Same sheet or next turn: a rule for each pair

*3 December 2026 · worked in part · counted: once*

**Question.** Can a program say for two neighbouring traced layers whether they are one sheet or two turns?

**What we did.** Our traces of PHerc 0211 show more layers than turns, because a sheet is often traced twice. A rule from the shape of the pieces, their distance, a dark valley in the scan, the surface map and the neighbouring rays answers same sheet, next turn, or nothing. It was fixed first; a separate checker scored one run on test places.

**Result.** It missed its goal by number, not by mistakes: only 233 answers said same sheet, where 300 were asked for, and all 233 were right. Of 6,079 answers in all 99.507 % were right, for next turn 99.49 % of 5,846. On practice places it answered only 5.7 % of the pairs.

**Limits.** Nearly all pairs that can be judged lie near the centre.

**For others.** The only sure sign of one sheet was a piece that folds back on itself with a short way along its surface; touching, closeness and a missing gap were not enough.

<a id="one-to-three-sheets-outward"></a>
### 2.72 Short steps outward from a known sheet, with three checks

*3 December 2026 · worked · counted: once*

**Question.** Can the next one to three sheets outward from a known sheet be numbered without a mistake?

**What we did.** From a sheet of PHerc 0211 with a known number we went outward sheet by sheet. A step counted only if every ray over a wide angle met the same piece at the same place in the order, if the spacing was normal, and if a neighbouring slab said the same. Rule and goal, not one wrong step, were written down first; a separate checker scored one run on test places.

**Result.** All 91 steps that could be judged were right: 67 one sheet out, 19 two and 5 three sheets out. But it seldom answers: 95 steps from 141 starts in the test, and 77 of 1,125 possible steps (6.8 %) on practice places.

**Limits.** The starts lay where the layers are intact; loose places are skipped on purpose.

**For others.** Let the program keep silent: with three checks that must all hold it answered rarely, but not wrongly.

<a id="the-same-count-further-out"></a>
### 2.73 The same count of turns further out

*3 December 2026 · did not work · counted: first look*

**Question.** Does counting along many rays still work in the next sheets outward?

**What we did.** We used the counter that had passed near the centre of PHerc 0211 for sheets further out, and then looked at every wrong count on practice places with known numbers.

**Result.** On one side only 19 of 46 counts were exact; 18 were 1 too high and 9 were 2 too high. On the other side 24 of 32 counts ran 1 too high. Most extra lines belong to large pieces that the tracer had found but nobody had numbered.

**Limits.** Whether an extra layer is a loose fibre layer or a skipped turn was not settled.

**For others.** Before you trust a count, look for large pieces without a number between the two sheets; each one shifts every count that crosses it.

<a id="same-count-on-both-sides"></a>
### 2.74 The same count on both sides of the roll

*3 December 2026 · worked · counted: once*

**Question.** Is a count of turns right when both sides of the flattened roll give the same number?

**What we did.** A flattened roll has two long sides, and the number of turns between two sheets must be the same on both. We counted on each side of PHerc 0211 on its own and accepted only equal counts. We added false questions that were one turn off. Rule and goals were fixed first, and a separate checker scored one run on test places.

**Result.** Both sides answered at 103 of 129 places and agreed at 90 of them, and all 90 counts were exact. Of 185 false questions 14 were accepted (7.6 %, where 10 % was the most allowed). One side alone was exact in 95 and 93 %.

**Limits.** Only near the centre, and both counts read the same surface map, so a fault in the map can sit in both.

**For others.** Two counts over different papyrus are worth far more than one count with more rays.

<a id="what-spoils-a-count-further-out"></a>
### 2.75 What spoils a count of turns further out

*3 December 2026 · worked in part · counted: first look*

**Question.** Which fault of our traced layers is the most frequent toward the outside of the roll?

**What we did.** Along many rays through PHerc 0211 we took each pair of neighbouring layers traced with HerculeX (Adam Betka's public tracer) and sorted the step between them: clean, too narrow, a layer skipped, or a hole. A normal turn was taken from places with known numbers.

**Result.** Clean steps fall slowly outward: 50 % near known ground, then 49, 46 and 43 %. In the next turns outward the most frequent fault is not the hole (4.8 %) but two layers that lie too close together (31 %). Holes become frequent only in the outermost turns (12.7 %).

**Limits.** Geometry alone can't tell a loose fibre layer from a real turn. The normal width of a turn was measured further in and only assumed outside.

**For others.** Pair the double layers before you look for a way over the holes; near known ground that mends far more steps.

<a id="agreement-of-three-recuts"></a>
### 2.76 Agreement of three re-cuts of the same trace

*4 December 2026 · did not work · counted: once*

**Question.** Is a turn number right if it stays the same when the trace is cut into pieces in other ways?

**What we did.** The same traced surface of PHerc 0211 can be cut into pieces in several ways. We numbered three cuts, kept only what all of them agree on, left out sectors with a quarrel, and compared the result with the neighbouring slab. The rule was fixed first; a separate checker scored two blocks.

**Result.** It failed. One block was 99.965 % right, the other only 64.1 %, although 19 doubtful sectors had been left out and the rest agreed in all three. The comparison with the neighbouring slab did raise the alarm (0.663 and 0.593 agreement).

**Limits.** Two blocks that share their slabs.

**For others.** Agreement of variants of one method is no proof; a comparison with a slab that was solved separately is.

<a id="count-carried-three-slabs-up"></a>
### 2.77 Carrying sure numbers three slabs further up

*4 December 2026 · not shown · counted: once*

**Question.** Can the sure turn numbers be handed on to three more slabs?

**What we did.** An unchanged program of ours hands the number from slab to slab where the same surface lies in both. It ran once.

**Result.** The numbers died out: 15,618 points in the first slab, 4,626 in the second, 2,821 in the third. All 1,543 points that could be compared agreed, but only 176 test pairs were left where 200 were needed. Nothing of it was used.

**Limits.** One run on one scroll. The numbers come from our notes of those days.

<a id="a-looser-climb-in-rounds"></a>
### 2.78 Climbing outward in rounds with looser rules

*4 December 2026 · worked in part · counted: first look*

**Question.** How far outward do turn numbers get if a majority of solves is enough and each round builds on the last?

**What we did.** On practice slabs of PHerc 0211 we let the numbering climb outward in rounds; what one round accepted was sure ground for the next. We compared several rules: all solves must agree, two thirds are enough, or a tie to the neighbouring slab counts as well.

**Result.** The best looser rule reached 29.0 % of the traced surface in the next turns, 11.2 % in those after and 3.4 % beyond, with 33 of 80,334 judged points wrong. Mistakes don't stay small by themselves: a wrong run becomes sure ground for the next round. In one version 61 of 82 mistakes began near one of the two folds.

**Limits.** Practice slabs only; later forms of these rules were tested on few places, which is not told here.

**For others.** Count the mistakes round by round: over the first rounds the share of right numbers fell each time.

<a id="closed-loops-as-proof"></a>
### 2.79 Closed loops as a proof of the turn number

*4 December 2026 · did not work · counted: first look*

**Question.** Is a count right if every closed loop of links between pieces adds up?

**What we did.** We tied small cells of traced surface in PHerc 0211 together by three kinds of links: contact, the same sheet in the next slab, and the step to the next sheet. A link was kept only if nearly all closed loops through it add up; otherwise the group was cut there. The program was tuned on some slabs and tried on others.

**Result.** It didn't reach its goals, so we made no test. On the slabs it was tuned on, the cut raised the share of right numbers from 97 to 99.9 % and lowered the numbered share from 86 to 27 %. On the other slabs it was 99.49 % right with whole pieces wrong, and on all slabs together 98.60 %.

**Limits.** Practice slabs only; in the outer turns hardly anything can be judged.

**For others.** A loop that closes is no proof: wrong links come in bundles that agree with each other, and most loops are small.

<a id="fibre-direction-across-a-sheet"></a>
### 2.80 Counting sheets by the direction of their fibres

*4 December 2026 · did not work · counted: once*

**Question.** Can sheets be counted by the change of fibre direction from one face of a sheet to the other?

**What we did.** In ten small blocks of the scan of PHerc 0211 we measured the fibre direction layer by layer, straight through traced sheets.

**Result.** No. Fibres can be seen along a sheet, but its two faces do not differ: 0.29-0.45 of the pairs cross by more than 60 degrees, and 0.33 is guessing. One face is about 4-5 voxels thick, and the scan blurs over about 2.

**Limits.** Ten blocks in one part of one scroll, at one voxel size.

**For others.** At this scan the fibre direction can be read along a sheet, not across it.

<a id="only-next-to-sure-ground"></a>
### 2.81 Keeping only runs that touch a sure sheet

*4 December 2026 · worked in part · counted: once*

**Question.** Does a direct tie to sure sheets stop the mistakes that all solves share?

**What we did.** To the agreement of several solves on PHerc 0211 we added one rule: a run of numbered surface is kept only if several of its points have a sure sheet as direct neighbour and the number fits. The rule was fixed before the test, and a separate checker scored it.

**Result.** No mistake was found: 15,353 of 15,353 points in the test, then 218,722 of 218,722 and 39,700 of 39,700 when the climb was repeated on ground with known numbers. The price is reach. In several rounds on practice places it numbered 13.1 % of the traced surface in the next turns outward, 1.6 % in those after and 0.01 % beyond.

**Limits.** Only the turns just outside the sure ones could be judged.

**For others.** Ask each run for its own tie to sure ground, not each piece: a long piece can be tied at one end and wrong at the other.

<a id="number-a-block-from-nothing"></a>
### 2.82 Numbering a block of slabs without any known number

*4 December 2026 · worked in part · counted: once*

**Question.** Can a program number the inner turns of a block of slabs from the traced shapes alone?

**What we did.** The program starts in one slab of PHerc 0211 near the centre. It ties pieces together where they touch, takes the next sheet outward as the next turn, leaves out everything doubtful, and carries the numbers into the neighbouring slabs. It never sees a known number, so one unknown shift for the whole block stays open. Goals were fixed first; a separate checker scored it.

**Result.** In the test block 99.970 % of the judged points were right apart from the common shift, in a second block 100 % of 22,644. On a practice block it was 99.889 % of 349,839. It reaches only the inner turns.

**Limits.** An earlier version had been scored on the same test block, and at the ends of the scroll the program put whole sectors one turn off.

**Later.** The second block was judged against numbers that were taken back on 15 December.

**For others.** Start where the roll is least crushed and let the program stay silent elsewhere.

<a id="whole-piece-takes-its-number"></a>
### 2.83 One sure spot gives a whole piece its number

*4 December 2026 · did not work · counted: once*

**Question.** May a whole traced piece take its turn number from the part of it that we already know?

**What we did.** Where at least 50 points of a piece had a sure number and nearly all of them agreed, the whole piece got that number. We did this slab by slab and compared with our own careful numbering.

**Result.** One slab further 99.32 % were right (716 wrong of 104,757), two slabs further 90.8 %. Stricter versions were wrong too, at the latest from the second slab on, and the program's own check found nothing wrong in these two slabs.

**Limits.** Practice places in one part of one scroll.

**For others.** A check on points the program already knows cannot show that the rest of the piece lies on the next sheet.

<a id="several-solves-that-agree"></a>
### 2.84 Several solves that agree on the outer turns

*4 December 2026 · did not work · counted: once*

**Question.** Are turn numbers further out right if several separate solves agree on them?

**What we did.** In PHerc 0211 we solved for the numbers outside the sure inner turns. One solve gave other numbers when other slabs were taken along. So we solved several choices of slabs and kept a number only if all solves that cover it agree and a check among neighbours passes. A separate checker scored it.

**Result.** The test was missed: 193,046 of 193,212 points were right, but two whole pieces lay one turn too low. On practice places 70,675 of 70,688 had been right. Two single solves had agreed on only 62-63 % just outside the sure turns and on 16-27 % further out.

**Limits.** Beyond the next few turns hardly any number can be judged.

**For others.** Several solves can share one mistake, because a whole neighbourhood moves together; only contact with sure ground shows it.

<a id="the-answer-that-stays-the-same"></a>
### 2.85 The answer that stays the same over many settings

*4 December 2026 · did not work · counted: once*

**Question.** Is a turn number right if it doesn't change while the start zone is turned all the way round?

**What we did.** The numbering program for PHerc 0211 needs a zone to start from. We turned that zone round the roll in small steps, solved each time, and accepted a slab only if the numbers stayed the same over a wide range of angles. The rule and the goals were fixed before the test, and a separate checker scored it.

**Result.** The test was missed. One slab gave the same numbers over 300 degrees and was only 90.94 % right, with 5 wrong pieces. On practice slabs 99.931 % of 711,658 points had been right, but the widest range of one slab had been only 55.8 % right there too.

**Limits.** Few slabs passed the rule at all, so the test rests on two of them.

**For others.** An answer that doesn't move when the settings move is stable, not right.

<a id="the-same-program-at-the-scroll-ends"></a>
### 2.86 The numbering program at both ends of the scroll

*4 December 2026 · not shown · counted: first look*

**Question.** How much does the program that numbers a block from nothing reach near the two ends of the scroll?

**What we did.** We ran the unchanged program once on one block near the lower end and one near the upper end of PHerc 0211. As the flattened shape is turned there, we ran it once more with its zones turned along. No known numbers exist there, so only the amount was counted.

**Result.** In the slab where it starts it numbered 23.6 % of the traced inner points of the lower block and 9.6 % of the upper one. With turned zones it was 27.9 and 10.3 %. Whether the numbers are right was not shown.

**Limits.** Two blocks, one start slab in each, and no answer to hold them against.

**Later.** The same day separate solves of such blocks contradicted each other in whole sectors.

**For others.** Turn angle rules with the scroll before you use them at another height.

<a id="the-tracers-own-numbers-as-anchors"></a>
### 2.87 The tracer's own turn numbers as further anchors

*4 December 2026 · worked in part · counted: first look*

**Question.** Can the turn numbers that HerculeX writes be used after a check, and do they help further out?

**What we did.** HerculeX (Adam Betka's public tracer) writes a turn number beside each point. Inside one piece it agrees with ours up to one fixed shift. In PHerc 0211 we took that shift from sure points and left out pieces near the folds and those that a neighbouring slab doesn't confirm.

**Result.** Further out it gained nothing: the numbered share was .0695 without the extra anchors and .0692 with them. Near the centre it rose from .393 to .563 on the first practice block, at 99.953, 99.950 and 99.955 % right on the three.

**Limits.** Practice blocks only; the rule was chosen among many on the same blocks, and the test was put off and not made.

**For others.** More anchors near the centre don't carry a count outward; there it is the sureness of each step that is missing.

<a id="two-starts-two-answers"></a>
### 2.88 Two separate starts give two different counts

*4 December 2026 · did not work · counted: once*

**Question.** Can the ends of the scroll be numbered block by block and then joined?

**What we did.** We numbered several blocks near both ends of PHerc 0211 with the program that had passed in the middle part, and tried to join them. Where a joint was refused, a further block was solved across it from another start.

**Result.** It failed: every direct joint was refused. Two separate solves of the same papyrus gave different numbers on 44 % of what they share. The differences are whole sectors of the roll, exactly one turn off, across 5-17 pieces, while a check inside one block had found 0 bad steps in 1,005.

**Limits.** No known numbers exist there, so which of two solves is right stays open.

**For others.** Solve the same stretch from two different starts and compare; a block that looks sound by itself can hold a whole sector one turn off.

<a id="a-guard-for-the-wider-start"></a>
### 2.89 Which joints go wrong when the count reaches further out?

*4 December 2026 · did not work · counted: first look*

**Question.** Can a simple rule stop the wrong joints when the start region is widened outward?

**What we did.** Our program that numbers a block of PHerc 0211 from nothing failed on some practice blocks when it was allowed to reach further out. We listed every joint of a group of pieces to the core, looked which ones were wrong, and tried several rules to refuse them.

**Result.** Wrong joints are rare, 2.0 % of 2,595, and in 47 of 52 cases just one turn off (1). No rule parts them from the right ones: those that stop most of the wrong mass cost 10-35 % of the right one. Whether a block fails depends on the order of joining.

**Limits.** Practice blocks only, several of them used more than once.

**For others.** If a result changes with the order of joining, solve in several orders and keep only what stays the same.

<a id="small-net-counts-one-step"></a>
### 2.90 A small net that counts the step between two sheets

*5 December 2026 · did not work · counted: once*

**Question.** Can a net tell from the scan whether two neighbouring surfaces are one turn apart or more?

**What we did.** We taught a small net on pairs of surfaces with a known step and asked it on a slab kept for choosing settings. The plain count by the public surface map was the yardstick.

**Result.** The net was right on 91.7 % of the pairs, the plain count on 95.0 %. Where the two differ, the net was right on only 41 %, and 70 % had been asked for. A second, heavier lesson was broken off.

**Limits.** One slab, and it was the one for choosing settings. The files of this test are gone; the numbers come from our notes of those days.

**For others.** A net taught with numbers that mostly follow the surface map learns the count of that map once more.

<a id="spiral-fitter-beyond-the-core"></a>
### 2.91 A spiral fitted to the whole roll

*5 December 2026 · did not work · counted: once*

**Question.** Does the Challenge team's spiral fitter hold the count just outside known ground?

**What we did.** We tied it to sure numbers in the core and asked it for the ring outside.

**Result.** Not in our use: 31.9 % right on the flat sides and 45.6 % at the bends, where 99.5 % had been asked for.

**Limits.** We had none of the hand-checked patches that the team's recipe uses, so our use may be the reason.

Told at length on the page *turn-numbers*.

<a id="centre-line-back-into-the-core"></a>
### 2.92 Bringing the centre line back into a crushed core

*5 December 2026 · did not work · counted: once*

**Question.** Can a program bring the centre line back into the core where it has left it?

**What we did.** Two trackers followed the core through the scan of PHerc 0211, one from below and one from above. They had to meet.

**Result.** No. They ended 159 voxels apart, and 150 had been allowed. They do suggest that our centre line runs beside the core there, about 100 voxels off.

**Limits.** One stretch of one scroll. Where the core changes its shape a tracker can slip as well.

**For others.** Where a roll is pressed flat, its core is a slit, and one line through it is a choice.

<a id="lasagna-as-second-counter"></a>
### 2.93 The team's Lasagna map as a second layer counter

*5 December 2026 · worked in part · counted: once*

**Question.** Does the Challenge team's public Lasagna map count the turns between two points as well as the surface map does?

**What we did.** On 48,590 pairs of points with known numbers we counted the turns between them in three ways: by the surface map, by the density in the Lasagna map, and by the peaks in it.

**Result.** Surface map 94.1 % right, density 86.7 %, peaks 59.4 %. Where surface map and density agree, 98.9 % are right. Where a traced piece slips to the next sheet, Lasagna shows two layers at 29 % of the places, against 9 % at random ones.

**Limits.** We read the coarse public maps along straight lines, with a scale of our own; that may be the reason for the gap. The numbers come from our notes of those days.

**For others.** It misses most touching sheets at the same places as the surface map, so it is only part of a second witness.

<a id="chain-that-stops-itself"></a>
### 2.94 A chain that stops when its evidence gets thin

*4 to 6 December 2026 · worked in part · counted: once*

**Question.** Can the count be carried up and down the roll in half steps, with a stop when too little evidence is left?

**What we did.** Each slab got its numbers in two ways, from the slab half a step away and from the one a whole step away. Where the two differed, the piece was dropped. The chain had to end itself when fewer than 200 test pairs were left.

**Result.** On known ground it ended itself after 15, 16 and 19 good steps, on new ground after 7. In all four runs the two ways differed on a single piece, so this safeguard caught next to nothing.

**Limits.** Held against our careful numbering once each, the first form met every goal for 9 half steps, then one small patch was a turn off; the second form for 7. The numbers come from our notes of those days.

**For others.** Two ways that start from the same numbers and the same traced pieces make the same mistake together.

<a id="climb-one-slab-up"></a>
### 2.95 Climbing up with two tracing tools as witnesses

*5 to 6 December 2026 · worked in part · counted: once*

**Question.** Can the count climb into the next slabs if two tracing tools must give the same number?

**What we did.** VC3D's grower and a sheet tracer of the Challenge team started on sheets with sure numbers. A new number counted only if both gave it. Known points were left out for the check, and chains of traced pieces served as a third witness.

**Result.** 15,818 of 15,824 known points came out right, and all 14,539 in a second check. The third witness agreed in all 21 chains, but that was too few, so the new numbers stayed candidates.

**Limits.** An earlier round gave nothing, because a filter did not know the new slabs. The numbers come from our notes of those days.

**Later.** The new numbers were taken into our careful numbering on 6 December and taken back on 15 December.

<a id="two-bands-in-every-turn"></a>
### 2.96 Does every turn show two fibre bands?

*6 December 2026 · did not work · counted: once*

**Question.** Does each turn show one band with fibres along the sheet and one with fibres across it?

**What we did.** On 3,972 lines over exactly one turn we looked for bright bands and for the fibre direction in each, as the Challenge team's public fibre net reports it.

**Result.** Not as a rule. 45 % of the turns show two bright bands. Of 314 turns with two clear bands only 25.5 % have the two directions.

**Limits.** One block of one scroll, read once on the Mac's graphics chip, which sometimes spoils answers. The single turns were picked with our own careful numbering. The files of this test are gone; the numbers come from our notes of those days.

<a id="touch-net-drives-the-count"></a>
### 2.97 First try to count outward with the net

*6 December 2026 · did not work · counted: once*

**Question.** Does the net for touching sheets push the count further out without mistakes?

**What we did.** An older version of the net decided links at the edge of the sure ground in five slabs. The bar was set before: no slab with more than 1 % wrong.

**Result.** It gained ground, with 9,120 right points on the flat sides instead of 6,155. But in one slab 125 of 4,593 points were wrong (2.72 %), so it failed. The wrong links were ones the net was sure of (0.997 and more).

**Limits.** These were practice slabs, and a later version is told on the page turn-numbers.

**For others.** One sure answer of a net must not be the only support of a number.

<a id="grow-only-with-two-witnesses"></a>
### 2.98 Let the count grow only where two signs agree

*5 to 6 December 2026 · worked in part · counted: once*

**Question.** How far out does the count get if every new piece needs two different witnesses?

**What we did.** From the sure core outward a piece got its number only if two kinds of links, through different pieces, gave the same one. We tried 16 such rules on five slabs, and the strict ones again on 49.

**Result.** The strict rule stays right and soon stands still: 99.91 % right, but ring by ring outward it reaches 46, 18, 7.5 and 2.2 % of the pieces. Every rule that got further was 50-86 % right a few links out.

**Limits.** The ring that was scored had also been used for tuning, so these shares are on the kind side. The numbers come from our notes of those days.

**For others.** Two witnesses that come from the same tracing are one witness.

<a id="lowest-part-with-its-own-start"></a>
### 2.99 Numbering the lowest part from a start of its own

*5 to 6 December 2026 · not shown · counted: once*

**Question.** Can the lowest part of the roll get sure numbers of its own, with two tracing tools as witnesses?

**What we did.** Two slabs got starting sheets with numbers of their own. VC3D's grower and a sheet tracer of the Challenge team grew from there, and a number counted only if both tools gave it. The two slabs had to meet and agree.

**Result.** Not shown. In the last round all 1,511 points that could be checked were right, where 2,000 were needed, and 4 chains between the two slabs agreed, where 6 were needed.

**Limits.** We ran the tools with settings of our own.

<a id="top-part-from-two-slabs"></a>
### 2.100 Two slabs of the top part as each other's check

*5 to 6 December 2026 · worked in part · counted: once*

**Question.** Can two slabs of the top part confirm each other's turn numbers?

**What we did.** Both slabs got starting sheets of their own, and two tracing tools carried the numbers on. Where the slabs overlap, the step between their numbers had to be the one written down before.

**Result.** In the first round one of the slabs got no number at all. In the second the two shared 11 pairs, all with the expected step, but 2,000 were needed. In the third round all 4,939 known points were right and all 8 chains gave the expected step, but one bar for the shape was missed: 2.33 % of the points ran along the fold, 2.15 % were allowed.

**Limits.** The numbers come from our notes of those days.

<a id="a-net-that-counts-along-a-ray"></a>
### 2.101 A net that counts sheets along a ray

*7 December 2026 · stopped · counted: once*

**Question.** Is there enough known ground to teach a net to count sheets along a ray?

**What we did.** A net was to look at the scan along a ray and say how many sheets lie between two points. Before training we counted the outer pieces of PHerc 0211 from which enough rays meet known ground.

**Result.** 1,326 pieces had enough such rays, where 10,000 were needed. Known ground ends about halfway out to the typical outer piece. We stopped before any training.

**Limits.** The net itself was never built, so this says nothing about it.

**For others.** Count the lessons before you build the net.

<a id="all-links-at-once-or-step-by-step"></a>
### 2.102 All links at once or step by step

*7 December 2026 · did not work · counted: once*

**Question.** Is it better to solve all turn numbers at once, or to carry them step by step from known ground?

**What we did.** We numbered traced pieces of PHerc 0211 from the same links in two ways: outward step by step by majority, and all at once with a solver that looks for the least contradiction. Pieces with a careful turn number had been left out of the start and served as the test.

**Result.** One step from known ground one version of the solver was right on 97.73 %, step by step on 99.5 %; two steps out it was 92.27 against 94.3 %. At steps three and four it was ahead, 81.25 against 67.3 % on 52 pieces, but the main version was not. None reached our bar of 96.31 % at the second step.

**Limits.** Few pieces beyond the second step.

<a id="ladders-to-the-last-wrap"></a>
### 2.103 Checking outer turn numbers by ladders to the last wrap

*7 December 2026 · did not work · counted: once*

**Question.** Can steps from sheet to sheet out to the last wrap check an outer turn number?

**What we did.** If a ladder of steps to the next sheet joins a numbered piece to the outermost wrap, the count must come out right at its end. Before any test we counted how many such ladders PHerc 0211 offers.

**Result.** There were 913 ladders where 2,000 were needed, spread over several directions. With same-sheet links as extra rungs there were 2,887, but only 1,318 lay in directions with enough of them. Our net "same sheet or not?" added little: 190 of its 6,180 sure answers were steps to the next sheet.

**Limits.** Only the number of ladders was counted, so nothing is said about right or wrong.

<a id="counting-from-the-outside-in"></a>
### 2.104 Counting turns from the outer wrap inward

*7 December 2026 · did not work · counted: once*

**Question.** Can turns be counted from the outer wrap inward along straight rays?

**What we did.** On the flat sides of PHerc 0211 we counted the sheets along rays from a middle distance out to the last wrap, on the raw scan and on the public surface map (surface-m7). Neighbouring rays cross the same sheets, so their counts should be equal.

**Result.** Rays 0.25 degrees apart gave the same count in only 29 to 37 % of the cases, rays a little higher or lower in 12 to 27 %. The count would need 99.5 %. A clean outer edge was found on about 25 % of the rays.

**Limits.** Measured at four heights of one scroll.

**For others.** Ask first whether neighbouring rays agree with each other: that needs no known number.

<a id="a-ray-from-every-point"></a>
### 2.105 Denser rays give more steps, and more wrong ones

*7 December 2026 · worked in part · counted: once*

**Question.** Do denser rays give enough steps between neighbouring sheets, and are these steps good?

**What we did.** Our steps to the next sheet came from rays cast at a few of the traced points of PHerc 0211. We cast them from every point and tested the steps with small closed loops, which must add up to zero.

**Result.** The ladders to the last wrap rose from 2,687 to 7,557, which was enough. But on one side 3.88 % of the loops failed, against 2.06 % before. Good filters brought the error down to 0.58 % at best where enough ladders stayed; we could bear at most 0.25 %.

**Limits.** Loops miss errors that agree with each other, so the true share of wrong steps is higher.

**For others.** More steps are no gain if each step is less sure: the errors add up along a ladder.

<a id="public-line-tracks-round-the-roll"></a>
### 2.106 Do public line tracks go round the roll?

*7 December 2026 · did not work · counted: once*

**Question.** Do public line tracks run far enough round the roll to count turns with them?

**What we did.** Public line tracks of PHerc 0211 follow single sheets in flat cuts through the roll. On 60 cuts we measured how many of them, end to end, it takes to go round once.

**Result.** It takes 26.3 tracks in the middle zone and 44.3 further out, where 17 would have been good enough. In these zones no single track went once round; the longest made 0.79 of a turn.

**Limits.** Part of the height was not measured. The tracks were not made for counting turns; our use may be the reason.

**For others.** Each joint between two tracks can be wrong, so the number of joints in a turn decides, not the total length.

<a id="gaps-between-layers-as-a-barcode"></a>
### 2.107 Layer gaps as a barcode along the height

*7 December 2026 · did not work · counted: once*

**Question.** Can the pattern of gaps between layers show further up which layer is which?

**What we did.** In four slabs of PHerc 0211 we compared the row of gaps at two heights, along traced pieces that run through both.

**Result.** Only very close by, and weakly. 16 planes apart the right shift won in 0.32-0.48 of the cases, 288 planes apart in 0.07-0.13. Guessing gives 0.077.

**Limits.** Four slabs of one scroll. A piece that slips to the next sheet would count as wrong here.

<a id="ladders-to-both-ends"></a>
### 2.108 Outer numbers from ladders to both ends

*7 December 2026 · did not work · counted: once*

**Question.** Can an outer piece get its number from ladders to both ends, the known middle and the last wrap?

**What we did.** We counted, before any test, how many outer pieces of PHerc 0211 are joined by steps from sheet to sheet both to known ground and to the outermost wrap. Every step can be wrong, so a ladder was to have at most 8 steps in all.

**Result.** No piece had such short ladders to both ends, where 10,000 were needed. The inner half alone took 11 steps by the median.

**Limits.** Only the ladders were counted; no turn number was tested.

**For others.** More rays reach more pieces but make no ladder shorter: the gap between known ground and the outside stays as wide as it is.

<a id="spiral-fit-sheets-as-a-witness"></a>
### 2.109 Public spiral-fit sheets as a witness for turn numbers

*7 December 2026 · did not work · counted: once*

**Question.** Can public sheets made with a spiral fit vouch for the turn numbers of PHerc 0211?

**What we did.** A public set of sheets of PHerc 0211 was laid with the spiral-fit program of the Challenge team (villa). We compared its turn count with our own careful turn numbers in seven places. If both count alike, they differ by one fixed offset in each place.

**Result.** The offset was not fixed: 20 turns of the fit covered only about 15 to 18 of ours. None of the 7 places gave a usable offset, so we did not use the sheets as a witness.

**Limits.** As far as we know the sheets were not made for counting turns; our use may be the reason.

**For others.** Compare two counts at several distances from the middle before you trust one common offset.

<a id="settings-for-carrying-numbers"></a>
### 2.110 Settings for carrying numbers from slab to slab

*7 December 2026 · did not work · counted: once*

**Question.** Can other settings carry turn numbers further into the crushed part?

**What we did.** Two slabs overlap, and a turn number is carried over where enough points with a known number fall into one small cell of a piece. We tried eight pairs of cell size and smallest number of points on the crushed part of PHerc 0211.

**Result.** No setting won: the looser ones broke the checks of order. 58 % of the cells that held any known point held fewer than 5. Larger pieces did not help either: 2.6 times the size carried only 0.01 more of the slab.

**Limits.** Tried on the crushed part of one scroll only.

<a id="numbers-that-agree-and-are-worse"></a>
### 2.111 A numbering that agrees with itself and is worse

*8 December 2026 · did not work · counted: once*

**Question.** Does a numbering with fewer contradictions also have more right numbers?

**What we did.** We gave the outer pieces of PHerc 0211 new turn numbers by solving for the fewest contradictions between pieces that lie on each other. Then we checked something the solver was not told: a sheet further out must have a higher number.

**Result.** Contradictions fell from 13.14 % to 1.42 %. But the share of neighbouring sheets in the wrong order rose from 19.34 % to 43.33 %, because the solver had put two sheets on one number. A third version that knew the order was unstable: only 10.0 % of its changes came out the same from both halves of the evidence.

**Limits.** On known ground left out of the start the new numbers had looked better; that ground lies further in.

**For others.** Fewer contradictions can mean that sheets were pushed onto one number: always test something the solver was not told.

<a id="majority-numbers-over-the-whole-roll"></a>
### 2.112 Best-guess numbers carried by majority over the roll

*8 December 2026 · did not work · counted: once*

**Question.** How good are turn numbers that are carried by majority as far as the links reach?

**What we did.** From our careful turn numbers of PHerc 0211 we carried numbers outward along all links by majority, with no limit on the number of steps. Where two slabs overlap, both give a number to the same place, and we compared the two.

**Result.** In the middle of the scroll 0.234 of the shared places disagreed, against 0.164 for numbers at most four steps from known ground, and the share grew with the number of steps. At the lower and the upper end not one of 13,433 and 7,600 pieces passed all our checks. After we kept only the first four steps, the numbered area went from 1,668.1 to 449.5 cm².

**Limits.** Two slabs that agree can still both be wrong. All these numbers are best guesses that start from our careful turn numbers.

**For others.** Stop carrying numbers after a few steps: every further step adds errors.

<a id="only-rays-without-a-flaw"></a>
### 2.113 Counting only along rays without a flaw

*8 December 2026 · did not work · counted: once*

**Question.** Can turns be counted if we use only rays on which every sheet is clean?

**What we did.** On thousands of rays through the public surface map (surface-m7) of PHerc 0211 we looked for stretches where every gap between two sheets has the usual width and no sheet is doubled or missing.

**Result.** Of 3,540 rays a share of 0.042 had five clean sheets on end, 0.0037 had ten and none had fifteen. Only 47 % of the gaps had the usual width.

**Limits.** This holds for one public map and for our own test of "clean".

**For others.** Clean stretches are so short that choosing good rays cannot replace a better surface map.

<a id="denser-pairs-for-more-checks"></a>
### 2.114 Denser measuring lets more pieces be checked

*8 December 2026 · worked in part · counted: first look*

**Question.** Do more pieces get a check of their turn step if we measure at eight times as many heights?

**What we did.** In one slab we took pairs of neighbouring layers from the surface map at every height that had been skipped before.

**Result.** Yes, in this slab: 321 of 628 pieces without a check then had at least 20 pairs, 70 before.

**Limits.** More pairs, but no new kind of evidence: all of them come from the same surface map. The numbers come from our notes of those days.

<a id="two-ways-that-agree"></a>
### 2.115 Is a number right when two methods agree?

*8 December 2026 · did not work · counted: once*

**Question.** If the older estimate and a fresh solve from the map give the same number on every point of a piece, is that number right?

**What we did.** We kept only pieces on which both numberings agreed everywhere and which neither had simply copied from our careful numbering. The rule was fixed before the first number was seen.

**Result.** Only 18 pieces were left where we could look, and 14 of them were right.

**Limits.** Both numberings follow the same surface map and start from the same careful pieces, so they are no two witnesses. 18 pieces are few.

**For others.** Two methods that read the same map agree on its mistakes too.

<a id="neighbour-check-or-the-numbers"></a>
### 2.116 Is the check at fault, or the turn numbers?

*8 December 2026 · worked in part · counted: once*

**Question.** When almost no turn number away from the best known ground passes our check, is the check, the numbering or the surface map to blame?

**What we did.** The check asks of each traced piece whether the next layer in the public surface map is one turn further. We ran it on two separate halves of the neighbour pairs. We did this for the pieces of our careful numbering, for our estimated numbers, and for numbers solved afresh from the map alone.

**Result.** Both halves gave the same word on 90.5 % of the pieces. Of the estimated pieces 10.0 % passed, of the freshly solved ones 42.6 % on pairs they had not seen.

**Limits.** Our careful numbering exists only in the inner turns, so how noisy the map is further out is an upper bound and not a measurement.

**For others.** Before you blame a check, run it on two separate halves of its evidence and on ground you know well.

<a id="pieces-that-agree-with-their-neighbours"></a>
### 2.117 Keep only pieces that agree with their neighbours

*8 December 2026 · did not work · counted: once*

**Question.** If we keep only pieces whose number fits their neighbours and hangs by a chain of such pieces on our careful numbering, how much is left and how often is it right?

**What we did.** A loop checked every estimated piece on one half of the neighbour pairs, tried to mend it, and checked again on the other half. To see how often a passed piece is right, we left parts of our careful numbering out in turn.

**Result.** Of 47 passed pieces 45 were right (0.957). In the whole estimate only 28.1 of 3,040.7 cm2 passed.

**Limits.** 47 pieces are too few for the certainty we had asked for, and they all lie close to our careful numbering.

**For others.** A check that lets one part in a hundred through cannot number a scroll, however right that part is.

<a id="solve-all-numbers-from-the-map"></a>
### 2.118 Solving all turn numbers at once from the map

*8 December 2026 · did not work · counted: once*

**Question.** If we throw the estimated numbers away and solve them afresh from the contacts in the public surface map, do they come out right?

**What we did.** Starting from pieces of our careful numbering, a program solved the numbers of all pieces together, using one half of the contacts. We left out six stretches of the careful numbering in turn and looked there.

**Result.** Of the points in passed pieces 0.98102 were right, and we had asked for 0.995. In the worst of the six stretches it was 0.70413.

**Limits.** The bad stretch came from pieces that run over two fused layers and were held to one number.

**For others.** Before a global solve, cut the pieces that run over fused layers; one such piece takes its whole surroundings along.

<a id="two-counts-that-meet-in-the-middle"></a>
### 2.119 Two counts that should meet in the crushed middle

*8 December 2026 · did not work · counted: once*

**Question.** Do turn numbers carried into the crushed middle from both ends agree where they meet?

**What we did.** The lower and the upper part of PHerc 0211 had their own careful turn numbers. We carried both into the crushed part between them, took out the most common offset and compared them on the pieces both had reached.

**Result.** They agreed on only 4.4 to 10.0 % of the shared pieces, by height. That is no better than chance. The most common offset held for no more than 13.3 % of the pairs.

**Limits.** Even where the two agree, both can be wrong. Both ends start from our own careful turn numbers.

**For others.** Count from both ends and compare: a number that comes from one side only cannot show its own error.

<a id="where-new-sure-ground-helps-most"></a>
### 2.120 Where new sure ground would help most

*8 December 2026 · not shown · counted: first look*

**Question.** Where would new sure ground bring the most numbered area?

**What we did.** This is a reckoning, not a test. With the growth rule of that day we counted how much area of PHerc 0211 would come within four steps of known ground if a ring around it, or a small new patch far from it, were proven.

**Result.** A ring next to known ground would bring 0.3 to 0.7 cm² for each proven cm² in most of the height we looked at. A small patch far from it would bring about 25 cm² by the median.

**Limits.** It counts area that would get a number, not whether the number is right. How to prove such a patch was left open.

<a id="program-that-mends-numbers"></a>
### 2.121 A program that finds and mends wrong numbers

*8 to 9 December 2026 · did not work · counted: once*

**Question.** Can a program find pieces with a wrong turn number and mend them without breaking right ones?

**What we did.** It changed a piece only if at least two independent neighbours asked for the same shift, and took the change back if the other half of the pairs disagreed. We tried three versions with more and more kinds of evidence. We left parts of our careful numbering out in turn and counted there.

**Result.** Of 371 pieces 40 were wrong before and 40 after. Two versions changed none of them, one changed a single piece, wrongly.

**Limits.** It did no harm, but only because it hardly ever dared to act. On made-up pieces with planted errors it had looked much better.

**For others.** A mender that demands two independent witnesses finds none in the places where the numbers are wrong.

<a id="second-trace-as-control"></a>
### 2.122 A second tracing as a judge of the check

*9 December 2026 · did not work · counted: once*

**Question.** Far out, where our careful numbering does not reach, can a second tracing of the same sheets tell us how often our check gives false alarms?

**What we did.** Where two of our pieces lay on one piece of a second tracing, their numbers should agree. We called pieces clean if they did, and compared how often the check flagged clean and other pieces.

**Result.** It was no judge: clean pieces were flagged in 75.4 % of cases, all pieces in 73.0 %. But where the second tracing could decide, our estimated numbers contradicted each other on 1,853 of 3,335 joins (56 %).

**Limits.** A second tracing tests only whether one sheet keeps one number. It cannot see that the whole sheet is one turn off.

**For others.** A control must test the same step as the check, here the step from one turn to the next.

<a id="strict-rule-for-new-numbers"></a>
### 2.123 A strict rule for letting in new turn numbers

*9 December 2026 · worked in part · counted: once*

**Question.** If a number must please the trained net, a plain solve, its loops and a contact with careful ground, are the numbers let in right?

**What we did.** We left parts of our careful numbering out in turn and counted what the rule let in: as it was, with whole blocks moved by one turn, and with one in twenty links misread on purpose. The rule and the bar, at most one wrong in a hundred, were fixed first.

**Result.** In the innermost turns no number let in was wrong: 0 of 1,456, 1,442 and 1,065. With misread links the plain solve alone was wrong 105 times. One ring further out only 111 numbers were let in, too few to judge.

**Limits.** It worked only where our careful numbering already covers everything, so it brought no new number. The misread links were made by us.

<a id="trained-net-numbers-the-whole-map"></a>
### 2.124 A trained net numbers the whole middle of the scroll

*9 December 2026 · did not work · counted: once*

**Question.** Can the net that did best on the bench number all pieces of the middle of the scroll at once?

**What we did.** We let it number everything in one go and then held each piece against the strong contacts and a plain solve. When that failed we let it work in small windows, as it had been taught.

**Result.** In one go 89.8 % of the checked pieces failed the check, in windows 70.5 %; the rule was to stop above 30 %. Two thirds of the broken contacts were satisfied by the plain solve, so mostly it was the net that erred.

**Limits.** There is no careful numbering in most of this ground, so a failed check means a contradiction and not a proven error.

**For others.** A net taught on small windows near known ground does not carry over to a whole map without any.

<a id="loops-of-a-turn-graph"></a>
### 2.125 Closed loops as a check of the turn count

*9 December 2026 · did not work · counted: once*

**Question.** If one goes round a closed loop of neighbouring regions, does the turn count come back to where it began?

**What we did.** We tied all regions into one graph by their contacts and overlaps and followed closed loops, first only loops made of regions from our careful numbering. Then we dropped the weakest contacts and looked again.

**Result.** Of the loops made of careful regions only, 179 / 2,124 (8.4 %) did not close, though single contacts were wrong in only 0.84 % of cases. After dropping weak contacts it was 1.3 %, but with the threshold chosen on one half of the slabs this did not hold on the other half.

**Limits.** The threshold for weak contacts was chosen after we had seen which loops failed.

**For others.** A loop chains many contacts, so an error of under one in a hundred per contact spoils one loop in twelve and does not say where.

<a id="planted-turn-errors"></a>
### 2.126 Does the neighbour check catch a wrong turn number?

*8 to 9 December 2026 · worked in part · counted: once*

**Question.** If we make a turn number wrong on purpose, does our check between neighbouring layers notice it?

**What we did.** We moved numbers by one turn in three sizes: a stretch of a piece, a whole piece, and a whole region of neighbouring pieces. Then we ran the check again.

**Result.** Errors in a stretch or a piece were caught nearly always (0.998-1.000 and 0.995-1.000). A whole region moved together was caught only 0-22 % of the time.

**Limits.** The errors were planted by us in numbers that had passed before. Real errors may sit where the map itself is wrong.

**For others.** A check between neighbours says "fits its surroundings", never "right", because a region that slipped as a whole passes it.

<a id="find-a-half-shifted-region"></a>
### 2.127 Finding a region that is only partly shifted

*9 December 2026 · stopped · counted: first look*

**Question.** Can a program notice that only a corner of a region is one turn off?

**What we did.** We designed a scan over all stretches and rectangles of a region's contacts and tried it on made-up contacts with a planted patch.

**Result.** To find a patch of a fifth of the region (0.20) with a chance of 0.95 it needs about 60 contacts. Only 59 of the regions we could test had so many, so we did not run it.

**Limits.** Reckoned on made-up contacts only. The real limit is the number of contacts in a region, not the scan.

**For others.** Reckon the smallest error your test can see before you run it.

<a id="whole-region-one-turn-off"></a>
### 2.128 Finding whole regions that are one turn off

*9 December 2026 · did not work · counted: once*

**Question.** Can contacts with our careful numbering show regions whose numbers are off by one turn as a whole?

**What we did.** We compared the numbers of 848 regions with the careful pieces they touch, and planted a shift of one turn in every region that touches any. As a second look we used only contacts that had not served to make the numbers.

**Result.** Only 197 regions touch such ground, and five of them looked one turn off; the second look confirmed 3 of the 5. The test found the planted shift in 133 / 197 regions (67.5 %), far fewer than we had asked for.

**Limits.** Regions further out than about two turns past our careful numbering cannot be tested this way. In mixed regions the contacts themselves disagree.

<a id="grow-known-ground-in-rounds"></a>
### 2.129 Growing known ground in rounds

*9 December 2026 · built, never tested · counted: first look*

**Question.** Could known ground grow in rounds, each round teaching the next?

**What we did.** We wrote the programs for a loop on PHerc 0211: number the next ring, keep only what passes every check, train the net for wrong links again on the larger ground, and start over.

**Result.** It never ran. Where the checks had been passed there was nothing left to number, and further out there was no new sure ground to start from.

**Limits.** Only the programs and their own small tests exist.

<a id="check-at-two-hand-made-sheets"></a>
### 2.130 How much of two hand-made sheets had careful numbers?

*9 December 2026 · worked in part · counted: once*

**Question.** At the places of two public sheets that priyankaranke traced by hand, how much of our own tracing already had a number from our careful numbering?

**What we did.** We took all our traced points within four voxels of the two sheets and looked up whether their turn number came from our careful numbering, was only estimated, or was missing.

**Result.** On the first sheet 3,803 of 5,091 points had a careful number (74.7 %), on the second 3,781 of 6,246 (60.5 %).

**Limits.** This is a share of covered ground and says nothing about right or wrong. Both sheets lie in the best known inner part of the scroll.

<a id="false-alarms-of-the-check"></a>
### 2.131 How often does the check blame a right number?

*9 December 2026 · worked in part · counted: once*

**Question.** How often does the check between neighbouring layers call a number of our careful numbering wrong?

**What we did.** We ran the check only on pieces of our careful numbering, in two separate parts of the scroll.

**Result.** In the innermost turns it blamed 35 of 1,820 stretches (1.9 %) in the first part and 4 of 424 (0.94 %) in the second.

**Limits.** These are the cleaner, better traced sheets. Further out we have no careful numbers, so the rate there is not known.

**For others.** Measure false alarms on well known ground in two places before you count flags anywhere else.

<a id="mend-flagged-pieces-one-by-one"></a>
### 2.132 Mending flagged pieces one by one

*9 December 2026 · did not work · counted: once*

**Question.** Can flagged pieces be mended one by one, by a shift of a turn or a new link?

**What we did.** For 277 flagged pieces of PHerc 0211 a program looked for a shift that settles their neighbours. It used one half of the neighbour pairs and left the other half for the test. A repair counted only if the piece passed and no neighbour got a new flag. Later a net for wrong links tried 354 pieces.

**Result.** 9 of the 277 were mended, and a second run with only the good repairs confirmed them; for 227 the program found no clear shift. The net mended 4 of 354. 284 of 310 pieces failed under every single shift from two turns down to two turns up, so one part of the piece is right and another wrong.

**Limits.** The check says only whether neighbours fit: a piece can pass and still carry a wrong number.

**For others.** If no single shift settles a piece, the piece itself is mixed; cut it before you number it.

<a id="one-ring-outward"></a>
### 2.133 One ring outward from the careful numbering

*9 December 2026 · did not work · counted: once*

**Question.** How many pieces of the next ring outward get a safe number if two separate agreeing chains of links are asked for?

**What we did.** We first tried the rule on careful ground left out in turn, then used it on all pieces of the ring just outside our careful numbering.

**Result.** On the ground left out it was never wrong (0 of 1,161 and 0 of 158). In the ring itself it could number only 57 of 5,783 pieces, about one in a hundred, though we had expected at least 500.

**Limits.** A whole region that slipped together passes this rule too. The ring grows by one step and then stalls.

**For others.** Safe rules need links to known ground, and just outside it there are hardly any.

<a id="one-solve-over-all-evidence"></a>
### 2.134 One solve over all evidence for doubtful pieces

*9 December 2026 · did not work · counted: once*

**Question.** Can one solve over all links at once correct the pieces our checks doubt?

**What we did.** For flagged outer pieces of PHerc 0211 a program weighed all links at once and proposed new turn numbers. A gate let only the surest proposals through. Pieces with a careful turn number, treated as unknown, served as the test.

**Result.** The gate let 61 changes through. Only one could be judged, and it was wrong; the bar was 0.95 right. Without the gate, in the larger of two test groups, 2 of 9 changes were right and 6 right pieces were broken.

**Limits.** Very few changes could be judged.

**For others.** A gate that is strict enough to be safe may leave nothing to judge.

<a id="settle-ties-in-larger-groups"></a>
### 2.135 Settling ties in larger and larger groups

*9 December 2026 · did not work · counted: once*

**Question.** When the links of a piece point to two numbers equally often, does a wider look settle it rightly?

**What we did.** A rule numbered the surest pieces first and settled ties by looking at a larger group each time: the piece, the slab, the region. We tried it on known ground of PHerc 0211 with planted errors and false links, against a plain majority of the links.

**Result.** It was no better than the majority: 26.8 % of its numbers were wrong, against 27.2 %. An earlier test without planted errors had shown 5 wrong of 4,590; it had measured agreement, not the power to correct.

**Limits.** Planted errors on known ground.

**For others.** Test a numbering rule with planted errors: on clean ground almost any rule looks good.

<a id="check-map-whole-roll"></a>
### 2.136 The check over the whole roll

*9 December 2026 · worked in part · counted: once*

**Question.** Over the whole traced scroll, how much of our estimated numbering fits its neighbours?

**What we did.** We ran the check between neighbouring layers over all traced points, stretch by stretch, wherever a number and enough neighbour pairs existed. The numbers came from several older estimates.

**Result.** Of 323.8 M points 24.1 M fit their neighbours, 58.6 M do not, 31.4 M have too few pairs, and 209.7 M had no number at all.

**Limits.** Outside the inner turns the rate of false alarms could not be measured, so a flag there is a suspicion and no proven error. A fit does not rule out a region that is off as a whole.

<a id="try-all-shifts-of-a-region"></a>
### 2.137 Trying every shift of a region and keeping the best

*9 December 2026 · did not work · counted: once*

**Question.** Can a program find a region's turn number by trying all shifts and keeping the only one that passes three tests?

**What we did.** The tests were agreement with the neighbours, closed loops, and contact with our careful numbering. We left regions of the careful numbering out in turn, and planted errors. The number of answers needed was fixed beforehand.

**Result.** It made no mistake, but it answered in only 6 of 287 regions, where at least 183 were needed. In the open part of the scroll it accepted none of 592 regions.

**Limits.** All six answers lie in the innermost turns. A second design was worked out, but by our own reckoning it could not reach the needed number either, so it was not run.

**For others.** Reckon beforehand in how many places all of your tests can speak at once.

<a id="numbers-that-change-with-more-links"></a>
### 2.138 Turn numbers that change when links are added

*8 to 9 December 2026 · did not work · counted: once*

**Question.** Do turn numbers in the crushed part stay the same when the map of links grows?

**What we did.** We carried turn numbers into the crushed part of PHerc 0211 twice from the same start, once with a smaller map of pieces and links and once with a larger one that holds the smaller. Then we compared the pieces in both. A second set of numbers from surer links served as a further check.

**Result.** Only 9,730 of 17,076 shared pieces, 57 %, kept their number. With the surer links 17 of 138 agreed. These numbers were not used.

**Limits.** Neither set was tested against known ground there, because there is none.

**For others.** Run a numbering again on a larger map: a sound number does not change when far-off pieces are added.

<a id="two-separate-paths-as-proof"></a>
### 2.139 Two separate paths as proof of a turn number

*9 December 2026 · worked in part · counted: once*

**Question.** Is a region's number safe if two separate chains of neighbours lead from it to our careful numbering and agree?

**What we did.** We called a region safe if two chains without a common link gave the same number. We left parts of our careful numbering out in turn, and planted errors in single regions, half regions and whole blocks.

**Result.** None of 1,091 safe regions was wrong. But when half of a region was shifted and it was still called safe, it was wrong every time (19 / 19), and in the whole scroll the rule brought only 19 new regions, about 0.45 cm2.

**Limits.** The ground left out in turn is the cleaner, better traced part, and it could be tested only in the inner turns.

**For others.** Two agreeing paths are a good proof and a rare one: where one needs them, there is seldom more than one path.

<a id="a-promising-group-that-was-a-miscount"></a>
### 2.140 A promising group that was a miscount

*10 December 2026 · did not work · counted: withdrawn*

**Question.** A survey of all blocked pieces named 33 regions that had never been tried; can they be let in?

**What we did.** We ran the letting-in rule on just these regions, with only our careful numbering as ground.

**Result.** None could enter: 31 hang on pieces of their own, as others had before, and the other 2 have no link at all. The survey had missed this, and we withdrew the 50.8 cm2 it had promised.

**Limits.** No careful number was used to judge right or wrong here.

**For others.** Run the cheapest check on a promising list before you plan with it.

<a id="a-second-witness-for-single-links"></a>
### 2.141 A second witness for regions with a single link

*10 December 2026 · did not work · counted: once*

**Question.** If a region hangs on one careful piece, can a second path through other pieces confirm its number?

**What we did.** We tried two kinds of path: links between overlapping slabs, and links to neighbouring layers in the surface map through pieces that pass the check. For each we counted how many of 103 such regions have a path at all, and how often the path itself is wrong on known ground.

**Result.** The first kind confirmed 3 of the 103 regions and was itself off in 28 of 93 cases. The second confirmed 16 of 103.

**Limits.** The second kind was chosen among seven settings after we had seen them all.

<a id="climb-from-slab-to-slab"></a>
### 2.142 Climbing outward from slab to slab

*10 December 2026 · did not work · counted: once*

**Question.** If the turn numbers are carried from our careful numbering into the next slabs by links alone, how far does that go?

**What we did.** A program carried numbers along same-sheet links and along the pieces themselves, and never read an older estimate. We tested it on careful ground left out in turn. Then we let it climb only two links at a time, with a check after each step.

**Result.** Within four links 108 of 1,032 numbers were wrong, within two links 3 / 482. In the short-step version 5/644 were wrong in the test, but in the open part of the scroll it ran out of links that pass the check after five steps.

**Limits.** The errors came in through pieces in between that nobody had checked. Where the climb stopped, no other numbering was sure enough to judge it.

**For others.** One unchecked piece in the middle of a chain spoils everything behind it.

<a id="weigh-the-papyrus"></a>
### 2.143 Counting turns by weighing the papyrus

*10 December 2026 · did not work · counted: once*

**Question.** Can turns be counted by adding up the brightness of the scan along a ray, like a weight?

**What we did.** If every turn of papyrus weighs the same, the sum along a ray tells how many turns it has crossed. We tried this on PHerc 0211 against our careful turn numbers.

**Result.** Only 5.8 % of the crossings came out within half a turn; counting bright peaks gave 12.3 %. The weight of single turns along one ray scattered by 0.32 of its value.

**Limits.** One scan, along straight rays.

**For others.** The weight of a turn is steady on average but not turn by turn, so the errors add up.

Told at length on the page *turn-numbers*.

<a id="how-far-a-known-number-reaches"></a>
### 2.144 How far does a known turn number reach?

*10 December 2026 · did not work · counted: once*

**Question.** If all links are solved together, how many links away from careful ground is a number still right?

**What we did.** We solved the whole graph at once, left out part of our careful numbering in turn, and sorted the answers by the number of links to the nearest known piece.

**Result.** One link away 96.8 % were right, three links away 76.5 %; we had asked for 99 %.

**Limits.** The ground left out is cleaner than the rest of the scroll.

Told at length on the page *turn-numbers*.

<a id="join-two-countings-at-a-seam"></a>
### 2.145 Joining two countings that drift apart

*10 December 2026 · did not work · counted: once*

**Question.** Two estimates of the turn number, one for a lower and one for a higher part of the scroll, disagree where they meet; can one correction join them?

**What we did.** At the seam 960 links between the two parts show the difference. We fitted one whole number for each of four zones of radius on half of the links and tested it on the other half, both ways. We had asked that 80 % of the links fit within one turn.

**Result.** Only 0.2258 and 0.2324 of the links fitted. The difference grows with the radius, so no single shift per zone holds.

**Limits.** One seam only, and in the outer turns neither side is known.

**For others.** When two countings drift apart with radius, no shift can join them: one of them loses turns on the way.

<a id="more-evidence-for-the-check"></a>
### 2.146 More evidence for pieces the check cannot judge

*10 December 2026 · did not work · counted: once*

**Question.** Most small pieces have too few neighbour pairs for the check; can other evidence fill the gap without new false alarms?

**What we did.** We added the other half of the neighbour pairs, links between slabs and direct contacts, and ran the check on our careful numbering. The bars were fixed first: at most 1 % of the passed pieces may turn into flags.

**Result.** With all three sources 15 of 2002 passed pieces turned into flags, too many. All 15 came from the added neighbour pairs; without them it was 0 of 2002, but one of the folds then missed its bar, so we did not use it.

**Limits.** The second try was chosen after the first had been looked at. Denser neighbour pairs, tried elsewhere, also blamed more good pieces.

<a id="regions-that-hang-on-one-piece"></a>
### 2.147 Regions that hang on a single careful piece

*10 December 2026 · did not work · counted: once*

**Question.** Many regions touch only one piece of our careful numbering; is that enough if the neighbour check inside the region passes?

**What we did.** We let in such regions on ground left out in turn and counted wrong ones. As a second test we shifted every region by one or two turns and asked whether the check would keep it out.

**Result.** None of 196 regions was wrong. But of 288 regions that had been let in, the check would have kept out only 89 after a planted shift, so it does not protect against a wrong link.

**Limits.** The ground left out in turn is cleaner than the regions we wanted to let in.

**For others.** No error in a test means little if the test could not have shown one, so plant errors too.

<a id="regions-that-vouch-for-each-other"></a>
### 2.148 Regions that vouch for each other

*10 December 2026 · did not work · counted: once*

**Question.** Does our check notice when a whole group of linked regions is let in with the same wrong shift?

**What we did.** We shifted all candidate regions of a test together by one or two turns and asked the check to keep them out. Then we asked for at least 20 contacts with careful ground for each region and tried again.

**Result.** It kept out only 0.75 of 136 regions, whatever the shift: the others passed because their neighbours had moved along with them. With the stricter rule too few regions were left to judge (about 62 of the 100 needed).

**Limits.** The errors were planted. Whether real errors come in such groups was not measured here.

**For others.** Count only witnesses that were there before, never two newcomers who confirm each other.

<a id="shift-a-whole-region-by-one-turn"></a>
### 2.149 Shifting whole regions by one turn

*9 to 10 December 2026 · did not work · counted: once*

**Question.** Does it help to shift whole regions of the roll by one turn?

**What we did.** In five regions of PHerc 0211 the contacts with known ground all pointed to the same shift. We shifted each region as a whole and counted the flags of our neighbour check before and after. Later a program tried small shifts, half shifts and cuts on every region of flagged pieces in the scroll.

**Result.** All 5 regions failed: in the largest, 7 flags went and 7 new ones came. The wide search cleared 60 of 66,539 flags.

**Limits.** A flag that goes away after a search for the best shift proves nothing by itself.

**For others.** A shift of a whole region moved the contradictions to its edge.

<a id="split-a-region-at-its-contradiction"></a>
### 2.150 Splitting a region where its links disagree

*10 December 2026 · stopped · counted: first look*

**Question.** If two careful pieces ask for different numbers for one region, can the region be cut in two and each half be let in alone?

**What we did.** We counted, without looking at any careful number, how many halves would be left with enough links of their own.

**Result.** A test needed at least 100 such halves and there were 39, so we stopped before it. In the scroll the cut would have opened 3.88 cm2.

**Limits.** Only counted, never tried.

<a id="layer-spacing-as-a-gate"></a>
### 2.151 The layer spacing as a gate for new numbers

*10 December 2026 · did not work · counted: once*

**Question.** Can the distance between layers, measured along short rays, tell whether a region's number is one turn off?

**What we did.** From each region rays ran to careful pieces nearby, and the distance was compared with the local layer spacing. We planted shifts of one and two turns.

**Result.** Planted shifts of one turn were caught in 98.1 % of cases, but 5.8 % of the right regions were blamed too, where 2 % was the most we had allowed.

**Limits.** In wide gaps about half of the hidden turns are counted as none.

Told at length on the page *turn-numbers*.

<a id="winding-surface-net-as-a-witness"></a>
### 2.152 The public winding-surface net as a second witness

*10 December 2026 · did not work · counted: once*

**Question.** Can the public winding-surface net vouch for the turn numbers of PHerc 0211?

**What we did.** We ran the Challenge team's winding-surface net (WSM, villa) on a box of PHerc 0211 and compared the steps it gives between two pieces with our careful turn numbers.

**Result.** 30.9 % of the steps were right as they came and 86.4 % at best after fitting the scale of the net. The order of neighbouring sheets was right in 98.8 %.

**Limits.** One box on known ground, read once on the Mac's graphics chip; our use may be the reason, and some of the misses came from our own scoring where the count begins.

**Later.** This was an earlier version of the model. With version 3, out since 18 December, others laid one public strip of the scroll with one count of turns (see How to read it on the first page). We have not tried version 3 on turn numbers.

Told at length on the page *turn-numbers*.

<a id="flags-on-our-careful-numbering"></a>
### 2.153 When the check blames our careful numbering

*10 December 2026 · worked in part · counted: once*

**Question.** When the neighbour check calls a piece of our careful numbering wrong, is that noise or a real error?

**What we did.** We looked at all 37 such flags pair by pair and compared them with a second kind of evidence, the direct contacts between the same two pieces.

**Result.** The disagreement was not scattered: it went almost entirely to one neighbouring piece, and the two lay one turn too far apart. In 12 of the 37 flags the contacts said the same, so one of the two pieces is probably off by a turn.

**Limits.** Which of the two pieces is wrong could not be told. Both kinds of evidence follow the same tracing.

**For others.** Read the alarms on your own truth before you write them off as false.

<a id="who-was-wrong-when-the-climb-stopped"></a>
### 2.154 Who was wrong when the climb was stopped?

*10 December 2026 · worked in part · counted: first look*

**Question.** Our climb was stopped because it disagreed with an older estimate of the turn numbers; which of the two was wrong?

**What we did.** We went through the disagreements of two runs one by one and looked at the links behind each number and at whether it runs on smoothly within its piece.

**Result.** In the first run the older estimate was wrong in 2 cases, the climb in 1, and 1 stayed open. In the second run the estimate was wrong in 3 cases and the climb in 2.

**Limits.** Nine cases, one of them in both runs. They were judged by their links and not by known numbers.

**For others.** A guard that compares with a shaky estimate also stops good work, so test the estimate for contradictions first.

<a id="why-each-piece-has-no-careful-number"></a>
### 2.155 Why each traced piece has no careful number

*10 December 2026 · worked in part · counted: once*

**Question.** For what reason does our letting-in program keep each traced piece without a careful turn number?

**What we did.** The program gives every piece a class, starting from our careful numbering: the check speaks against it, it has no link to known ground, it has no estimate, and so on. We added up the area of each class.

**Result.** Careful numbers cover 360 cm2. On 5,340 cm2 the check speaks against the estimated number, 3,711 cm2 have no link to a careful piece, and 2,062 cm2 have no estimate at all.

**Limits.** A census, no test of a remedy. Areas count overlapping slabs twice, and far from the careful numbers the check has no proven false-alarm rate.

**For others.** Sort what is missing by cause before you choose what to build next.

<a id="a-fresh-start-elsewhere-in-the-scroll"></a>
### 2.156 A fresh start elsewhere in the scroll

*11 December 2026 · did not work · counted: once*

**Question.** Can turns be numbered anew at a place without any known number, by following pieces and checking against the surface map?

**What we did.** We built the numbering without labels and tried it first in eight slabs with careful numbers.

**Result.** It agreed with them on .845 of the points, and .99 had been asked. In six of the eight slabs one flat side came out a whole turn too low, and the surface map misses the same turn, so the check did not notice.

**Limits.** The far part of the scroll for which it was meant was numbered too, but nothing can check it there, so we don't trust it.

Told at length on the page *turn-numbers*.

<a id="carry-numbers-from-slab-to-slab"></a>
### 2.157 Carrying numbers from slab to slab

*11 December 2026 · did not work · counted: once*

**Question.** Do turn numbers stay right if they are carried through one slab after the other by links and by counting along rays?

**What we did.** We began at one slab with careful numbers and carried them upward through fifteen slabs; in each the layers of a ray voted together on the shift.

**Result.** After the first slab 96.2 % were right, after the last 66.7 %.

**Limits.** A count that is wrong in one slab seeds the next, so the errors add up.

Told at length on the page *turn-numbers*.

<a id="carry-numbers-up-at-a-fixed-angle"></a>
### 2.158 Carrying turn numbers up the scroll at a fixed angle

*11 December 2026 · did not work · counted: once*

**Question.** If one looks at a cut along the scroll at one fixed angle, can the numbers of the layers be carried from height to height in the scan alone?

**What we did.** A program followed every layer upward in such cuts, all round the scroll in steps of four degrees, beginning at a height with careful numbers.

**Result.** After about a hundred pixels only 65 % of the numbers were right, and within 500 pixels 42 %. We had expected 99 %.

**Limits.** One starting height. The inner turns of this roll are crumpled along its length, so a layer soon leaves the cut.

**For others.** A sheet has to be followed in all three directions; in one flat cut it wanders off.

<a id="copy-the-number-from-above-or-below"></a>
### 2.159 Copying the turn number from above or below

*11 December 2026 · did not work · counted: once*

**Question.** Can pieces without any number take the one of the nearest slab above or below at the same radius and angle?

**What we did.** All traced pieces that had no estimate got the number of the closest numbered piece at the same radius in the next numbered slab. Then the neighbour check looked at them.

**Result.** All 2,061.6 cm2 got a number this way, but the check blamed 99.5 % of the pieces it could judge.

**Limits.** The check itself has no proven false-alarm rate in these outer parts.

**For others.** Radius alone says nothing about the turn: neighbouring sheets take the same number.

<a id="air-gaps-as-a-layer-count"></a>
### 2.160 Counting layers by the air between them

*11 December 2026 · did not work · counted: once*

**Question.** Do the dark gaps of air in the scan help to count the layers along a ray?

**What we did.** We counted from one layer of our careful numbering to the next in five ways, at heights that had not been used to build them: from the traced layers alone, from the dark gaps alone, from both together, and with help from neighbouring rays.

**Result.** At normal spacing the dark gaps alone were right in 63.9 % of the steps, the traced layers alone in 89.7 % and both together in 78.8 %. The best way, which lets neighbouring rays help, reached 95.4 %.

**Limits.** Where the layers lie closer together every way did much worse.

**For others.** One sheet is often split into two layers with real air between them, so air does not mean the next sheet.

<a id="count-layers-along-rays"></a>
### 2.161 Counting layers outward along rays

*11 December 2026 · did not work · counted: once*

**Question.** If one counts layers outward along a ray from our careful numbering, how far does the count stay right?

**What we did.** Five ways of counting were compared at heights that had not been used to build them, among them the traced layers, the dark gaps in the scan and mixtures. Rays to the same piece voted.

**Result.** The best way was right for 98.4 % of the answers one layer out, but for only 78.0 % at ten to nineteen; 99 % had been asked.

**Limits.** If one ray is wrong the next one mostly is too, so more rays do not help.

Told at length on the page *turn-numbers*.

<a id="fibre-directions-as-a-layer-count"></a>
### 2.162 Counting sheets by their fibre directions

*11 December 2026 · did not work · counted: once*

**Question.** Every sheet has one layer of fibres along and one across; can this pattern count the sheets?

**What we did.** We read the fibre direction slice by slice between pairs of layers whose distance in turns our careful numbering gives. The bars were fixed before the scan was read.

**Result.** The right number of steps came out in 41.1 % of cases at wide spacing and 60.0 % at narrow spacing, against 98 % asked.

**Limits.** The direction itself can be read at this scan size, but it breaks into short runs.

Told at length on the page *turn-numbers*.

<a id="close-one-lap-in-a-single-cut"></a>
### 2.163 Following a sheet once round in a single cut

*11 December 2026 · did not work · counted: once*

**Question.** If a program follows a sheet once round the roll in one cross-section, does it come out one turn further?

**What we did.** It started from many known places in nine cross-sections and followed the grain of the scan. The truth here is our own careful numbering.

**Result.** Of 56 closed laps 2 were right, and 97 % of the starts never closed.

**Limits.** The core of this roll is flattened and crumpled; most cuts show folds and arches, no spiral.

Told at length on the page *turn-numbers*.

<a id="what-one-more-known-number-opens"></a>
### 2.164 How much would one more known number open?

*11 December 2026 · not shown · counted: first look*

**Question.** If someone gave us new sure turn numbers at the best places, how much papyrus would each of them open?

**What we did.** On the graph of all pieces a program chose the places one after the other so that each new number reaches the most area not yet reached. The area was counted at the rates of the test before.

**Result.** By this reckoning 50 new numbers would open about 222 cm2 one link away and 659 cm2 within two links. That is far more than we had guessed beforehand.

**Limits.** A reckoning, no test: no such number was ever added. The rates come from our careful numbering in the inner turns, the best places lie in the outer ones.

<a id="how-pressed-places-got-their-numbers"></a>
### 2.165 How some pressed places got their careful numbers

*11 December 2026 · did not work · counted: once*

**Question.** Some pieces of our careful numbering lie where the layers are closely pressed; is there a method behind them that works in such places?

**What we did.** We looked up by which of our ways each of these pieces had got its number, and compared that with the pieces in normal places.

**Result.** No: the 315 pieces came the same ways as all the others. They are pressed pockets inside well known ground, and the same ways could reach at most some 17 cm2 more.

**Limits.** A look at our records and no new test.

**For others.** Ask where a success came from before you build on it.

<a id="let-in-whole-regions"></a>
### 2.166 Letting in whole regions that agree inside

*10 to 11 December 2026 · did not work · counted: once*

**Question.** Can whole regions whose pieces agree among themselves be tied to our careful numbering by two separate links?

**What we did.** A region was let in if at least two different careful pieces asked for the same shift and the neighbour check passed. In the test on ground left out in turn two regions were wrong, just at the bar. Then the program ran over the whole scroll.

**Result.** The run let in 76.8 cm2. A count afterwards showed that 108/123 of the regions rested on pieces of their own, so the two links were not separate, and we took that area out again. With honest links the last run let in 3.15 cm2.

**Limits.** Our test could not show this fault, for there a region never touched a careful piece of its own.

**For others.** Ask of every second witness whether it is really somebody else, and test in the same situation in which you will use the rule.

<a id="let-in-only-counts-that-pass-every-check"></a>
### 2.167 Only counts that pass every check on the way

*11 December 2026 · did not work · counted: once*

**Question.** If a count along a ray must agree with every known layer it crosses, and two rays must agree, is the result safe?

**What we did.** We left out the last known layers before a target, let the best counter run up to it, and kept only counts that had passed all checks before. The truth here is our own careful numbering.

**Result.** Still 1.20 % of the numbers let in were wrong one layer out and 10.35 % at four to nine; 1 % at most had been asked.

**Limits.** The mistake sits between the last check and the target, where nothing can see it. The places had been used once before.

Told at length on the page *turn-numbers*.

<a id="what-blocks-the-numbering"></a>
### 2.168 What blocks the numbering: pressed layers or distance?

*11 December 2026 · worked in part · counted: once*

**Question.** Is most of the traced papyrus without a safe turn number because its layers are pressed together, or because it lies too far from any known number?

**What we did.** For every traced piece without a safe number we measured the distance between its layers and counted the layers to the nearest piece of our careful numbering on the same ray.

**Result.** Only 604 cm2 (5.4 %) of that area lies within 15 layers of a known piece. Closely pressed layers hold only 523 cm2 (4.7 %).

**Limits.** The distance between traced layers looks too wide where a sheet was missed, so the pressed share is a lower bound. Areas count overlapping slabs twice.

**For others.** Better counting in pressed places helps little while most of the roll has no known number nearby.

<a id="when-may-a-counted-number-count-as-known"></a>
### 2.169 When may a counted number count as known?

*11 December 2026 · did not work · counted: once*

**Question.** Which rule lets in a number that was counted along a ray only if it is right?

**What we did.** A number had to pass three tests: every known piece on the ray agrees, two separate rays agree, and links to neighbours agree. We measured the rule with planted mistakes, then used it on the numbers of our best real counter. The truth here is our own careful numbering.

**Result.** With planted mistakes only 0.28 % of the numbers let in were wrong. With the real counter it was 14 of 212 (6.6 %), because its mistakes come in patches: a hidden turn over 30 mm was caught in only 49.3 % of cases.

**Limits.** The bar was one wrong number in a hundred. The planted mistakes were drawn one by one, real ones are not.

**For others.** Plant mistakes the way they really come, in patches and not one by one.

<a id="a-slip-at-the-seam-of-the-angle"></a>
### 2.170 A slip at the seam of the angle

*12 December 2026 · worked in part · counted: first look*

**Question.** Why did the solver fail at one of the two folds completely and hardly at the other?

**What we did.** Every turn number jumps by one where the angle passes from the end of a circle to its beginning. We had read the tracer's numbers with the wrong sign there and found it only because all errors were the same size. The truth here is our own careful numbering.

**Result.** Before the mending that fold scored 0 %, always off by exactly 2 turns; after it both folds came out at 95 to 97 %.

**Limits.** Seen on practice places.

**For others.** If all errors have the same size, look for a wrong convention and not for a weak method.

<a id="mistakes-in-our-own-careful-numbers"></a>
### 2.171 Are there mistakes in our own careful numbers?

*12 December 2026 · not shown · counted: once*

**Question.** Another program of ours pointed to 31 pairs of pieces whose careful numbers can't both be right; are they mistakes?

**What we did.** We looked at every pair in the scan and in the labels: do the two pieces lie on one sheet or on two, and do they have the same number? The rules were fixed first, and other places of the numbering were counted for comparison.

**Result.** By our rules none was a proven mistake. But 25 pairs are two separate sheets, one layer apart, with the same number, on 2.04 cm2, and the scan could not tell whether they are two turns or one sheet split in two.

**Limits.** The pairs show only some six pairs of sheets, seen in several slabs. Our first run had an error in a formula and was thrown away.

**Later.** Three days later 742,086 of the 6,600,951 points of that numbering were taken back.

**For others.** Two sheets with one number are the first place to look for a slip.

<a id="ask-for-a-clear-lead-before-a-big-change"></a>
### 2.172 Ask for a clear lead before a big change

*12 December 2026 · not shown · counted: first look*

**Question.** Does the solver make fewer mistakes if it may change a number by two or more turns only with a clear lead over the next best number?

**What we did.** We looked at its errors on practice places, chose the lead in the middle of a broad range that removed them, and counted again on the same places. The truth here is our own careful numbering.

**Result.** 98.1 % of the pairs were then right, before it 96.7 %. No new test was made.

**Limits.** The lead was chosen after seeing the errors, and only a handful of large mistakes stood behind it.

Told at length on the page *turn-numbers*.

<a id="counting-layers-across-a-fold"></a>
### 2.173 Counting layers across a fold fails on both scrolls

*12 December 2026 · did not work · counted: once*

**Question.** Do the two sides of a fold show the same number of layers?

**What we did.** We counted the layers of the public surface map on both sides of the folds of two flattened rolls, PHerc 1447 and PHerc 0211.

**Result.** Rarely. On PHerc 0211 each side has some 70 layers, and the two sides agree within one layer at 9 % of the folds. The count fails on PHerc 1447 too.

**Limits.** The true number of layers is not known on either scroll.

**For others.** Don't carry a turn number across a fold by counting layers in this map.

Told at length on the page *which-scroll-looks-looser*.

<a id="does-inner-agreement-show-errors"></a>
### 2.174 Does a solve that agrees with itself show its errors?

*12 December 2026 · did not work · counted: once*

**Question.** When the solver is run over the whole roll, does the share of evidence that contradicts it tell where its numbers are wrong?

**What we did.** We ran it over all slabs and compared the contradicting share part by part with places where the number of errors is known. The truth here is our own careful numbering.

**Result.** No: the worst known part of the roll had 13.2 % contradictions, and parts that are nearly free of errors 11.5-12.8 %. The parts of the scroll where nothing can be checked look just as good as the tested part, which proves nothing.

**Limits.** Errors are known only in the tested part of the scroll.

**For others.** A sheet that is wrong as a whole agrees with itself perfectly.

<a id="each-turn-only-once-on-a-ray"></a>
### 2.175 Each turn may occur only once on a ray

*12 December 2026 · worked in part · counted: once*

**Question.** Going outward along a ray, the turn numbers must rise; do places where they do not show wrong numbers?

**What we did.** On rays through the whole numbered roll we counted steps at which the number stands still or falls, and compared that with known errors. The truth here is our own careful numbering.

**Result.** It is a real but weak sign: pieces with many such steps were wrong 36 % of the time, others 8 %. In an untested part of the scroll the share of such steps is 11.3-13.6 %, in the tested part 7.0-8.1 %.

**Limits.** It ranks places but gives no share of right numbers. Used as a vote to change numbers it was wrong more often than right.

**For others.** Use the order along a ray to find suspects, not to mend them.

<a id="finding-the-centre-of-a-flattened-roll"></a>
### 2.176 Finding the centre of a flattened roll by program

*12 December 2026 · did not work · counted: once*

**Question.** Can a program find the centre of a flattened roll and the direction of its winding by itself?

**What we did.** Two programs of ours looked for the centre of PHerc 0211, whose centre line is public. Two rules of ours were to tell the direction in which it winds.

**Result.** The programs missed the centre by 160 to 270 px and by 494 to 584 px. Both rules for the direction failed as well.

**Limits.** One scroll. Its public centre line may itself be off in places.

**For others.** Set the centre line and the direction by hand.

Told at length on the page *which-scroll-looks-looser*.

<a id="find-wrong-numbers-without-the-answer"></a>
### 2.177 Finding wrong numbers without knowing the answer

*12 December 2026 · did not work · counted: once*

**Question.** Can signs that need no known answer tell which pieces of the two weaker grades have a wrong number?

**What we did.** We tried seventeen signs, among them how steady a number stays when a fifth of the evidence is left out, always scoring slabs that the model had not seen. The truth here is our own careful numbering.

**Result.** They tell right from wrong at .74 and .65, where one half is guessing. A wrong number is as steady as a right one.

**Limits.** Checked in the inner turns only.

Told at length on the page *turn-numbers*.

<a id="how-much-of-it-is-the-tracers-own-work"></a>
### 2.178 How much of the solver's success is the tracer's?

*12 December 2026 · worked in part · counted: once*

**Question.** Is the solver any better than the turn numbers that the tracer HerculeX writes by itself?

**What we did.** We scored both, and simple rules as well, on the same practice places. The truth here is our own careful numbering.

**Result.** In the part of the scroll where the solver had been tested the tracer alone was right in 91.2 % of cases and the solver in 98.3 %, and that lead came from one slab of five. In another part the tracer was nearly always wrong and the solver nearly always right.

**Limits.** Practice places only.

**For others.** Score the plain method on the same places before you praise your own.

Told at length on the page *turn-numbers*.

<a id="one-solve-for-all-turn-numbers"></a>
### 2.179 One solve for all turn numbers at the folds

*12 December 2026 · worked · counted: twice*

**Question.** If one unknown shift is given to every piece and all shifts are solved at once, do the layers on both sides of a fold get the same turn?

**What we did.** Three kinds of signs tie the pieces together, and the whole is solved so that as little as possible contradicts itself. The answers for places kept out of the building were written down first and scored once. The truth here is our own careful numbering.

**Result.** 896 of 910 pairs were right; 0.90 had been asked as the lower bound.

**Limits.** Most of this shows that the tracer's own numbers were already right there. All errors lie in one slab.

Told at length on the page *turn-numbers*.

<a id="rebuild-a-method-from-its-description"></a>
### 2.180 Rebuilding a method from its description alone

*12 December 2026 · did not work · counted: once*

**Question.** Does a method that did well at the folds do as well when another program writes it anew from the description?

**What we did.** The method solves all pieces together and adds a second look in the scan for each end. A second program of ours got the text and the constants, but not the code or its results, and ran on the same practice ends. The truth here is our own careful numbering.

**Result.** The global solve came out the same, but the choice at single ends did not: 47/50 right at 27.0 % of the ends, against 59/61 at 33.0 % in the original. We had asked for 95 % at 30 %, so we did not go on to new ends.

**Limits.** The description left some details open. Trying several readings and keeping the best would have been tuning, so we tried one.

**For others.** If a method can't be rebuilt from its description, the description is not finished.

<a id="where-the-solver-corrects-the-tracer"></a>
### 2.181 Where the solver corrects the tracer

*12 December 2026 · did not work · counted: twice*

**Question.** When the solver gives a pair of layers another number than the tracer does, is the solver right?

**What we did.** Only pairs that the solver had changed were scored, once, in two slabs kept out of the building. The bar was set first. The truth here is our own careful numbering.

**Result.** 143/168 pairs were right (85.1 %), and 0.90 had been asked as the lower bound. The tracer was right on none of them.

**Limits.** All errors come from two pairs of sheets, each one turn off.

Told at length on the page *turn-numbers*.

<a id="turn-slips-along-hand-made-sheets"></a>
### 2.182 How often does our count slip by a turn?

*13 December 2026 · worked in part · counted: once*

**Question.** Does the turn number of our surfaces stay right along a sheet that was traced by hand?

**What we did.** We followed two public hand-made sheets of PHerc 0211 and read our turn number at every point. A right count may only change where a new turn begins.

**Result.** It slipped on 20 % of the one sheet and 8 % of the other, mostly by one turn. Our own check, carrying the numbers along the roll and back again, had kept 95.2 % of the points on their turn.

**Limits.** Both sheets lie at one place of the roll.

**Later.** Where the two sheets lie on the later, public surfaces, our number keeps step with them on more than 99 of 100 points.

**For others.** Going there and back again tells how steady a count is, not how right it is.

Told at length on the page *pherc0211-sheets*.

<a id="a-program-that-confirms-turns-by-columns"></a>
### 2.183 A program that confirms turns by columns of text

*22 December 2026 · built, never tested · counted: first look*

**Question.** How clear must an ink map be before columns of text can confirm the turn numbers of a whole roll?

**What we did.** The program takes a map of ink and a first guess of all turn numbers and says for each place 'confirmed' or 'don't know'. We tried it on the real strips of PHerc 0211 with made-up columns.

**Result.** With very clear made-up columns it confirmed .16 to .39 of the surface, .98 to .99 of it rightly, where always saying 'fine' would give .95 to .97. With fainter ones it stayed silent.

**Limits.** It was never run on the ink map of a real scroll.

**For others.** Try such a program on made-up columns that are only as clear as your reader's.

<a id="columns-of-text-as-a-turn-counter"></a>
### 2.184 Can the columns of text count the turns?

*22 December 2026 · not shown · counted: once*

**Question.** Columns of text come at an even distance: do their gaps tell which turn a piece of papyrus belongs to?

**What we did.** The idea is Essler's, of 2008, for rolls opened by hand. We tried it on Paris 4 with the public ink map: every long piece got a guessed turn, and the program could confirm or mend it by the rhythm of the columns.

**Result.** The columns come every 77 to 78 mm in 4 of 6 strips, so the rhythm is there. On four strips the program gave a turn to .38 of the papyrus, .99 of it rightly, but it mended none of the wrong guesses.

**Limits.** Most first guesses were right, so a confirmed guess proves little. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Where a turn is nearly as long as the distance of the columns, neighbouring turns look alike.

<a id="column-gaps-as-a-barcode"></a>
### 2.185 Column gaps as a barcode for the turn

*22 December 2026 · did not work · counted: twice*

**Question.** Does the row of column gaps at one height of a roll find its own turn in the rows at other heights?

**What we did.** Strips of Paris 4 were cut into three bands. A piece of one band was laid on the other two at its true turn and at the turns beside it. Question and bar were written down first.

**Result.** On the strip that counts it found the right turn in .43 of the cases, where chance gives .29. We had asked for .70.

**Limits.** Nearly every error is one turn. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Compare the length of a turn with the distance of the columns first; if they are close, the gaps can't tell the turns apart.

<a id="one-missing-sheet-or-two"></a>
### 2.186 One missing sheet or two: the program can't tell

*27 December 2026 · did not work · counted: once*

**Question.** Does the program notice when two sheets, not one, lie between two known ones?

**What we did.** On two patches of PHerc 0139 the known loops skip a sheet. There the answers from the two sides should disagree.

**Result.** On one patch they agreed on only .088 of the ground, as they should, but on the other on .438. That is too much for a sure sign.

**Limits.** Only two such patches, and on the second one the sheet is skipped on part of the ground only.

**For others.** Call the result a new sheet, not the next turn.

Told at length on the page *sheet-step*.
