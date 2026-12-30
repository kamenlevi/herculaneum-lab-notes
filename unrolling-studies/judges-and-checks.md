# 7. Checks: how do you know that a number is right?

77 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 7.1 | [A score that a perfect fit can't reach](#a-score-a-perfect-fit-cannot-reach) | Only 65.9 %, where 100 % was expected. Other cuts gave 54.1 and 74.2 %. We changed the score. | test was faulty | once |
| 7.2 | [An alarm for surfaces off their sheet](#an-alarm-for-wrong-sheets) | No: it went off on 77.4 % of the good sheet, where 25 % was the limit. | did not work | once |
| 7.3 | [Can a fit tell where it is right?](#picking-the-good-parts-of-a-fit) | No. They gave areas under the curve of 0.484 to 0.530, and guessing gives 0.50. With better labels the best one, whether the number of sheets agrees, reached 0.596. | did not work | once |
| 7.4 | [Where the missing quarter goes](#where-the-missing-quarter-goes) | Of 26.1 % missed, 15.1 % lay on the right turn but too far off, 8.2 % on a wrong turn, 1.4 % where two turns fell together and 1.2 % where nothing was. | worked in part | once |
| 7.5 | [A measure that shuffled values beat](#a-measure-that-shuffled-values-beat) | It raised the share within 3 voxels from 82.4 to 86.4 %. But shuffled moves gave 93.8 %, so the measure rewards scatter and proves nothing. | test was faulty | once |
| 7.6 | [Why a fifth of a known sheet is missed](#why-a-fifth-is-missed) | 15,129 points were missed. Most of them, 17.41 % of all points, have a patch 3 to 9.5 voxels away; for 3.85 % the public map shows no sheet. | worked in part | once |
| 7.7 | [A program that finds crossings](#a-program-that-finds-crossings) | No: it found 0.6 of the clear crossings and flagged 0.43 of all tiles. Over all faults its area under the curve was 0.565. | did not work | once |
| 7.8 | [A score that only saw the easy ground](#a-score-that-only-saw-the-easy-ground) | No. On its own ground it had 0.783 to 0.932, on all ground 0.075 to 0.174. | test was faulty | once |
| 7.9 | [Does the AI judge repeat itself?](#does-the-ai-judge-repeat-itself) | Nearly always: repeated tiles got the same answer (39 pass, 1 fail, both times). In the new reading 28 passes (1.5 %) turned into crossings. | worked in part | once |
| 7.10 | [Rays that slip through diagonal lines](#rays-that-slip-through-diagonals) | It happened at 7 of 60 judged pairs. With the mend 8.5, 2.2 and 6.9 % more steps came to light in the inner, middle and outer third. | worked in part | once |
| 7.11 | [Which counter of sheets can be trusted?](#which-counter-can-be-trusted) | None well enough. The usual count agreed at 0.651, a finer one at 0.198, and the phase of the Lasagna waves at 0.728. | did not work | once |
| 7.12 | [A jump check that misses slow slides](#a-jump-check-that-misses-slow-slides) | Only the sharp ones: a step of 13.5 vox gave 20 alarms, a ramp to the next sheet gave 0. | test was faulty | once |
| 7.13 | [Passing tiles without a look](#passing-tiles-without-a-look) | No: at the safety we wanted it could pass only 10 of 3,924 tiles. The area under the curve was 0.751. | did not work | once |
| 7.14 | [Which of two numberings is right?](#which-of-two-numberings) | Leaning, not decided: the counts agreed with the tracer at 0.723 of the pairs and with the fit at 0.646. The gap of 0.077 was under the 0.10 we had set. | not shown | once |
| 7.15 | [A small net that sorts tiles](#a-small-net-that-sorts-tiles) | Better than the checks: 0.874, shuffled 0.509. It could throw out 47 tiles safely, but pass none. | worked in part | once |
| 7.16 | [Checks that passed a shuffled map](#checks-that-passed-a-shuffled-map) | They did not at first: 1.153 cm² got through, because the later steps still used the real map. With everything shuffled 0.000 cm² came out. | worked in part | once |
| 7.17 | [The scan as judge of turn numbers](#the-scan-as-judge-of-numbers) | No: it saw a sheet that isn't there in 12 to 16 % of the first and found the one that is there in only about 50 % of the second. | did not work | once |
| 7.18 | [Two readings thrown out](#two-readings-thrown-out) | Both rounds were thrown out. In one it passed only 7 of 10 good tiles and caught 3 of 10 bad ones, in the other it passed 5 of 10 good ones. | test was faulty | void |
| 7.19 | [A check that a strip lies on its sheet](#does-a-strip-lie-on-its-sheet) | Neither rule did both. The first caught 34 of 40 moved strips (95 % asked). The second caught 40 of 40 and 38 of 40, but passed only 6 and 7 of 20 good strips. | did not work | once |
| 7.20 | [A layer counter that could not be tested](#a-counter-without-a-truth) | There were none: 60 000 tries gave no pair one turn apart in the same piece. On a made-up stack the counter was right in 200 of 200 cases, but that proves nothing for the scan. | test was faulty | void |
| 7.21 | [A layer linker and what its score left out](#a-linker-scored-by-its-own-yardstick) | Its score holds: 0 of 116,620 points wrong. But it never looks at touching sheets. With those, 286 points lay on the neighbouring sheet. On stacks like PHerc 0211 it links only about 0.25 to 0.35 of the layers. | worked in part | once |
| 7.22 | [AI judges look at cuts through the sheets](#ai-judges-on-cross-sections) | No. In one set it named 4 of 10 known neighbours rightly, in the other 2 of 10, and none of the 6 left-out sheets in either. So its other answers were not used. | test was faulty | void |
| 7.23 | [Attack a counting rule with made-up stacks](#attacks-on-a-counting-rule) | It broke. A lump of debris gave a false extra turn in 52 % of the cases, a glued double sheet in 100 %. Across a contact 538 of 2,250 certified steps were wrong. The repaired rule made no mistake, but kept silent on 94.8 to 100 % of the columns. | did not work | once |
| 7.24 | [Find two sheets under one number](#two-sheets-under-one-number) | In part. The numbering in use had 0.1263 such spots, one built from links alone 0.3800, which had merged many turns. A whole piece that is one turn off is not seen. | worked in part | once |
| 7.25 | [When two tracing tools disagree, who slipped?](#when-two-tracing-tools-disagree) ◊ | Neither. In all 43 both had touched one long piece of HerculeX that lies on several sheets, and we had given the number to the whole piece. In 35 of 43 the two traces never met at all. | worked in part | first look |
| 7.26 | [Where our own turn numbers disagree with themselves](#where-our-own-numbers-disagree) ◊ | Not surely. In the squeezed parts 10 to 54 % of the points had two different numbers. Where the two agreed the net told missed turns from single ones with 0.966 (half is guessing), where they disagreed often with 0.789. | worked in part | first look |
| 7.27 | [A bright line as a warning of a missed sheet](#a-bright-line-between-two-sheets) ◊ | It caught 213 of 224 pairs with a sheet between them (95.1 %), but also raised a false alarm on 76 of 250 true neighbours (30.4 %). At most 20 % was allowed, so it was used only as a hint to look again. | did not work | once |
| 7.28 | [A second program for the short steps outward](#the-same-step-written-twice) ◊ | All 307 steps that could be judged were right. Different starts never contradicted each other in the order of the sheets they implied (0 conflicts). | worked in part | once |
| 7.29 | [An alarm for two sheets with one number](#two-sheets-with-one-number) ◊ | Both goals were missed. One of the two known mistakes slipped through, because only 3 pairs could be compared there. In the older rounds it held back 1,314 of 83,940 points (1.57 %), all of them in one piece of one round, where at most 1 % of a round was allowed; that piece was most likely a true mistake. | did not work | once |
| 7.30 | [Can the layers between two sheets be counted by eye?](#counting-layers-by-eye) | The first was sure of 3 counts, called 21 likely and 15 unsure, and couldn't read 1. The doubt was always the same: two bright lines 4-6 voxels apart may be the two fibre layers of one sheet or two thin sheets, while whole sheets lie about 9-13 voxels apart. | not shown | first look |
| 7.31 | [Old turn number or new one: asking the neighbours](#old-number-or-new-number) ◊ | The neighbours decided for the new number on some pieces, for the old one on others, and on some for neither; one wrong number had been accepted several rounds before. On pieces with a sure number the ladder gave that number back at 339, 300 and 273 of 400 points. | worked in part | first look |
| 7.32 | [What the neighbours say about a turn number](#what-the-neighbours-say) ◊ | Of 4,034 pieces the neighbours confirmed the true number in 0.496 (0.820 if large pieces count more). A number one turn too low or too high was confirmed in 0.053 and 0.063. In the outer turns there are hardly any sure neighbours to ask (coverage 3%). | worked in part | first look |
| 7.33 | [Where two overlapping slabs disagree on the number](#where-overlapping-slabs-disagree) ◊ | Only 11 of the 105 places could be decided, and 3 of those stayed contested. At 17 places each slab's neighbours back their own number, so there the surroundings are shifted as a whole. In the control the rule was wrong in 13 of 678 decisions (1.9%). | worked in part | once |
| 7.34 | [One disputed piece where every inner check agrees](#one-disputed-piece) | Undecided. All 288 neighbour pairs and all 825 ties to the next slab fit our number. But in the scan the piece breaks into parts with gaps of about 80-90 voxels just where the number was carried on, so our number may be wrong beyond the break. | not shown | first look |
| 7.35 | [Can judges see whether the centre line is right?](#is-the-centre-line-in-the-core) | Only roughly. Marks moved far away were seen, 4 of 4 in one round, but of the marks moved by 60 to 120 voxels 4 of 6 were called right in another. Two fresh judges called only 4 and 5 of 23 pictures right, where an earlier judge had been much less strict. | did not work | once |
| 7.36 | [Checking turn numbers with two fresh tracings](#two-fresh-tracings-as-check) ◊ | Where both tracings agreed, they were right on all 19,129 points of 7 slabs that had not been used to build the check. But 16.1 % of the numbers under test were flagged, and 5 % had been allowed, so the check missed its bar. | worked in part | once |
| 7.37 | [Four fresh tracings against planted errors](#four-fresh-tracings-planted-errors) ◊ | Of the planted errors that two agreeing tracings reached 99.87 % were flagged, and none of all 55,953 was confirmed. But only 97.71 % of the numbers that two tracings agreed on were right, and 99.5 % had been asked for. Tracings from the same side share their mistakes (96.81 % right), those from opposite sides hardly do (99.964 %). | worked in part | once |
| 7.38 | [The same check one ring further out](#fresh-tracings-one-ring-further) | No. On the flat sides of the roll they agreed on 19-50 % of what both had numbered, and each reached only 0.2-3.5 % of the surface. | did not work | first look |
| 7.39 | [There and back again proves nothing](#there-and-back-proves-nothing) ◊ | No. In one group all 53 chains came back to their start, and 4 of them were wrong. | did not work | once |
| 7.40 | [A band of errors that were none](#errors-that-were-only-a-convention) ◊ | In that band 12,599 points were 99.8 % wrong, all by one turn in the same direction. Our numbering begins a new turn a few degrees earlier there than the other count, sheet by sheet. So it was a matter of where a turn begins, not a mistake. | test was faulty | once |
| 7.41 | [Do wrong links look different in the scan?](#do-wrong-links-look-different) ◊ | No. The pieces lie 0.7 voxels apart at wrong links and 0.4 at right ones, and the layer is 8 and 7 voxels wide. | did not work | once |
| 7.42 | [A test inside known ground flatters the numbers outside](#a-test-inside-known-ground) | One step from known ground the check flagged 0.02 of the test pieces but 0.34 of the new ones; at nine and more steps it was 0.29 against 0.95. Only 0.023 of the pieces kept that far out could be checked at all. We then left out whole edges of the known ground to copy the situation, and too few pieces matched it to score anything. | test was faulty | once |
| 7.43 | [An order check that also fails right pieces](#an-order-check-that-fails-right-pieces) | The seven groups held 139,456 points, 50.5 % of the new layer. In the one check we could take apart fully all 14 failing pairs were ties, two groups with the same number, and none was reversed. On trusted pieces 53 of 150 failed, and only 2 of 150 once the points of one sheet were pooled. | test was faulty | once |
| 7.44 | [Rules that should notice two sheets in one cell](#notice-two-sheets-in-one-cell) ◊ | No rule passed. The best catcher found 98.67 % of the doubled cells but threw away 32.09 % of the good ones. The best gentle rule lost 0.69 % and caught 82.50 %. | did not work | once |
| 7.45 | [Thickness measured along the ray and across the sheet](#measure-thickness-across-the-sheet) | On one side of the slab, near the middle of PHerc 0211, 49 % of the map looked doubled along the ray, but 22 % across the sheet. The sheets there stood 48 degrees off the ray, by the median. | worked in part | first look |
| 7.46 | [When two starting points agree on a wrong number](#two-starts-agree-on-a-wrong-number) ◊ | No. All 26 kept parts with the same wrong number when they were cut finer. 7 of them had at least two starting pieces, which agreed on it, so the rule would have caught 0 of these 7. | did not work | once |
| 7.47 | [Is the check wrong, or are the numbers?](#is-the-check-wrong-or-the-numbers) ◊ | On careful ground 1.5 to 2.6 % of the pairs disagreed. On best-guess ground it was 35 to 41 % in the middle zone and 46 to 62 % further out, and in many of these pairs two real neighbouring sheets carried the same number. So most of the fault lies with the numbers. | worked in part | once |
| 7.48 | [Too little known ground to test the upper part](#too-little-ground-to-test-the-upper-part) ◊ | There were 192 in all, while the test needed 200 in each of its classes; at most 179 fell into one. So no test was possible and these numbers were not used. | stopped | once |
| 7.49 | [A loop check that cannot fail](#a-loop-check-that-cannot-fail) | Only 1,172 of 548,316 loops stayed open. But the links were built from the counts of the tracer itself, so nearly every loop closes by construction. One group with 91.6 % of the pieces carried one and the same number over many turns. | test was faulty | withdrawn |
| 7.50 | [A test bed with planted numbering errors](#a-test-bed-with-planted-errors) ◊ | The test bed gives the same files on every run, and later rules were judged on it. Without false links the majority mended every planted error. With a share of 0.05 false links it mended 148 of 341 and 0.151 of its numbers were wrong; with 0.15 it was 59 of 346 and 0.336. | worked | once |
| 7.51 | [Certificates that avoid doubtful links](#certificates-without-doubtful-links) ◊ | With a share of 0.15 false links 9 of 305 certificates were wrong, with the net 0 of 278. That was still too few cases for our bar: the error could be as high as 1.318 %, and 1 % was allowed. | not shown | once |
| 7.52 | [Checking finished surfaces against their neighbours](#check-finished-surfaces-by-neighbours) | Of 384 surfaces with 326.32 cm², 99 were moved and 285 with 236.94 cm² stayed. For 152 outer surfaces the check had no way to judge. | worked in part | once |
| 7.53 | [Columns of writing as a check on turn numbers](#columns-of-writing-as-a-check) | The check could not be used. The maps gave it 0 places to start from. | built, never tested | first look |
| 7.54 | [Do links close when one goes round the roll?](#do-loops-round-the-roll-close) | Of 1,116 loops that go right round the roll 763 did not close; with the strictest choice of links it was 186 of 652. Among loops of sure pieces only, 1,100 of 6,894 failed at first and 84 of 4,550 at the end. | did not work | once |
| 7.55 | [No flag is not the same as a pass](#no-flag-is-not-a-pass) | The check could not judge a single one, because it reads known ground only. An older rule, "no flag means fine", would have passed all 30 without measuring anything. A report on the new numbers themselves went from 38 to 536 disagreeing pairs of 2,015. | did not work | once |
| 7.56 | [Are the flags of the neighbour check only noise?](#are-the-flags-only-noise) | It cannot tell: a planted error in one narrow sector was cleared in 0.382 of the cases. With moved borders 16 of 120 flags vanished, and 12.97 would have vanished by chance alone. | not shown | once |
| 7.57 | [Links between slabs as a check of turn numbers](#links-between-slabs-as-a-check) ◊ | Without planted errors 0 of 547 pieces were flagged. With them all 271 shifted pieces were flagged, but also 328 of 823 right ones: a flag marks the link, not the end that is wrong. | worked in part | once |
| 7.58 | [Links in place of a check that has no pairs](#links-instead-of-the-check) ◊ | 1 of 144 regions got a wrong number, so the error could be as high as 5.05 %, where 1.81 % was allowed. The wrong one rested on two links with the same mistake, and one of them came from the region itself. | did not work | once |
| 7.59 | [More neighbour pairs make the check worse](#more-pairs-for-the-neighbour-check) ◊ | All three mixes raised more false flags: 2.48 to 4.58 % of the known pieces, against 1.81 % for the old check. The old check stayed. | did not work | once |
| 7.60 | [One strip with two numbers where slabs overlap](#one-strip-with-two-numbers) ◊ | We found 156 such pieces, all in the overlaps of two slabs, and 143 of them were one turn apart. In the two we followed, the piece was numbered rightly on its main part and wrongly on a thin tip inside the overlap. | worked in part | once |
| 7.61 | [Pooling short pieces so that they can be checked](#pool-short-pieces-to-judge-them) ◊ | On known ground 133 pooled groups could be judged and 1 was flagged falsely; to meet our bar 294 would have been needed. On the whole scroll 19,990 more pieces could then be judged, and 17,799 of them were flagged. | not shown | once |
| 7.62 | [Taking out strips a scroll-taught model had helped with](#strips-made-with-a-scroll-taught-model) ◊ | Of 7,835,718 points with a sure number 1,234,767 went, 15.8 %. Where the same papyrus had also been traced without that model, the turn number was the same in 99.4 to 99.6 % of the cases. | worked in part | once |
| 7.63 | [A thinner map looks separated without being so](#a-thinned-map-looks-separated) | Thinning alone took the merge rate from .792 to .003, while the covered share of the gaps went only from .040 to .118. So a low merge rate alone proves nothing. | did not work | once |
| 7.64 | [No good ground to test whole laid surfaces](#no-ground-to-test-surfaces) | It never got that far. The plan needed 3, 5 and 5 good tiles; the draw gave 3, 3 and 1. Even a check without mistakes could have judged at most about 115 of 699.6 cm², because the sheets lie so close. | did not work | twice |
| 7.65 | [Checking the sheet round one single place](#close-check-of-one-place) | On PHerc 0139 it let 83 % of the good places pass (bar .70) and dropped 96 to 100 % of the planted jumps. On PHerc 0211 only 4 of 200 random places passed. | worked in part | once |
| 7.66 | [Close layers were halves of one sheet, not two](#close-layers-were-one-sheet) | The peaks lie 8 to 9 voxels apart, whole sheets 16 to 18. So most of these peaks were the two layers of one sheet, and the shares of touching sheets built on them don't hold. | test was faulty | once |
| 7.67 | [Does our surface builder notice a wrong turn?](#does-the-builder-notice-a-wrong-turn) | Often it does: 99 %, 81 % and 47 % of the wrong cells that it kept hung together with right surface. | did not work | once |
| 7.68 | [How much papyrus did our tracing really miss?](#how-much-papyrus-did-we-really-miss) | A third to a half of it holds: .50 [.42, .60] or .40 [.33, .49], by two values for the usual distance of sheets, about 260 to 330 cm². At two thirds of the places nothing is missing. | worked in part | once |
| 7.69 | [How often do our surfaces hop to the next sheet?](#how-often-do-our-surfaces-hop) | In .8 % of the answered pairs [.5, 1.1] the two points lie on different sheets. Where the surface between them has hardly any holes it is .1 %, elsewhere 4.9 %. | worked in part | once |
| 7.70 | [The same check on the pieces we read](#how-often-do-the-pieces-we-read-hop) | On the pieces it is 1.2 % of the answered pairs [1.0, 1.4], but only half of all pairs get an answer. On the new surfaces it is .66 % [.52, .81], and of 100 squares of 5.2 mm there 14 % [9, 21] hold such a hop. | worked in part | twice |
| 7.71 | [The same check without traced neighbours](#close-check-without-neighbours) | Practice only: 41 of 57 good places passed, and 267 of 268 planted jumps were dropped. Where the map itself draws the jump the walks dropped only 111 of 127. | stopped | first look |
| 7.72 | [A test of sheet joining that was too kind](#joining-test-that-was-too-kind) | Our own test said 1.4 and 6.2 % wrong. The harder one gave 5 to 24 %, and 44 % where a sheet really ends (5 cases). | test was faulty | once |
| 7.73 | [A rule against doubles threw out the next turn](#a-rule-that-threw-out-the-next-turn) | No. The next turn lies only 12.5 voxels away, so the rule took it for the same papyrus and threw out 21.6 to 28 cm² of it, by three counts. | test was faulty | twice |
| 7.74 | [Is our measure of a sheet's depth fair?](#is-our-measure-of-depth-fair) | Its yes can be trusted, its no can't. It passed 0 of 7 sheets of PHerc 0841 and 5 of 12 of PHerc 0009B; with wrong depths it passed 0 of 26. | worked in part | once |
| 7.75 | [Can a program notice that its sheet has slipped?](#can-a-program-notice-a-slip) | None worked. The greys found 2 of 100 real jumps, the four quarters 0 of 2. The neighbours raised the alarm at every right square too, and the second sheet met the first although the first had slipped. | did not work | once |
| 7.76 | [Do good halves of a square stay on one turn?](#do-good-halves-stay-on-one-turn) | Can't tell. By our own rule only 6 of 15 places held. But at four of the others the two published turns lie on one another, and if these count as holding it is 10 of 15. | not shown | twice |
| 7.77 | [When a program agrees with itself](#when-a-program-agrees-with-itself) | Neither check sees an error. The way back met the start sheet on 20 of 20 patches, on every wrong one too. On one patch the tiles agreed on .98 of the points although only .60 of the points were right. | did not work | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="a-score-a-perfect-fit-cannot-reach"></a>
### 7.1 A score that a perfect fit can't reach

*22 and 23 November 2026 · test was faulty · counted: once*

**Question.** What does our own score give to a perfect fit?

**What we did.** We fed the hand-traced sheets of PHerc 0139 back in as if they were a fit. Their turns were cut at another angle than the fitter cuts them.

**Result.** Only 65.9 %, where 100 % was expected. Other cuts gave 54.1 and 74.2 %. We changed the score.

**Limits.** It concerns our score, not the fitter.

**For others.** Give the perfect answer to a score first. If it doesn't get full marks, mend the score.

<a id="an-alarm-for-wrong-sheets"></a>
### 7.2 An alarm for surfaces off their sheet

*23 November 2026 · did not work · counted: once*

**Question.** Can the depth profile of the scan warn that a surface has left its sheet?

**What we did.** The alarm was tried on surfaces of known quality, among them a published sheet that is known to be good.

**Result.** No: it went off on 77.4 % of the good sheet, where 25 % was the limit.

**Limits.** One published sheet.

**For others.** Try an alarm on good sheets first.

<a id="picking-the-good-parts-of-a-fit"></a>
### 7.3 Can a fit tell where it is right?

*22 and 23 November 2026 · did not work · counted: once*

**Question.** Is there a sign, without any truth, that tells the right parts of a spiral fit from the wrong ones?

**What we did.** Four such signs were tried on a fit of PHerc 0139 and checked with the hand-traced sheets, with shuffled controls.

**Result.** No. They gave areas under the curve of 0.484 to 0.530, and guessing gives 0.50. With better labels the best one, whether the number of sheets agrees, reached 0.596.

**Limits.** One fit of one scroll.

<a id="where-the-missing-quarter-goes"></a>
### 7.4 Where the missing quarter goes

*24 November 2026 · worked in part · counted: once*

**Question.** Why does a quarter of a published sheet lie more than 3 voxels from our surface?

**What we did.** Every missed point of a published sheet of PHerc 0343 was put into one of five classes.

**Result.** Of 26.1 % missed, 15.1 % lay on the right turn but too far off, 8.2 % on a wrong turn, 1.4 % where two turns fell together and 1.2 % where nothing was.

**Limits.** Measured against one published sheet of PHerc 0343.

**For others.** Sort the misses by cause before choosing what to mend.

<a id="a-measure-that-shuffled-values-beat"></a>
### 7.5 A measure that shuffled values beat

*25 November 2026 · test was faulty · counted: once*

**Question.** Can a small learned model move our surface closer to the published sheet?

**What we did.** A model learned from the scan how far to move each point on PHerc 0343. As a control its moves were shuffled among the points.

**Result.** It raised the share within 3 voxels from 82.4 to 86.4 %. But shuffled moves gave 93.8 %, so the measure rewards scatter and proves nothing.

**Limits.** Measured against one published sheet of PHerc 0343.

**For others.** Run every gain once more with shuffled values.

<a id="why-a-fifth-is-missed"></a>
### 7.6 Why a fifth of a known sheet is missed

*25 November 2026 · worked in part · counted: once*

**Question.** Why does no grown sheet lie within 3 voxels of a fifth of a published sheet?

**What we did.** Each of the 68,023 points of the sheet was traced back to a cause.

**Result.** 15,129 points were missed. Most of them, 17.41 % of all points, have a patch 3 to 9.5 voxels away; for 3.85 % the public map shows no sheet.

**Limits.** Measured against one published sheet of PHerc 0343.

<a id="a-program-that-finds-crossings"></a>
### 7.7 A program that finds crossings

*26 November 2026 · did not work · counted: once*

**Question.** Can simple picture measures replace the look at each tile for sheets that cross?

**What we did.** A program with three measures was set on a first batch of tiles, frozen, and tried once on a second one.

**Result.** No: it found 0.6 of the clear crossings and flagged 0.43 of all tiles. Over all faults its area under the curve was 0.565.

**Limits.** The second batch held few clear crossings. The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="a-score-that-only-saw-the-easy-ground"></a>
### 7.8 A score that only saw the easy ground

*26 November 2026 · test was faulty · counted: once*

**Question.** Does a score over numbered ground say how good a numbering is?

**What we did.** One numbering covered only part of the sheets. We scored it on the ground it had numbered and then on all ground.

**Result.** No. On its own ground it had 0.783 to 0.932, on all ground 0.075 to 0.174.

**Limits.** One slab of PHerc 0211.

**For others.** Always say how much ground a score covers.

<a id="does-the-ai-judge-repeat-itself"></a>
### 7.9 Does the AI judge repeat itself?

*26 November 2026 · worked in part · counted: once*

**Question.** Does an AI model give the same verdict when it sees the same tile again?

**What we did.** Some tiles were slipped in twice without telling it, and later a set it had passed was read again.

**Result.** Nearly always: repeated tiles got the same answer (39 pass, 1 fail, both times). In the new reading 28 passes (1.5 %) turned into crossings.

**Limits.** Repeating itself is not the same as being right.

<a id="rays-that-slip-through-diagonals"></a>
### 7.10 Rays that slip through diagonal lines

*26 November 2026 · worked in part · counted: once*

**Question.** Why do counts along a ray sometimes miss a sheet that the map clearly shows?

**What we did.** A thin line of pixels that runs diagonally has gaps through which a ray can slip. We split such lines when counting.

**Result.** It happened at 7 of 60 judged pairs. With the mend 8.5, 2.2 and 6.9 % more steps came to light in the inner, middle and outer third.

**Limits.** One slab of PHerc 0211.

**For others.** When you count lines in a thinned picture, make them thick enough that no ray slips through.

<a id="which-counter-can-be-trusted"></a>
### 7.11 Which counter of sheets can be trusted?

*26 November 2026 · did not work · counted: once*

**Question.** Which program counts the sheets between two points as an eye would?

**What we did.** An AI model judged 60 pairs of points by eye before it saw any count. Then three programs counted them.

**Result.** None well enough. The usual count agreed at 0.651, a finer one at 0.198, and the phase of the Lasagna waves at 0.728.

**Limits.** An AI model's eye is the truth here, and it was unsure at more than half of the pairs.

**For others.** Before a counter judges others, judge the counter.

<a id="a-jump-check-that-misses-slow-slides"></a>
### 7.12 A jump check that misses slow slides

*26 and 27 November 2026 · test was faulty · counted: once*

**Question.** Does our check for jumps between sheets find every slip?

**What we did.** We planted slips of one sheet into a good surface, once as a sharp step and once as a ramp over a few cells.

**Result.** Only the sharp ones: a step of 13.5 vox gave 20 alarms, a ramp to the next sheet gave 0.

**Limits.** Planted slips.

**For others.** Plant the slow error too when you test a check.

<a id="passing-tiles-without-a-look"></a>
### 7.13 Passing tiles without a look

*27 November 2026 · did not work · counted: once*

**Question.** Can consistency checks alone pass tiles safely, without anybody looking?

**What we did.** A score of all our checks was compared with the AI judge's verdicts on 3,924 tiles, slab by slab.

**Result.** No: at the safety we wanted it could pass only 10 of 3,924 tiles. The area under the curve was 0.751.

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="which-of-two-numberings"></a>
### 7.14 Which of two numberings is right?

*27 November 2026 · not shown · counted: once*

**Question.** If two methods number the same slab differently, can counting the sheets between turns decide between them?

**What we did.** In one slab we compared the numbers from a spiral fit with those from our tracer. Two programs counted the sheets between neighbouring turns at 4000 pairs.

**Result.** Leaning, not decided: the counts agreed with the tracer at 0.723 of the pairs and with the fit at 0.646. The gap of 0.077 was under the 0.10 we had set.

**Limits.** The inner half of one slab. The counts themselves are often wrong by one.

**Later.** A day later the fault was traced to extra turns in the fit; see neighbours-two-numbers-apart.

<a id="a-small-net-that-sorts-tiles"></a>
### 7.15 A small net that sorts tiles

*28 November 2026 · worked in part · counted: once*

**Question.** Can a small net learn from the judge's verdicts which tiles cross to another sheet?

**What we did.** It learned on all slabs but one and was tried on that one, in turn. A second copy learned on shuffled verdicts.

**Result.** Better than the checks: 0.874, shuffled 0.509. It could throw out 47 tiles safely, but pass none.

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof. It saved almost no looks.

<a id="checks-that-passed-a-shuffled-map"></a>
### 7.16 Checks that passed a shuffled map

*28 November 2026 · worked in part · counted: once*

**Question.** Do our quality checks stop sheets that were grown on a senseless map?

**What we did.** We shuffled the surface map, grew sheets on it and ran the normal chain. Then we shuffled it in the later steps too.

**Result.** They did not at first: 1.153 cm² got through, because the later steps still used the real map. With everything shuffled 0.000 cm² came out.

**Limits.** One shuffle, one slab.

**For others.** A senseless input must be senseless in every step, or you test only the first one.

<a id="the-scan-as-judge-of-numbers"></a>
### 7.17 The scan as judge of turn numbers

*28 November 2026 · did not work · counted: once*

**Question.** Can a count of bright bands in the scan decide whether two neighbours have the right numbers?

**What we did.** The count was tried where the answer was known, on neighbours and on pairs with one sheet between them.

**Result.** No: it saw a sheet that isn't there in 12 to 16 % of the first and found the one that is there in only about 50 % of the second.

**Limits.** PHerc 0211 only.

<a id="two-readings-thrown-out"></a>
### 7.18 Two readings thrown out

*27 and 28 November 2026 · test was faulty · counted: void*

**Question.** Can tiles that were called unclear be settled by a second look?

**What we did.** An AI model read them again, with known good and known bad tiles mixed in.

**Result.** Both rounds were thrown out. In one it passed only 7 of 10 good tiles and caught 3 of 10 bad ones, in the other it passed 5 of 10 good ones.

**Limits.** An AI model as judge.

**For others.** Mix known tiles into every reading, and drop the reading if they fail.

<a id="does-a-strip-lie-on-its-sheet"></a>
### 7.19 A check that a strip lies on its sheet

*29 November 2026 · did not work · counted: once*

**Question.** Can the brightness of the scan alone show whether a strip lies on its sheet or half a layer beside it?

**What we did.** Two rules: is the brightest layer at the strip's own depth, and is that depth brighter than both sides. Good strips had to pass, and the same strips moved by half a layer had to fail.

**Result.** Neither rule did both. The first caught 34 of 40 moved strips (95 % asked). The second caught 40 of 40 and 38 of 40, but passed only 6 and 7 of 20 good strips.

**Limits.** Two tall slabs. Some of the "good" strips may lie off their sheet themselves.

**For others.** Move your own strips by half a layer and see whether your quality check notices.

<a id="a-counter-without-a-truth"></a>
### 7.20 A layer counter that could not be tested

*29 November 2026 · test was faulty · counted: void*

**Question.** Is a count of the layers between two sheets, straight in the scan, right often enough to confirm a join?

**What we did.** The truth was to come from pieces that go once round and meet themselves one turn further. We looked for such pairs in one slab.

**Result.** There were none: 60 000 tries gave no pair one turn apart in the same piece. On a made-up stack the counter was right in 200 of 200 cases, but that proves nothing for the scan.

**Limits.** No accuracy on real papyrus exists from this try.

**For others.** Check that the truth you need exists before you write the test.

<a id="a-linker-scored-by-its-own-yardstick"></a>
### 7.21 A layer linker and what its score left out

*29 November 2026 · worked in part · counted: once*

**Question.** Is a program that links bright layers through a block of scan free of errors, as its own score says?

**What we did.** On made-up stacks its own score found no wrong point. We ran it again, scored the places it had left out as well, where two sheets touch, and tried stacks as faint and noisy as PHerc 0211.

**Result.** Its score holds: 0 of 116,620 points wrong. But it never looks at touching sheets. With those, 286 points lay on the neighbouring sheet. On stacks like PHerc 0211 it links only about 0.25 to 0.35 of the layers.

**Limits.** Made-up stacks. It was never used to number the scroll.

**For others.** Ask what a score leaves out. Here it left out the only hard places.

<a id="ai-judges-on-cross-sections"></a>
### 7.22 AI judges look at cuts through the sheets

*29 November 2026 · test was faulty · counted: void*

**Question.** Can an AI judge see in a small cut of the scan whether there is one more sheet between two marked ones?

**What we did.** The judge saw numbered cut-outs. Among them were known neighbours, pairs with a sheet left out on purpose, and bare air.

**Result.** No. In one set it named 4 of 10 known neighbours rightly, in the other 2 of 10, and none of the 6 left-out sheets in either. So its other answers were not used.

**Limits.** One judge, small cut-outs.

**For others.** Always mix in cases you know. Without them we would have believed the answers.

<a id="attacks-on-a-counting-rule"></a>
### 7.23 Attack a counting rule with made-up stacks

*29 November 2026 · did not work · counted: once*

**Question.** Does a rule that counts layers with a kind of proof still hold when the stack is nasty?

**What we did.** The rule labels each layer by its brightness and by how clearly it stands out. We fed it made-up stacks: debris between sheets, a glued double sheet, a layer missing in a few columns, two sheets touching.

**Result.** It broke. A lump of debris gave a false extra turn in 52 % of the cases, a glued double sheet in 100 %. Across a contact 538 of 2,250 certified steps were wrong. The repaired rule made no mistake, but kept silent on 94.8 to 100 % of the columns.

**Limits.** Made-up stacks only.

**For others.** Before you trust a rule with a proof, build the case its premise forbids and see what it says.

<a id="two-sheets-under-one-number"></a>
### 7.24 Find two sheets under one number

*29 November 2026 · worked in part · counted: once*

**Question.** Can a wrong numbering be seen without knowing the truth?

**What we did.** If two sheets carry the same number at the same spot, one number is wrong. We counted such spots for several numberings of one tall slab.

**Result.** In part. The numbering in use had 0.1263 such spots, one built from links alone 0.3800, which had merged many turns. A whole piece that is one turn off is not seen.

**Limits.** A low share is needed but proves nothing.

**For others.** Run this check on every numbering. It takes seconds and needs no truth.

<a id="when-two-tracing-tools-disagree"></a>
### 7.25 When two tracing tools disagree, who slipped?

*2 December 2026 · worked in part · counted: first look*

**Question.** If two tracing tools give the same spot two turn numbers, which of them has slipped?

**What we did.** The Challenge team's neural sheet tracer and VC3D's grower had each traced many turns. We took the 43 pairs of traces, one from each tool, that shared many numbered points and agreed on none.

**Result.** Neither. In all 43 both had touched one long piece of HerculeX that lies on several sheets, and we had given the number to the whole piece. In 35 of 43 the two traces never met at all.

**Limits.** Traces of PHerc 0211 from inner starts.

**For others.** Give a number only to the points a trace touches, not to the whole piece they belong to.

<a id="where-our-own-numbers-disagree"></a>
### 7.26 Where our own turn numbers disagree with themselves

*2 December 2026 · worked in part · counted: first look*

**Question.** Is our own careful numbering right at the places where the surface map misses a turn?

**What we did.** Neighbouring slabs overlap, so many points have two numbers, found separately. We compared them, and then looked at how a net for missed turns does where the two agree and where they don't.

**Result.** Not surely. In the squeezed parts 10 to 54 % of the points had two different numbers. Where the two agreed the net told missed turns from single ones with 0.966 (half is guessing), where they disagreed often with 0.789.

**Limits.** Found after the net had failed on two slabs.

**For others.** Judge a detector only where your truth repeats. The truth is weakest at the very places the detector is for.

<a id="a-bright-line-between-two-sheets"></a>
### 7.27 A bright line as a warning of a missed sheet

*3 December 2026 · did not work · counted: once*

**Question.** Does the brightness of the scan between two traced sheets show that a sheet in between was missed?

**What we did.** For pairs of neighbouring pieces of PHerc 0211 we drew the mean brightness from one to the other and looked for a bright line in between. The limit was set so that at least 95 % of the pairs with a sheet between them are caught. How many false alarms were allowed was fixed beforehand.

**Result.** It caught 213 of 224 pairs with a sheet between them (95.1 %), but also raised a false alarm on 76 of 250 true neighbours (30.4 %). At most 20 % was allowed, so it was used only as a hint to look again.

**Limits.** The limit was set on the same practice pairs.

**For others.** Move both traced sheets onto their own bright line first; many false alarms came from the first sheet itself.

<a id="the-same-step-written-twice"></a>
### 7.28 A second program for the short steps outward

*3 December 2026 · worked in part · counted: once*

**Question.** Does a program written only from the description of the short steps outward come to right answers too?

**What we did.** The short steps outward from a known sheet of PHerc 0211 were written a second time, from the written rule alone, without a look at the first program or its results. A separate checker scored it on practice places.

**Result.** All 307 steps that could be judged were right. Different starts never contradicted each other in the order of the sheets they implied (0 conflicts).

**Limits.** Practice places only, and both programs read the pieces of the same tracer.

**For others.** Have an important rule programmed twice from its text; steps can then be kept only where both programs agree.

<a id="two-sheets-with-one-number"></a>
### 7.29 An alarm for two sheets with one number

*3 December 2026 · did not work · counted: once*

**Question.** Can a program catch it when a newly numbered sheet gets the same number as the sheet beside it?

**What we did.** After each round of numbering in PHerc 0211 the program compared new points with the sure sheet one layer further in or out. If enough pairs had the same number, the piece was to be held back. The two goals were written down first, and older rounds were run through it.

**Result.** Both goals were missed. One of the two known mistakes slipped through, because only 3 pairs could be compared there. In the older rounds it held back 1,314 of 83,940 points (1.57 %), all of them in one piece of one round, where at most 1 % of a round was allowed; that piece was most likely a true mistake.

**Limits.** Small pieces have too few pairs to be judged.

**For others.** Before you set a limit for false alarms, make sure that the old rounds hold no true mistakes.

<a id="counting-layers-by-eye"></a>
### 7.30 Can the layers between two sheets be counted by eye?

*3 December 2026 · not shown · counted: first look*

**Question.** Can an AI model that looks at enlarged cuts of the scan count the sheets between two known pieces?

**What we did.** An AI model got enlarged cuts for 40 pairs of pieces from PHerc 0211 and counted each pair twice, at different heights, without being told the expected number. A second one did the same on a shorter list.

**Result.** The first was sure of 3 counts, called 21 likely and 15 unsure, and couldn't read 1. The doubt was always the same: two bright lines 4-6 voxels apart may be the two fibre layers of one sheet or two thin sheets, while whole sheets lie about 9-13 voxels apart.

**Limits.** The counts were not held against a known answer here. The same model made both passes, so they are not independent.

**For others.** Fix beforehand whether a double line is one sheet or two; the second reader changed that rule in the middle of the work.

<a id="old-number-or-new-number"></a>
### 7.31 Old turn number or new one: asking the neighbours

*3 December 2026 · worked in part · counted: first look*

**Question.** When two versions of our numbering differ on a piece, can its neighbours decide which one is right?

**What we did.** After one round of work on PHerc 0211 some points had two different turn numbers. For each piece we listed the sheets inside and outside it with their numbers, along rays in the scan and in the surface map, and looked which number fits the ladder.

**Result.** The neighbours decided for the new number on some pieces, for the old one on others, and on some for neither; one wrong number had been accepted several rounds before. On pieces with a sure number the ladder gave that number back at 339, 300 and 273 of 400 points.

**Limits.** A handful of pieces, judged by an AI model.

**For others.** Check a new number against the sheets on both sides; one that a sure neighbour already has needs a second look.

<a id="what-the-neighbours-say"></a>
### 7.32 What the neighbours say about a turn number

*3 December 2026 · worked in part · counted: first look*

**Question.** How often do the sheets inside and outside a piece confirm its number, and how often a wrong one?

**What we did.** For pieces of PHerc 0211 with a sure number we took the number away and let the sure sheets on both sides predict it. We also asked for numbers that were one turn too low or too high.

**Result.** Of 4,034 pieces the neighbours confirmed the true number in 0.496 (0.820 if large pieces count more). A number one turn too low or too high was confirmed in 0.053 and 0.063. In the outer turns there are hardly any sure neighbours to ask (coverage 3%).

**Limits.** It was measured on sure pieces and may be weaker on unsure ones.

**For others.** A yes from the neighbours is worth something, a no very little: small pieces with the right number are often not confirmed.

<a id="where-overlapping-slabs-disagree"></a>
### 7.33 Where two overlapping slabs disagree on the number

*3 December 2026 · worked in part · counted: once*

**Question.** Where two overlapping slabs give the same papyrus different numbers, can the neighbours say which is right?

**What we did.** In PHerc 0211 105 small places had two sure numbers, one from each of two overlapping slabs. For each place we asked the sheets on both sides, in both slabs, which number fits. Places without a quarrel, with a made-up wrong number, served as a control.

**Result.** Only 11 of the 105 places could be decided, and 3 of those stayed contested. At 17 places each slab's neighbours back their own number, so there the surroundings are shifted as a whole. In the control the rule was wrong in 13 of 678 decisions (1.9%).

**Limits.** Real mistakes are harder than the made-up ones of the control.

**For others.** A quarrel between two slabs is seldom one wrong piece; often a whole neighbourhood is a turn off, and no local check can see that.

<a id="one-disputed-piece"></a>
### 7.34 One disputed piece where every inner check agrees

*4 December 2026 · not shown · counted: first look*

**Question.** Our climb and an older reference differ by one turn on a long piece: which one is right?

**What we did.** The piece lies near a fold of PHerc 0211. We checked the climb's number against all neighbours, against the next slab and against public sheets, and looked at the piece in the scan.

**Result.** Undecided. All 288 neighbour pairs and all 825 ties to the next slab fit our number. But in the scan the piece breaks into parts with gaps of about 80-90 voxels just where the number was carried on, so our number may be wrong beyond the break.

**Limits.** The older reference is itself unsure, and no public sheet touches the piece.

**For others.** Cut a piece where its surface breaks before a number is carried along it; agreement with neighbours doesn't show a shift that all of them share.

<a id="is-the-centre-line-in-the-core"></a>
### 7.35 Can judges see whether the centre line is right?

*4 to 5 December 2026 · did not work · counted: once*

**Question.** Can AI judges tell from pictures whether the centre line runs inside the core of a flattened roll?

**What we did.** AI models judged cuts through PHerc 0211 with the centre line marked, in five rounds. Some marks had been moved away on purpose, and the judges did not know which.

**Result.** Only roughly. Marks moved far away were seen, 4 of 4 in one round, but of the marks moved by 60 to 120 voxels 4 of 6 were called right in another. Two fresh judges called only 4 and 5 of 23 pictures right, where an earlier judge had been much less strict.

**Limits.** One scroll, and only places where its core is pressed flat. The judges were AI models, not people. The numbers come from our notes of those days.

**For others.** Put controls close to the right place too, not only far away from it.

<a id="two-fresh-tracings-as-check"></a>
### 7.36 Checking turn numbers with two fresh tracings

*5 December 2026 · worked in part · counted: once*

**Question.** Can two new tracings of the same ground check the numbers of the outer turns?

**What we did.** The public tracer HerculeX (Adam Betka) ran again on slabs shifted by half a step to either side. From known ground each tracing counted outward by itself. A number was confirmed if both gave it, and flagged if one spoke against it.

**Result.** Where both tracings agreed, they were right on all 19,129 points of 7 slabs that had not been used to build the check. But 16.1 % of the numbers under test were flagged, and 5 % had been allowed, so the check missed its bar.

**Limits.** Only the nearest of the outer turns; where the flags are, we cannot say which side is wrong. The numbers come from our notes of those days.

**For others.** Ask for two agreeing witnesses to reject a number too, not only to confirm it.

<a id="four-fresh-tracings-planted-errors"></a>
### 7.37 Four fresh tracings against planted errors

*5 December 2026 · worked in part · counted: once*

**Question.** Does the check get better with four tracings instead of two?

**What we did.** Each slab was traced four times, at four shifts. A separate checker had planted shifts of one turn among the numbers, and the program did not know where.

**Result.** Of the planted errors that two agreeing tracings reached 99.87 % were flagged, and none of all 55,953 was confirmed. But only 97.71 % of the numbers that two tracings agreed on were right, and 99.5 % had been asked for. Tracings from the same side share their mistakes (96.81 % right), those from opposite sides hardly do (99.964 %).

**Limits.** The difference between the sides was seen after the count, so it is a hint. The numbers come from our notes of those days.

**For others.** A new run of a tool is a new witness only if it sees other ground.

<a id="fresh-tracings-one-ring-further"></a>
### 7.38 The same check one ring further out

*5 December 2026 · did not work · counted: first look*

**Question.** Do fresh tracings still agree with each other one ring further out?

**What we did.** On three slabs we let the four tracings carry the numbers one ring further. Without any answer key we looked whether tracings from opposite sides give the same number.

**Result.** No. On the flat sides of the roll they agreed on 19-50 % of what both had numbered, and each reached only 0.2-3.5 % of the surface.

**Limits.** Three slabs of one scroll, with one tracer and our own settings. The numbers come from our notes of those days.

<a id="there-and-back-proves-nothing"></a>
### 7.39 There and back again proves nothing

*5 December 2026 · did not work · counted: once*

**Question.** Does a chain of traced pieces that finds its way back to its start carry the right turn number?

**What we did.** We took the chains of pieces from another test of ours, sent them back the way they had come, and compared with the count of right and wrong ones.

**Result.** No. In one group all 53 chains came back to their start, and 4 of them were wrong.

**Limits.** Seen after the count, on one group of chains.

**For others.** Two sheets that were merged by the tracer look the same from both directions.

<a id="errors-that-were-only-a-convention"></a>
### 7.40 A band of errors that were none

*6 December 2026 · test was faulty · counted: once*

**Question.** Why did a narrow band beside one fold look wrong when a new count was held against our numbering?

**What we did.** We looked at the size and place of the errors, piece by piece.

**Result.** In that band 12,599 points were 99.8 % wrong, all by one turn in the same direction. Our numbering begins a new turn a few degrees earlier there than the other count, sheet by sheet. So it was a matter of where a turn begins, not a mistake.

**Limits.** The band was left out of all later counts of this kind.

**For others.** Before you count errors of whole turns, agree on the angle at which a turn begins.

<a id="do-wrong-links-look-different"></a>
### 7.41 Do wrong links look different in the scan?

*6 December 2026 · did not work · counted: once*

**Question.** Can one see in the scan which of the sure links of the net are wrong?

**What we did.** We measured 10 wrong and 48 right links that the net had confirmed: how far the two pieces lie apart in depth, and how wide the bright layer is.

**Result.** No. The pieces lie 0.7 voxels apart at wrong links and 0.4 at right ones, and the layer is 8 and 7 voxels wide.

**Limits.** Ten wrong links are few.

**For others.** Such mistakes need a second witness from elsewhere, not a closer look at the same spot.

<a id="a-test-inside-known-ground"></a>
### 7.42 A test inside known ground flatters the numbers outside

*7 December 2026 · test was faulty · counted: once*

**Question.** Does a test inside known ground tell how good turn numbers are outside it?

**What we did.** We had tested our numbering by leaving out pieces inside the known ground of PHerc 0211. Then we ran one and the same check, do overlapping slabs agree, on those pieces and on the new pieces outside.

**Result.** One step from known ground the check flagged 0.02 of the test pieces but 0.34 of the new ones; at nine and more steps it was 0.29 against 0.95. Only 0.023 of the pieces kept that far out could be checked at all. We then left out whole edges of the known ground to copy the situation, and too few pieces matched it to score anything.

**Limits.** A flag says that two slabs disagree, not which one is wrong.

**For others.** A place kept back inside known ground is easier than the ground outside. Compare the two with a check that needs no key.

<a id="an-order-check-that-fails-right-pieces"></a>
### 7.43 An order check that also fails right pieces

*6 to 7 December 2026 · test was faulty · counted: once*

**Question.** Do checks of the order of sheets find the pieces with a wrong turn number?

**What we did.** A sheet with a higher number must lie further out. Checks of this order had thrown out seven groups of new pieces of PHerc 0211. We took the failures apart without looking at any known number, and tried a check of the same kind on pieces we trusted.

**Result.** The seven groups held 139,456 points, 50.5 % of the new layer. In the one check we could take apart fully all 14 failing pairs were ties, two groups with the same number, and none was reversed. On trusted pieces 53 of 150 failed, and only 2 of 150 once the points of one sheet were pooled.

**Limits.** Some of the ties were one sheet seen twice, others a real clash of two sheets. For most of the seven groups the cause stayed a guess.

**For others.** Treat a tie as a case of its own: two groups with one number may be one sheet seen twice.

<a id="notice-two-sheets-in-one-cell"></a>
### 7.44 Rules that should notice two sheets in one cell

*7 December 2026 · did not work · counted: once*

**Question.** Can a simple rule notice when two sheets were traced into the same small cell?

**What we did.** We took cells with one known sheet and cells into which a program had put a second one. Seven rules looked at how far the points of a cell lie apart, along the ray or across the sheet. The bar was set before: lose at most 2 % of the good cells and catch at least 90 % of the 600 doubled ones.

**Result.** No rule passed. The best catcher found 98.67 % of the doubled cells but threw away 32.09 % of the good ones. The best gentle rule lost 0.69 % and caught 82.50 %.

**Limits.** The doubled cells were made by program. The good cells come from our own careful turn numbers.

**For others.** Measured along the ray, a tilted single sheet looks like two; measured across the sheet, close pairs slip through.

<a id="measure-thickness-across-the-sheet"></a>
### 7.45 Thickness measured along the ray and across the sheet

*7 December 2026 · worked in part · counted: first look*

**Question.** How much of the surface map looks doubled only because we measured at a slant?

**What we did.** We had called a layer of the public surface map (surface-m7) doubled when it was thick along a ray from the middle of the roll. In a crushed roll the sheets stand at an angle to that ray. We measured the same places again straight across the sheet, where doubled means more than 1.6 times as thick as a single sheet.

**Result.** On one side of the slab, near the middle of PHerc 0211, 49 % of the map looked doubled along the ray, but 22 % across the sheet. The sheets there stood 48 degrees off the ray, by the median.

**Limits.** One slab; even the second measure does not prove that two sheets are there.

**For others.** Measure the thickness of a sheet across it, not along the ray.

<a id="two-starts-agree-on-a-wrong-number"></a>
### 7.46 When two starting points agree on a wrong number

*7 December 2026 · did not work · counted: once*

**Question.** Does a turn number become safe if two different starting pieces lead to it?

**What we did.** We went back to 26 pieces that had got a wrong number through chains of overlaps. We asked whether finer parts or a second starting piece would have shown the mistake.

**Result.** No. All 26 kept parts with the same wrong number when they were cut finer. 7 of them had at least two starting pieces, which agreed on it, so the rule would have caught 0 of these 7.

**Limits.** A look back at known mistakes in one part of the scroll.

**For others.** Two starts whose chains run over the same traced ground are one witness, not two.

<a id="is-the-check-wrong-or-the-numbers"></a>
### 7.47 Is the check wrong, or are the numbers?

*8 December 2026 · worked in part · counted: once*

**Question.** Our neighbour check failed most of the outer pieces: is the check wrong, or are the numbers?

**What we did.** Two neighbouring sheets must differ by one turn. We sorted all pairs of neighbours in PHerc 0211 by what was known about their ends: both with a careful turn number, or both with a best guess.

**Result.** On careful ground 1.5 to 2.6 % of the pairs disagreed. On best-guess ground it was 35 to 41 % in the middle zone and 46 to 62 % further out, and in many of these pairs two real neighbouring sheets carried the same number. So most of the fault lies with the numbers.

**Limits.** Careful ground is where sheets lie well apart, so the check had it easier there.

**Later.** A day later a count hinted at the other side: the check failed 0.825 of the outer pieces, while of 371 with a careful number only 10.8 % were wrong.

**For others.** Try a check first on ground you trust; only then blame the numbers it rejects.

<a id="too-little-ground-to-test-the-upper-part"></a>
### 7.48 Too little known ground to test the upper part

*8 December 2026 · stopped · counted: once*

**Question.** Is there enough known ground to test turn numbers in the crushed and the upper part?

**What we did.** Numbers in these parts of PHerc 0211 were to be used only if they passed a test on pieces left out of the start. Before any run we counted the pieces with a careful turn number at both borders.

**Result.** There were 192 in all, while the test needed 200 in each of its classes; at most 179 fell into one. So no test was possible and these numbers were not used.

**Limits.** This says nothing about the numbers themselves.

**For others.** Count the test cases before you build the method.

<a id="a-loop-check-that-cannot-fail"></a>
### 7.49 A loop check that cannot fail

*9 December 2026 · test was faulty · counted: withdrawn*

**Question.** Do closed loops of same-sheet links show which far-out pieces are surely right?

**What we did.** We wanted a set of surely right pieces far out in PHerc 0211 and took those whose loops of same-sheet links close without a step. Because the result looked too good, we asked how the links had been made.

**Result.** Only 1,172 of 548,316 loops stayed open. But the links were built from the counts of the tracer itself, so nearly every loop closes by construction. One group with 91.6 % of the pieces carried one and the same number over many turns.

**Limits.** The reason was found only after the run.

**For others.** Ask whether a check could fail at all before you are glad that it passed.

<a id="a-test-bed-with-planted-errors"></a>
### 7.50 A test bed with planted numbering errors

*9 December 2026 · worked · counted: once*

**Question.** Can rules for turn numbers be compared fairly when no outside key exists?

**What we did.** We built a test bed from 4,698 pieces of PHerc 0211 with a careful turn number and their real links. In thousands of small maps it plants a wrong number and gives a share of the links a false reading taken from real ones. A plain majority of the links was the first rule to go through it.

**Result.** The test bed gives the same files on every run, and later rules were judged on it. Without false links the majority mended every planted error. With a share of 0.05 false links it mended 148 of 341 and 0.151 of its numbers were wrong; with 0.15 it was 59 of 346 and 0.336.

**Limits.** The false links are spread evenly; on the real map they come in clusters, so the test bed is kinder than the scroll.

**For others.** A plain majority fails early: with one false link in twenty more than half of the errors stayed.

<a id="certificates-without-doubtful-links"></a>
### 7.51 Certificates that avoid doubtful links

*9 December 2026 · not shown · counted: once*

**Question.** Does the certificate of two separate chains hold when some of the links are false?

**What we did.** On our test bed, small maps of known pieces of PHerc 0211 with planted wrong numbers and false links, a piece got a certificate when two separate chains led to known ground and agreed. A second version also asked our net for wrong links and refused a chain with a doubtful link.

**Result.** With a share of 0.15 false links 9 of 305 certificates were wrong, with the net 0 of 278. That was still too few cases for our bar: the error could be as high as 1.318 %, and 1 % was allowed.

**Limits.** The certificate is rare, so few cases were left to judge.

**For others.** No error in a few hundred cases does not show an error rate below one in a hundred.

<a id="check-finished-surfaces-by-neighbours"></a>
### 7.52 Checking finished surfaces against their neighbours

*9 December 2026 · worked in part · counted: once*

**Question.** How much of our finished surface passes a check against the neighbouring sheets?

**What we did.** Two neighbouring sheets must differ by one turn. We carried the flags of this check from the traced strips of PHerc 0211 over to the finished surfaces, and in a trial moved every surface with a flagged part to the class of best guesses.

**Result.** Of 384 surfaces with 326.32 cm², 99 were moved and 285 with 236.94 cm² stayed. For 152 outer surfaces the check had no way to judge.

**Limits.** A flag says that two neighbours do not fit, not which of them is wrong. A surface without a flag is not proven right.

<a id="columns-of-writing-as-a-check"></a>
### 7.53 Columns of writing as a check on turn numbers

*8 to 9 December 2026 · built, never tested · counted: first look*

**Question.** Could the columns of writing tell whether a sheet carries the right turn number?

**What we did.** The idea: with a wrong number the columns no longer line up from sheet to sheet. Before any use we counted whether the ink maps of three public readers hold enough columns to try it, on 115 and 35 strips with sure numbers.

**Result.** The check could not be used. The maps gave it 0 places to start from.

**Limits.** This speaks of our ink maps and our strips, not of the scroll. The numbers come from our notes of those days.

**For others.** Count first whether a check has anything to work on.

<a id="do-loops-round-the-roll-close"></a>
### 7.54 Do links close when one goes round the roll?

*9 December 2026 · did not work · counted: once*

**Question.** If one follows the links once round the roll, do the turn numbers close?

**What we did.** We put all traced pieces of PHerc 0211 and their links into one map and went round its closed loops. On a right map the steps of a loop add up to zero. Then we dropped the weaker links in three stages.

**Result.** Of 1,116 loops that go right round the roll 763 did not close; with the strictest choice of links it was 186 of 652. Among loops of sure pieces only, 1,100 of 6,894 failed at first and 84 of 4,550 at the end.

**Limits.** The set of loops changes with the links, so the counts before and after are not pairs.

**For others.** Closed loops round the roll are a hard test that needs no known number.

<a id="no-flag-is-not-a-pass"></a>
### 7.55 No flag is not the same as a pass

*9 December 2026 · did not work · counted: once*

**Question.** Does our neighbour check confirm 30 new turn numbers at the edge of known ground?

**What we did.** A program had proposed new turn numbers for 30 pieces of PHerc 0211 just outside the known ground. We put them into a copy of the map and ran the check again.

**Result.** The check could not judge a single one, because it reads known ground only. An older rule, "no flag means fine", would have passed all 30 without measuring anything. A report on the new numbers themselves went from 38 to 536 disagreeing pairs of 2,015.

**Limits.** The new numbers were proposals of a program, and the count of pairs is a report, not a test with a bar.

**For others.** "No flag" and "checked and fine" are two different results: keep them apart in every table.

<a id="are-the-flags-only-noise"></a>
### 7.56 Are the flags of the neighbour check only noise?

*9 to 10 December 2026 · not shown · counted: once*

**Question.** Are many flags of our neighbour check false alarms?

**What we did.** The check uses every second narrow sector of the roll. We judged the flagged pieces of PHerc 0211 again on the other sectors. Before that we planted known errors to see whether this second look can tell a false flag from a true one. Later we moved the borders of the sectors by half a step.

**Result.** It cannot tell: a planted error in one narrow sector was cleared in 0.382 of the cases. With moved borders 16 of 120 flags vanished, and 12.97 would have vanished by chance alone.

**Limits.** So the flags stay open, neither proven nor cleared.

**For others.** Before you use a method that clears false alarms, try it on planted true errors.

<a id="links-between-slabs-as-a-check"></a>
### 7.57 Links between slabs as a check of turn numbers

*10 December 2026 · worked in part · counted: once*

**Question.** Can links between neighbouring slabs tell a right turn number from a wrong one?

**What we did.** On known ground in the lower part of PHerc 0211 we compared the numbers at the two ends of every link between neighbouring slabs. Then we planted a shift of one turn in every second piece of half of the slabs.

**Result.** Without planted errors 0 of 547 pieces were flagged. With them all 271 shifted pieces were flagged, but also 328 of 823 right ones: a flag marks the link, not the end that is wrong.

**Limits.** The same ground had been looked at before with this check, and only in the lower part, where our slabs lie closer together.

**For others.** A check on links needs a second step that finds the guilty end.

<a id="links-instead-of-the-check"></a>
### 7.58 Links in place of a check that has no pairs

*10 December 2026 · did not work · counted: once*

**Question.** May a piece be numbered on links alone where the neighbour check has too few pairs?

**What we did.** Some regions of PHerc 0211 had one clear number from several links, but too few neighbour pairs for our check. We let links from two separate known pieces stand in for the check and tried this on known ground.

**Result.** 1 of 144 regions got a wrong number, so the error could be as high as 5.05 %, where 1.81 % was allowed. The wrong one rested on two links with the same mistake, and one of them came from the region itself.

**Limits.** Too few regions for a firm answer.

**For others.** Two links are separate witnesses only if neither comes from the piece on trial.

<a id="more-pairs-for-the-neighbour-check"></a>
### 7.59 More neighbour pairs make the check worse

*10 December 2026 · did not work · counted: once*

**Question.** Does our neighbour check get better when each piece is judged by more pairs?

**What we did.** Many pieces have too few pairs of neighbouring sheets to be judged. We added pairs two sheets apart, or the half of the pairs we keep for control, or both. We ran each mix on known ground of PHerc 0211, where a good check stays silent.

**Result.** All three mixes raised more false flags: 2.48 to 4.58 % of the known pieces, against 1.81 % for the old check. The old check stayed.

**Limits.** One run on known ground.

**For others.** More data of a weaker kind can make a check worse.

<a id="one-strip-with-two-numbers"></a>
### 7.60 One strip with two numbers where slabs overlap

*10 December 2026 · worked in part · counted: once*

**Question.** Do pieces with a careful turn number ever lie on each other with different numbers?

**What we did.** Our slabs overlap, so a strip in the overlap is traced twice. Among the pieces of PHerc 0211 with a careful turn number we looked for places where two copies lie on each other but carry different numbers, and followed two of them to the end.

**Result.** We found 156 such pieces, all in the overlaps of two slabs, and 143 of them were one turn apart. In the two we followed, the piece was numbered rightly on its main part and wrongly on a thin tip inside the overlap.

**Limits.** Only two of the places were looked at closely.

**For others.** Where two slabs overlap, trim the strip on one side before you number it.

<a id="pool-short-pieces-to-judge-them"></a>
### 7.61 Pooling short pieces so that they can be checked

*10 December 2026 · not shown · counted: once*

**Question.** Can pieces that are too short for our check be judged together with their neighbours?

**What we did.** The neighbour check needs a certain number of pairs, and most pieces of PHerc 0211 have fewer. We pooled short pieces of the same strip and tried the pooled check first on known ground, where it should stay silent.

**Result.** On known ground 133 pooled groups could be judged and 1 was flagged falsely; to meet our bar 294 would have been needed. On the whole scroll 19,990 more pieces could then be judged, and 17,799 of them were flagged.

**Limits.** A group that passes does not vouch for each piece in it.

**For others.** Work out before the test how many cases it needs; ours could never have reached that number.

<a id="strips-made-with-a-scroll-taught-model"></a>
### 7.62 Taking out strips a scroll-taught model had helped with

*15 December 2026 · worked in part · counted: once*

**Question.** How much of our sure turn numbering leaned on a surface model that had learned from patches of the same scroll?

**What we did.** Some of our strips of PHerc 0211 had been traced on the answers of a public model that had learned from patches of this very scroll. We took every such strip near those patches out of our careful turn numbering and counted what went with it.

**Result.** Of 7,835,718 points with a sure number 1,234,767 went, 15.8 %. Where the same papyrus had also been traced without that model, the turn number was the same in 99.4 to 99.6 % of the cases.

**Limits.** Whether other numbers had been called sure because of these strips was not checked.

**For others.** Write down what every model in the chain has learned from before you build on it.

<a id="a-thinned-map-looks-separated"></a>
### 7.63 A thinner map looks separated without being so

*16 December 2026 · did not work · counted: once*

**Question.** If the layers of a program merge less often than those of the surface map, has it parted touching sheets?

**What we did.** We took the public surface map of PHerc 0211 and only thinned it to its middle line, which parts nothing. Then we scored it like any other method: by the share of the gaps it covers and by how often sheets merge.

**Result.** Thinning alone took the merge rate from .792 to .003, while the covered share of the gaps went only from .040 to .118. So a low merge rate alone proves nothing.

**Limits.** Blocks of one scroll. The score can't see two sheets that lie 4 voxels or less apart.

**For others.** Score a thinned copy of your input beside your method; if it wins, the score is at fault.

<a id="no-ground-to-test-surfaces"></a>
### 7.64 No good ground to test whole laid surfaces

*21 December 2026 · did not work · counted: twice*

**Question.** Can a program check in the scan that a whole laid surface of PHerc 0211 stays on one sheet?

**What we did.** We wrote a check that holds each spot against the layers in the scan. First it had to pass on surfaces known to be good, from PHerc 0139 and 0814, with and without planted jumps.

**Result.** It never got that far. The plan needed 3, 5 and 5 good tiles; the draw gave 3, 3 and 1. Even a check without mistakes could have judged at most about 115 of 699.6 cm², because the sheets lie so close.

**Limits.** From coordinates only; the check itself never saw the scan.

**For others.** Before you build a check, count how much surely good ground you have to test it on.

<a id="close-check-of-one-place"></a>
### 7.65 Checking the sheet round one single place

*21 to 22 December 2026 · worked in part · counted: once*

**Question.** Can a program tell whether the surface round one place stays on one sheet?

**What we did.** The check looks for steps, for room to the next sheet and for neighbouring traces that part. It was tried on PHerc 0139 with good places and planted jumps, after a first version had missed jumps onto a sheet that nobody had traced.

**Result.** On PHerc 0139 it let 83 % of the good places pass (bar .70) and dropped 96 to 100 % of the planted jumps. On PHerc 0211 only 4 of 200 random places passed.

**Limits.** It needs a traced sheet on both sides, which is rare on PHerc 0211. A dropped place is not a wrong one, only not a sure one.

**For others.** When you plant a jump, hide the sheet it lands on; a check that always sees that sheet looks better than it is.

<a id="close-layers-were-one-sheet"></a>
### 7.66 Close layers were halves of one sheet, not two

*22 December 2026 · test was faulty · counted: once*

**Question.** What had our earlier December counts of touching sheets really counted?

**What we did.** They had counted bright peaks that lie close together in sharper scans of PHerc 0139 and 0814. We compared the distance of these peaks with the distance of whole sheets in the public surface map.

**Result.** The peaks lie 8 to 9 voxels apart, whole sheets 16 to 18. So most of these peaks were the two layers of one sheet, and the shares of touching sheets built on them don't hold.

**Limits.** Looked at in part of the blocks only.

**For others.** Measure the distance between whole sheets before you call two close layers two sheets.

<a id="does-the-builder-notice-a-wrong-turn"></a>
### 7.67 Does our surface builder notice a wrong turn?

*22 December 2026 · did not work · counted: once*

**Question.** If patches with a wrong turn number are slipped in, does the program join them to right papyrus?

**What we did.** In three turns of PHerc 0211 we replaced patches by the neighbouring turn and built the surfaces as usual.

**Result.** Often it does: 99 %, 81 % and 47 % of the wrong cells that it kept hung together with right surface.

**Limits.** The patches had sharp edges, which makes joining easy. With a gap at their edges two of the three turns did much better.

**For others.** Put in errors of several kinds; one kind alone can make a program look worse or better than it is.

<a id="how-much-papyrus-did-we-really-miss"></a>
### 7.68 How much papyrus did our tracing really miss?

*22 December 2026 · worked in part · counted: once*

**Question.** A count along lines from the centre said that 663 cm² of sheet are missing between traced neighbours of PHerc 0211: is that real?

**What we did.** We went to the ends of such gaps and measured straight across the sheets, not along the slanted line from the centre. Normal pairs of sheets were the control.

**Result.** A third to a half of it holds: .50 [.42, .60] or .40 [.33, .49], by two values for the usual distance of sheets, about 260 to 330 cm². At two thirds of the places nothing is missing.

**Limits.** A first count of the same day, .84, was withdrawn because it had followed the slanted line.

**For others.** Measure gaps straight across the sheets; along a slanted line every gap looks too wide.

<a id="how-often-do-our-surfaces-hop"></a>
### 7.69 How often do our surfaces hop to the next sheet?

*22 December 2026 · worked in part · counted: once*

**Question.** Do two points of one surface of PHerc 0211, about a letter's size apart, lie on the same sheet?

**What we did.** From the one point we walked along the surface map to the other, plane by plane and on several ways, and looked where we arrived. The walk had first found nearly all jumps that we put in on purpose.

**Result.** In .8 % of the answered pairs [.5, 1.1] the two points lie on different sheets. Where the surface between them has hardly any holes it is .1 %, elsewhere 4.9 %.

**Limits.** Jumps that the surface map draws itself are not seen. Places where the next sheet is nearer than 10 voxels got no word.

**For others.** Before you believe marks on both sides of a hole, check that both sides are one sheet.

<a id="how-often-do-the-pieces-we-read-hop"></a>
### 7.70 The same check on the pieces we read

*22 December 2026 · worked in part · counted: twice*

**Question.** How often do the pieces of PHerc 0211 that we gave to ink readers hop to the next sheet?

**What we did.** The same walk was made on these pieces, which other tracing programs of ours had made, and on newly built surfaces.

**Result.** On the pieces it is 1.2 % of the answered pairs [1.0, 1.4], but only half of all pairs get an answer. On the new surfaces it is .66 % [.52, .81], and of 100 squares of 5.2 mm there 14 % [9, 21] hold such a hop.

**Limits.** The true share is probably higher, because hops go together with places where the walk gives no answer.

**For others.** No answer is not a pass.

<a id="close-check-without-neighbours"></a>
### 7.71 The same check without traced neighbours

*22 December 2026 · stopped · counted: first look*

**Question.** Can the sheet round a place be checked with the public surface map alone, where no neighbour is traced?

**What we did.** The program walks along the public surface map from the place to all sides and asks whether it stays on one layer. Its limits were chosen on practice places. The run on the test places was not finished.

**Result.** Practice only: 41 of 57 good places passed, and 267 of 268 planted jumps were dropped. Where the map itself draws the jump the walks dropped only 111 of 127.

**Limits.** The limits were chosen on these very places. If the map shifts a whole stack of layers together, the program can't see it.

<a id="joining-test-that-was-too-kind"></a>
### 7.72 A test of sheet joining that was too kind

*23 December 2026 · test was faulty · counted: once*

**Question.** How often does our joining go wrong where the turn numbering breaks?

**What we did.** We first tried it on sheets that we knew to go on. A second AI model then broke as many numbers as are really broken there, and added places where the sheet ends.

**Result.** Our own test said 1.4 and 6.2 % wrong. The harder one gave 5 to 24 %, and 44 % where a sheet really ends (5 cases).

**Limits.** True ends are few in the harder test. That part of the sheets is not used.

**For others.** Test a joining program also on places where the sheet really ends.

<a id="a-rule-that-threw-out-the-next-turn"></a>
### 7.73 A rule against doubles threw out the next turn

*24 December 2026 · test was faulty · counted: twice*

**Question.** Does a rule that skips everything within 13 voxels of papyrus already seen skip only papyrus already seen?

**What we did.** A search list of ours for PHerc 0211 skipped places near papyrus that had been shown before, in any direction. We measured which way these places lie from it.

**Result.** No. The next turn lies only 12.5 voxels away, so the rule took it for the same papyrus and threw out 21.6 to 28 cm² of it, by three counts.

**Limits.** It was about 2 of 100 of the papyrus searched, and nothing read before becomes wrong by it.

**For others.** Measure straight across the sheet: we now take less than 5 voxels for the same papyrus.

<a id="is-our-measure-of-depth-fair"></a>
### 7.74 Is our measure of a sheet's depth fair?

*25 December 2026 · worked in part · counted: once*

**Question.** Does our measure of depth pass published sheets on scrolls it was not made for?

**What we did.** The measure compares the greys across a sheet with a profile taken from PHerc 0139. We asked it about published sheets of PHerc 0841 and 0009B, at places where the public ink maps show writing.

**Result.** Its yes can be trusted, its no can't. It passed 0 of 7 sheets of PHerc 0841 and 5 of 12 of PHerc 0009B; with wrong depths it passed 0 of 26.

**Limits.** Few squares on two scrolls. Every share of right sheets that we give by this measure is a lower limit.

**For others.** Try your judge on known good cases of another scroll before you believe its no.

<a id="can-a-program-notice-a-slip"></a>
### 7.75 Can a program notice that its sheet has slipped?

*25 to 26 December 2026 · did not work · counted: once*

**Question.** Is there a cheap sign that a laid sheet has run onto the neighbouring one?

**What we did.** On PHerc 0139, where the published sheets show the truth, we tried four signs: jumps in the raw greys, laying the square again from its four quarters, the distance to the two neighbours, and a second sheet begun beside the first.

**Result.** None worked. The greys found 2 of 100 real jumps, the four quarters 0 of 2. The neighbours raised the alarm at every right square too, and the second sheet met the first although the first had slipped.

**Limits.** Few real slips were at hand, so this says 'not shown to work', not 'useless'.

**For others.** A right depth says that a sheet lies on a face, never on which sheet.

<a id="do-good-halves-stay-on-one-turn"></a>
### 7.76 Do good halves of a square stay on one turn?

*26 December 2026 · not shown · counted: twice*

**Question.** Where the surface map is only mildly disorderly, does a well laid half square stay on one turn?

**What we did.** On published turns of PHerc 0139 we laid squares at 15 such places and looked on which turn every point lies. A half holds if .80 or more of its points lie on one turn.

**Result.** Can't tell. By our own rule only 6 of 15 places held. But at four of the others the two published turns lie on one another, and if these count as holding it is 10 of 15.

**Limits.** One scroll, one try. The second way of counting came after the look and was not counted again.

**For others.** Before a test on published turns, ask whether the two turns really lie apart at the place.

<a id="when-a-program-agrees-with-itself"></a>
### 7.77 When a program agrees with itself

*26 to 27 December 2026 · did not work · counted: once*

**Question.** Is a laid sheet right if overlapping runs agree, or if the way back meets the start?

**What we did.** On patches of PHerc 0139 where the true sheets are known we laid the same ground in overlapping tiles and compared them. We also went two sheets out and back again.

**Result.** Neither check sees an error. The way back met the start sheet on 20 of 20 patches, on every wrong one too. On one patch the tiles agreed on .98 of the points although only .60 of the points were right.

**Limits.** One program and one scroll.

**For others.** A program that repeats itself repeats its mistakes, so ask another source.

Told at length on the page *sheet-step*.
