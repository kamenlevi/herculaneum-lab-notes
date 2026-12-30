# 4. Links between pieces

59 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 4.1 | [Do automatic tracks change sheet?](#tracks-that-change-sheet) | 2.68 % changed sheet, no more than the 2.53 % that shifted sheets give by chance. A filter for such tracks was dropped. | did not work | once |
| 4.2 | [Matching sheets like tree rings](#mass-pattern-like-tree-rings) | No. The likeness fell from 0.82 at 0.01 mm to 0.32 at 0.15 mm. The right sheet was picked in 0.26 of the cases; guessing gives 0.20. | did not work | once |
| 4.3 | [Cutting sheets where they leave the map](#cutting-sheets-where-they-leave-the-map) | Yes: points on the wrong sheet fell from 12.07 to 1.44 %, and the share of the known sheet that was found stayed the same. | worked in part | once |
| 4.4 | [Do fibres show a jump to the next turn?](#do-fibres-show-the-next-turn) | No: neighbouring turns differ by a median of 5.4 degrees, places on one turn by 6.8. | did not work | once |
| 4.5 | [A new rule for joining pieces](#a-new-rule-for-joining-pieces) | Yes: 80 to 85 % of the new tiles passed, 50 % of the old ones. Tiles that cross to another sheet fell from 95 of 191 to 6 of 215. | worked in part | once |
| 4.6 | [Support from the scan itself](#support-from-the-scan-itself) | Without the direction 15 of 72 new tiles crossed to another sheet, with it 4 of 72; the limit was 10.2 %. In slabs not used to make the rule it held in some and failed in others (5 of 48). | worked in part | once |
| 4.7 | [A corrected arc length in the joining](#a-corrected-arc-in-the-joining) | No: about a quarter of the good surface no longer lay on its old place (5.551 of 21.751 cm²), and more of it lay close beside another sheet. | did not work | once |
| 4.8 | [A looser rule for joining](#a-looser-joining-rule) | No, much was lost: 22 % of the surface that passes our checks in one slab, 84 % in the other. | did not work | once |
| 4.9 | [Each crossed sheet costs certainty](#each-crossed-sheet-costs) | It was right in 0.906 of the cases on the same sheet, in 0.605 after one crossing, 0.418 after two and 0.264 after more. | worked in part | once |
| 4.10 | [Follow only pieces that lie on each other](#follow-contacts-only) | The chains merged the turns. The step outward was right in 0.868 of the pairs before and in 0.026 after, while all other checks passed. With the filter 84 to 97 % of the neighbours outward still got the same number. | did not work | once |
| 4.11 | [Join small pieces by the tracer's own numbers](#join-small-pieces-by-the-tracers-numbers) | It would have saved 180.4 cm², but the joins were worse. In three blocks 3.6, 4.4 and 7.5 % of the steps were wrong, against 0.5, 1.7 and 1.8 % for our strips. | did not work | once |
| 4.12 | [Join split pieces only where rules prove it](#merge-split-pieces-by-proof) | 998 pairs were joined and 16,448 left open. A second look found 6 holes in the rule: at narrow spacing it passes two different turns. So the joins stayed provisional. | not shown | first look |
| 4.13 | [Join traced pieces that meet at the same angle](#join-pieces-by-angle) | No. The lap seemed repaired, from 0.027 to 0.894 right (0.90 asked), but the order outward collapsed from 0.672 to 0.061 right. | did not work | once |
| 4.14 | [Join traced pieces that meet in space](#join-pieces-by-contact-in-space) | No, in none of the five. The share of right steps outward fell from 0.86-0.87 to 0.79-0.82. | did not work | once |
| 4.15 | [Recognise a sheet by its look across a cut](#look-of-the-papyrus-across-a-cut) | No. It ranked same above next with 0.654 and 0.622, where one half is guessing; 0.97 was asked. Shifting the fibre rows on purpose changed little, so the scan hardly shows them. | did not work | once |
| 4.16 | [Stitch pieces of overlapping slabs](#stitch-overlapping-slabs) | The plan was not run in this form. | stopped | first look |
| 4.17 | [Tie closed laps together through shared pieces](#tie-closed-laps-together) | 1,610 circles of links closed without one contradiction, yet only a few laps could be tied by two ways. One pair was tied across a lap, by 3 ways. | worked in part | once |
| 4.18 | [Trust only joins with many equal votes](#joins-that-look-sure) | No. Even with 20 or more votes, 90 % of them equal, a join agreed with the way round in 0.518 of the cases; 0.97 was asked. A third to a half of the circles did not close. | did not work | once |
| 4.19 | [Can looks tell if two pieces join across a gap?](#join-by-looks-across-a-gap) | Where the edges touch, the look of the papyrus ranks the right partner first in 0.976 of the comparisons [0.92, 1.00]. From 1 mm on it guesses (0.3 to 0.7). Both bars were missed, 0.95 for the ink map and 0.90 for the papyrus. | worked in part | once |
| 4.20 | [The same score at real touching joins](#score-at-real-joins) | 9 of 15 corrected joins passed (0.60 [0.36, 0.80]), and 1 of 6 controls (0.17 [0.03, 0.56]). The ranges overlap, so nothing is shown. | not shown | once |
| 4.21 | [Chain traced pieces end to end](#chain-pieces-end-to-end) ◊ | In half of the cases: 0.50 of 204 joints. Joints seen at two heights or more were worse (0.35), long ones worst (0.23). | did not work | once |
| 4.22 | [Carrying numbers up, second version](#carry-numbers-second-version) ◊ | It passed at first: one slab up 99.961 % of 144,806 judged points were right, two slabs up 99.913 % of 62,378. | worked in part | once |
| 4.23 | [Carrying turn numbers up from slab to slab](#carry-numbers-up-slab-by-slab) ◊ | The numbers held, the test was still missed. One, two and three slabs up 99.911, 99.992 and 99.967 % of the points were right, but 2, 1 and 1 small patches had a wrong majority. | worked in part | once |
| 4.24 | [Carrying turn numbers over seven and more slabs](#numbers-over-seven-slabs) ◊ | Part of the way counts: four slabs down and three up met every goal, then small patches of 98-160 points were one turn off. The count never slipped as a whole, and at each of the 14 steps at least 99.45 % were right. On the longer way everything judged was right (100 %), but fewer and fewer points were left until none came through. | worked in part | once |
| 4.25 | [Growing new sheets from slab to slab](#grow-from-slab-to-slab) ◊ | The test says nothing, because of our own mistake: the program left out negative turn numbers, and 64,831 of the 64,954 points with agreeing traces had one. So 25 points were numbered in the first slab and the way ended there. On practice slabs none of 37,711 judged points had been wrong. The corrected version was tested once: in the first slab all 4,647 judged points were right, but from the fourth slab on all judged points were one turn too high. | did not work | once |
| 4.26 | [Growing new surface while the numbers are carried](#grow-new-surface-on-the-way) ◊ | The first form was given up before a test: among 411 neighbour pairs of newly grown surface 30.7 % had the same number on two sheets. The second met every goal for three slabs (99.987, 99.952 and 100 %), and the next two missed one goal (99.62 and 99.68 %). Those mistakes came from the carrying, not from the new surface. | worked in part | once |
| 4.27 | [Joining two separately numbered blocks](#join-two-blocks) ◊ | All 9 of 9 joints on practice blocks were exact, and so was the 1 joint of the test, with 2,875 votes. The clearest shares were near 1: at least 0.9933 of the votes for the true shift. | worked in part | once |
| 4.28 | [All links of five slabs solved at once](#all-links-solved-at-once) ◊ | On that ring it was right on 84.5 % of the flat sides, and on 93.7 % at best after pieces that lie on two sheets had been cut; 99 % was asked for. The errors are whole turns and grow along a chain: 100 % right after 2 links, about 67 % after 7. | did not work | once |
| 4.29 | [Chains of pieces across ground without numbers](#chains-of-pieces-vote) ◊ | In an early form 114 of 123 chains were right, and all 9 errors went the same way. Then a link had to be pure and two separate tracings had to agree, and in a test with a bar set before 229 of 229 were right. | worked in part | once |
| 4.30 | [Two new kinds of links between pieces](#bridges-and-links-along-a-ray) ◊ | The bridges were right in 54 % of the cases that could be checked, so they were dropped. With the links along a line the count reached 48-63 % of the outer pieces instead of 4 % at most, but only 89.5 % of the numbers were right. | did not work | once |
| 4.31 | [Sure same-sheet links that were never used](#sure-links-nobody-used) | 2,142 of them, 91 %, were never looked at, because the growth reached neither end. Another 196 had no usable connection left in the program. Only 10 got as far as the next rule. | worked in part | once |
| 4.32 | [Carrying numbers down from the top part](#numbers-down-from-the-top-part) | They died out: 90,288 points after one half step, 17,467 after four, 467 after six, though the two ways never differed. Of the 16 new starts none gave a pair of traces that passed. | did not work | first look |
| 4.33 | [Joining strips by same-sheet links without turn numbers](#join-pieces-by-links-alone) | We had to cut 29.5 % of the links. The 29 largest of 18,650 groups then held 95.6 % of the points. In the two groups that gave nearly all the surface 0.199 and 0.152 of the compared cells disagreed; with a limit of 0.10 none of the 195.76 cm² could be used. | did not work | once |
| 4.34 | [Joining the lowest part to the rest](#joining-the-lowest-part) | No. Not one of the chains was pure enough. In the trials the grower gave 0 and 4 good traces of 8, in a later round 8 and 7, and in the last one 2 and 3. | did not work | first look |
| 4.35 | [Sorting out wrong links without knowing the numbers](#sorting-out-wrong-links) ◊ | No. With the best filter 96.62 % of the kept links were good, and 99.5 % had been asked for. It threw out 17 of the 53 bad ones. | did not work | once |
| 4.36 | [Sure links alone do not cross the pressed band](#sure-links-through-the-pressed-band) | It reached 3 of 295 pieces, all on one side of the roll. A test would have needed 200. | did not work | first look |
| 4.37 | [Why the numbering stops on the flat sides](#why-growth-stops-on-the-flat-sides) | The strips do run on: 96.5 to 98.4 % of the outer flat area hangs together with the inner part. But 91 to 93 % of the blocked pieces had agreeing links of one kind only. The new rule did not help: it reached 20 test pieces where 200 were needed. | did not work | once |
| 4.38 | [Same-sheet questions that never reached the net](#questions-lost-before-the-net) | 3,770 pairs, 28.8 %, had got no cut-out, most of them because the two pieces lay on top of each other. Two changes passed the checks set before and raised the sure yes answers from 4,483 to 6,072. The third got sure answers for only 6.5 % of its pairs and was thrown out. | worked in part | once |
| 4.39 | [Which evidence is right when two kinds disagree?](#which-evidence-is-right-in-a-dispute) ◊ | The contacts in the map were right on 29 / 30 pieces, the links between slabs on 30 of 39. We had expected the opposite order. | worked in part | once |
| 4.40 | [Dropping links that break small loops](#drop-links-that-break-small-loops) ◊ | Wrong numbers fell from 24.5 % to 18.4 %, and 143 instead of 140 of 350 planted errors were mended. On 3,000 further examples, with a slightly different numbering rule, it was 18.42 % against 25.95 %. | worked in part | once |
| 4.41 | [Harder lessons for the net that finds wrong links](#harder-lessons-for-the-link-net) ◊ | The new net mended 343 of 714 errors, the old one 330 and a plain majority 220. But where more links were false it also gave 1.144 % wrong numbers, over the limit of 1 %. We kept the old net. | did not work | once |
| 4.42 | [Same-sheet links that glue neighbouring turns together](#closed-loops-do-not-exist) | No loop wrapped the axis. In the two slabs checked 99.3 % and 98.9 % of the pairs of neighbouring layers lay inside one linked group, so the links glue turns together and a numbering made from them is wrong. | did not work | once |
| 4.43 | [The trained link checker on real ground](#trained-link-checker-on-real-ground) ◊ | With nothing moved the net was never wrong in 4,482 answers. With moved blocks it was wrong 7 times in 4,370, and in one part of the scroll the upper bound came out at 1.02 %, just above the 1 % we had allowed. The plain solve made no mistake at all and answered more often. | not shown | once |
| 4.44 | [Which way finds a wrong link between pieces best?](#find-wrong-links-on-a-bench) ◊ | Only the trained net stayed under the bar: 0.40 % of its 39661 answers were wrong, and it mended all planted errors in 220 of 341 cases. The plain solve gave 10.4 % wrong answers and the search 8.6 %. | worked in part | once |
| 4.45 | [All same-sheet links as one large graph](#all-same-sheet-links-as-one-graph) | They ran together into one giant group of 7,018 cm² that met itself 18,668 times after one or more whole turns, which a single sheet cannot do. | did not work | once |
| 4.46 | [Cutting links until nothing contradicts itself](#cut-links-until-no-contradiction) | After 12,400 cuts in 1,253 rounds about 1,610 contradictions were left and their number no longer fell, so we stopped it. | did not work | first look |
| 4.47 | [Do links between overlapping slabs keep the turn?](#links-between-overlapping-slabs) ◊ | None of 3239 links was wrong. | worked in part | once |
| 4.48 | [Links between slabs at the border of the crushed part](#links-across-the-border-of-the-crushed-part) | Between the first two slabs 2,288 of 3,062 links agreed. One slab further only 64 of 1,161 did, with offsets from -49 to +19 turns. | did not work | first look |
| 4.49 | [What two wrongly numbered regions had in common](#what-two-wrong-regions-had-in-common) ◊ | In both a single part was wrong, and it was tied to the rest only inside a piece that runs over two fused layers. The check had passed one of them on 50 pairs with 0 disagreements. A rule against such ties would split 361 of the 421 regions. | worked in part | first look |
| 4.50 | [Why the climb from slab to slab stops](#why-the-climb-stops) ◊ | No: without the first piece it stopped at the next one at once, and without both it won only 0.23 cm2. Behind some 230 blocked groups of points wait 4,906 cm2, but lifting any single kind of block frees at most 1.2 cm2. | did not work | once |
| 4.51 | [A looser rule for links between slabs](#looser-links-at-slab-edges) ◊ | 249 / 263 new links were right (94.7 %), and 99.5 % had been asked. | did not work | once |
| 4.52 | [Carrying numbers only where two links agree](#carry-numbers-only-by-double-links) ◊ | It died at the first step: 216 pieces had exactly one linked neighbour and only 2 passed. | did not work | once |
| 4.53 | [One number for the shift of a whole slab](#one-number-for-a-whole-slab) ◊ | All 15 pairs of slabs got the right shift, and at least 94.9 % of the links voted for it. | worked in part | first look |
| 4.54 | [What the cuts between slabs cost](#what-the-slab-edges-cost) | Larger blocks cost nothing. At slab edges .74 of the area had no link, against .26 in the middle, which adds up to about 640 cm2. | worked in part | once |
| 4.55 | [Ten more slabs broke the numbering](#ten-more-slabs-broke-the-numbering) ◊ | It did become one piece. But in the well known part only 1/116 of the surer pairs was right, against 3352/3466 without the new slabs: the links through them had pulled it out of place. | did not work | once |
| 4.56 | [Tying the lowest part of the scroll to the rest](#tie-the-lowest-part-to-the-rest) ◊ | No number stands out: the best leads by 0.002 % of the evidence. In the controls the true one was always found, with a lead of 0.6-2.3 %. | did not work | once |
| 4.57 | [Unwrapping the links like a radar map](#unwrapping-like-a-radar-map) ◊ | With planted errors it was far better (0.95 against 0.48 of the pieces right). On real links it was worse: 0.349 against 0.617. | did not work | once |
| 4.58 | [Does the writing go on over a cut?](#does-writing-go-on-over-a-cut) | The true half won in .620 of the pairs [.55, .69], where guessing gives .50; we had asked for .80. A second program counted .625. | did not work | once |
| 4.59 | [Longer public pieces as glue between our strips](#longer-public-pieces-as-glue) | In three classes of strips they agree on .849, .562 and .476 of the area; .90 was asked. No strip got a better grade. | not shown | twice |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="tracks-that-change-sheet"></a>
### 4.1 Do automatic tracks change sheet?

*22 November 2026 · did not work · counted: once*

**Question.** How often does a short automatic track along the surface map jump to the next sheet?

**What we did.** We compared 10,994 tracks on PHerc 0139 with hand-traced sheets. Only 12.2 % of all tracks lay on a traced sheet, so only those could be judged.

**Result.** 2.68 % changed sheet, no more than the 2.53 % that shifted sheets give by chance. A filter for such tracks was dropped.

**Limits.** People trace the easy ground first; pressed sheets may be worse.

<a id="mass-pattern-like-tree-rings"></a>
### 4.2 Matching sheets like tree rings

*22 November 2026 · did not work · counted: once*

**Question.** Does a sheet keep its own pattern of thick and thin, so that two pieces of it can be matched?

**What we did.** We compared the density profile of a sheet with itself at growing distances, and then tried to pick the right sheet among 5 by the pattern alone.

**Result.** No. The likeness fell from 0.82 at 0.01 mm to 0.32 at 0.15 mm. The right sheet was picked in 0.26 of the cases; guessing gives 0.20.

**Limits.** One scroll and a few slices.

<a id="cutting-sheets-where-they-leave-the-map"></a>
### 4.3 Cutting sheets where they leave the map

*25 November 2026 · worked in part · counted: once*

**Question.** Do grown sheets lose their wrong parts if they are cut where the surface map no longer supports them?

**What we did.** Patches grown on PHerc 0343 were cut at such places, and the pieces without support left out.

**Result.** Yes: points on the wrong sheet fell from 12.07 to 1.44 %, and the share of the known sheet that was found stayed the same.

**Limits.** Measured against one published sheet of PHerc 0343. The rule was made on the same slab.

**For others.** A grown patch is several sheets until it is cut.

<a id="do-fibres-show-the-next-turn"></a>
### 4.4 Do fibres show a jump to the next turn?

*24 and 25 November 2026 · did not work · counted: once*

**Question.** If a surface slips to the next turn, does the direction of the fibres jump?

**What we did.** On PHerc 0343 we compared the fibre direction of neighbouring turns with that of places on one turn.

**Result.** No: neighbouring turns differ by a median of 5.4 degrees, places on one turn by 6.8.

**Limits.** One scroll.

<a id="a-new-rule-for-joining-pieces"></a>
### 4.5 A new rule for joining pieces

*26 November 2026 · worked in part · counted: once*

**Question.** Do pieces of sheet join better if each cell holds one sheet and doubtful cells are left out?

**What we did.** Flat tiles from the old and the new rule were shown to an AI model that was not told which was which.

**Result.** Yes: 80 to 85 % of the new tiles passed, 50 % of the old ones. Tiles that cross to another sheet fell from 95 of 191 to 6 of 215.

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

**Later.** Replaced in December by the sheets on the page pherc0211-sheets.

<a id="support-from-the-scan-itself"></a>
### 4.6 Support from the scan itself

*27 November 2026 · worked in part · counted: once*

**Question.** May a piece of sheet stay if only the scan supports it, not the surface map?

**What we did.** Pieces were kept where the scan shows a bright band, first without and then with a check of its direction. An AI model judged the new tiles.

**Result.** Without the direction 15 of 72 new tiles crossed to another sheet, with it 4 of 72; the limit was 10.2 %. In slabs not used to make the rule it held in some and failed in others (5 of 48).

**Limits.** The judge is an AI model that looks at pictures of tiles, not a person and not a proof.

<a id="a-corrected-arc-in-the-joining"></a>
### 4.7 A corrected arc length in the joining

*28 November 2026 · did not work · counted: once*

**Question.** Does joining get better if the distance along a turn is measured more exactly?

**What we did.** The mended formula was used in two slabs and compared with the old joining.

**Result.** No: about a quarter of the good surface no longer lay on its old place (5.551 of 21.751 cm²), and more of it lay close beside another sheet.

**Limits.** Which of the two versions was off the sheet was not settled.

**For others.** A right formula can still undo a joining that had learned to live with the wrong one.

<a id="a-looser-joining-rule"></a>
### 4.8 A looser rule for joining

*28 November 2026 · did not work · counted: once*

**Question.** Is more sheet gained if pieces may lie further apart when they are joined?

**What we did.** The limit was loosened and two slabs were joined again.

**Result.** No, much was lost: 22 % of the surface that passes our checks in one slab, 84 % in the other.

**Limits.** Two slabs of PHerc 0211.

<a id="each-crossed-sheet-costs"></a>
### 4.9 Each crossed sheet costs certainty

*28 November 2026 · worked in part · counted: once*

**Question.** How sure is a turn number that is handed on along a short path?

**What we did.** We took away known numbers in PHerc 0211 and got them back over paths that cross no sheet, one, two or more.

**Result.** It was right in 0.906 of the cases on the same sheet, in 0.605 after one crossing, 0.418 after two and 0.264 after more.

**Limits.** The truth is our own tracer's numbers.

**For others.** Stay on the sheet as long as you can; every crossing loses a third.

<a id="follow-contacts-only"></a>
### 4.10 Follow only pieces that lie on each other

*29 November 2026 · did not work · counted: once*

**Question.** Can pieces be numbered by chaining contacts alone, where two pieces lie on each other?

**What we did.** Contacts agreed with each other far better than links to the next sheet out (0.975 against 0.383). So we chained contacts alone, first all of them, then with a filter.

**Result.** The chains merged the turns. The step outward was right in 0.868 of the pairs before and in 0.026 after, while all other checks passed. With the filter 84 to 97 % of the neighbours outward still got the same number.

**Limits.** Slabs of PHerc 0211, traced on surface-m7 and atlas-mini-h.

**For others.** Where sheets touch, lying on each other does not mean the same sheet. Plant a merged turn on purpose and see whether your checks notice it.

<a id="join-small-pieces-by-the-tracers-numbers"></a>
### 4.11 Join small pieces by the tracer's own numbers

*29 November 2026 · did not work · counted: once*

**Question.** Can small pieces be saved by joining all that carry the same number in the tracer's solve?

**What we did.** In one tall slab we grouped the pieces by the tracer's own turn number and compared the steps between neighbours with those of our older strips.

**Result.** It would have saved 180.4 cm², but the joins were worse. In three blocks 3.6, 4.4 and 7.5 % of the steps were wrong, against 0.5, 1.7 and 1.8 % for our strips.

**Limits.** Stopped after the first of four slabs, by its own rule.

<a id="merge-split-pieces-by-proof"></a>
### 4.12 Join split pieces only where rules prove it

*29 November 2026 · not shown · counted: first look*

**Question.** Can two pieces that the tracer has split be joined where the scan shows one unbroken layer?

**What we did.** A join was made only if the layer goes on in the scan, the directions agree, every way round closes, and no two parts of the joined piece lie in the wrong order.

**Result.** 998 pairs were joined and 16,448 left open. A second look found 6 holes in the rule: at narrow spacing it passes two different turns. So the joins stayed provisional.

**Limits.** One tall slab.

**For others.** Let somebody else attack a rule before it makes joins.

<a id="join-pieces-by-angle"></a>
### 4.13 Join traced pieces that meet at the same angle

*29 November 2026 · did not work · counted: once*

**Question.** Can the loose pieces of the tracer be numbered by joining those that meet in the next degree or the next cut?

**What we did.** In one slab we cut the pieces at jumps, linked neighbours in angle, height and outward, and solved for one shift a piece. Part of the links was left out as a check.

**Result.** No. The lap seemed repaired, from 0.027 to 0.894 right (0.90 asked), but the order outward collapsed from 0.672 to 0.061 right.

**Limits.** One slab. The sheets lie askew there, so the next degree at the same distance is often the next sheet.

**For others.** Keep a second check that a solver can't pass by merging turns.

<a id="join-pieces-by-contact-in-space"></a>
### 4.14 Join traced pieces that meet in space

*29 November 2026 · did not work · counted: once*

**Question.** Does it help to link pieces along the surface itself instead of by angle?

**What we did.** Same solver, new links: pieces that touch along the surface in space, and neighbours along the sheet's own normal. Five slabs.

**Result.** No, in none of the five. The share of right steps outward fell from 0.86-0.87 to 0.79-0.82.

**Limits.** Pieces rarely meet at the start ray, so that part of the check was thin.

**For others.** The tracer's own levels between pieces were better than our repair.

<a id="look-of-the-papyrus-across-a-cut"></a>
### 4.15 Recognise a sheet by its look across a cut

*29 November 2026 · did not work · counted: once*

**Question.** Does the scan look so alike on both sides of a cut that it tells the same sheet from the next one?

**What we did.** Two tries on small patches twelve voxels apart: the brightness across the layer, and the rows of fibres on it. A simple classifier learned on three slabs and was tested on three others.

**Result.** No. It ranked same above next with 0.654 and 0.622, where one half is guessing; 0.97 was asked. Shifting the fibre rows on purpose changed little, so the scan hardly shows them.

**Limits.** The tracer's pieces were the yardstick.

**For others.** Within one sheet the scan varies as much as from sheet to sheet.

<a id="stitch-overlapping-slabs"></a>
### 4.16 Stitch pieces of overlapping slabs

*29 November 2026 · stopped · counted: first look*

**Question.** Can pieces of neighbouring slabs be joined where both trace the same surface over a large area?

**What we did.** We wrote the plan and its bars: trace the slabs with an overlap, join two pieces only if they share a large area with one steady difference in number.

**Result.** The plan was not run in this form.

**Limits.** No number exists.

**Later.** All later runs over the roll did use overlapping slabs.

<a id="tie-closed-laps-together"></a>
### 4.17 Tie closed laps together through shared pieces

*29 November 2026 · worked in part · counted: once*

**Question.** Can closed laps be tied to each other by pieces that coincide, so that their counts join up?

**What we did.** Pieces from two maps and from overlapping blocks lie on one another. We kept a link only where the scan shows one layer, and asked for two separate ways between two laps.

**Result.** 1,610 circles of links closed without one contradiction, yet only a few laps could be tied by two ways. One pair was tied across a lap, by 3 ways.

**Limits.** One slab, near its centre.

**For others.** Circles that close prove little here. A slide onto the next sheet leaves no contradiction.

<a id="joins-that-look-sure"></a>
### 4.18 Trust only joins with many equal votes

*29 November 2026 · did not work · counted: once*

**Question.** Is a join between two pieces right if nearly all of its links say the same?

**What we did.** We kept only joins with many links of one opinion and asked whether they agree with the way round through other pieces. Three slabs, sixteen settings.

**Result.** No. Even with 20 or more votes, 90 % of them equal, a join agreed with the way round in 0.518 of the cases; 0.97 was asked. A third to a half of the circles did not close.

**Limits.** It failed on the practice slabs, so the test slabs were never scored.

**For others.** Votes from one spot fail together. Many equal votes are not many witnesses.

<a id="join-by-looks-across-a-gap"></a>
### 4.19 Can looks tell if two pieces join across a gap?

*1 December 2026 · worked in part · counted: once*

**Question.** Can a program tell from the look of the papyrus or of the ink map whether two pieces belong to the same sheet when a gap lies between them?

**What we did.** We cut good sheets of one slab of PHerc 0211 in two, left gaps of 0 to 4 mm, and offered the right partner beside partners from one or two turns away. A small model learned on one half of the sheets and was asked about 260 pairs from the other half.

**Result.** Where the edges touch, the look of the papyrus ranks the right partner first in 0.976 of the comparisons [0.92, 1.00]. From 1 mm on it guesses (0.3 to 0.7). Both bars were missed, 0.95 for the ink map and 0.90 for the papyrus.

**Limits.** The pieces were cut by us from good sheets; real joins are rougher.

**Later.** At real touching joins the same score gave no clear answer: see score-at-real-joins.

**For others.** The look of papyrus changes within about half a millimetre along the sheet, so it can't bridge a real gap.

<a id="score-at-real-joins"></a>
### 4.20 The same score at real touching joins

*1 December 2026 · not shown · counted: once*

**Question.** Does the score that was learned on cut-up sheets recognise real joins where two traced pieces touch?

**What we did.** Another program of ours had corrected joins in three slabs of PHerc 0211. We scored them and, as a control, pieces from other turns at the same places. Of 90 entries only 22 could be scored.

**Result.** 9 of 15 corrected joins passed (0.60 [0.36, 0.80]), and 1 of 6 controls (0.17 [0.03, 0.56]). The ranges overlap, so nothing is shown.

**Limits.** Few joins, because the stored grids of small pieces did not reach the edge where they touch. In a second set of joins the controls scored like the candidates.

**For others.** Make the strips that are compared as small as the pieces; ours were too large for most of them.

<a id="chain-pieces-end-to-end"></a>
### 4.21 Chain traced pieces end to end

*2 December 2026 · did not work · counted: once*

**Question.** Where one traced piece ends and the next begins, is it the same sheet?

**What we did.** We took the joints between pieces of HerculeX in the plane of the sheet, on inner turns with known numbers.

**Result.** In half of the cases: 0.50 of 204 joints. Joints seen at two heights or more were worse (0.35), long ones worst (0.23).

**Limits.** The truth is our own careful turn numbering, inner turns only. One slab.

**For others.** A long common edge of two pieces is mostly a line where two sheets touch, not a cut through one.

<a id="carry-numbers-second-version"></a>
### 4.22 Carrying numbers up, second version

*3 December 2026 · worked in part · counted: once*

**Question.** Does the carrying of turn numbers pass if very small and thinly tied patches are left out?

**What we did.** We changed the first version for PHerc 0211 in one way: a number may pass a narrow neck only over several contacts, and very small patches get none. No new answers were looked at for this. Goals for this version were written down first, and a separate checker scored one run on other test slabs.

**Result.** It passed at first: one slab up 99.961 % of 144,806 judged points were right, two slabs up 99.913 % of 62,378.

**Limits.** Only two slabs up and only near the centre. The goals had been set anew after the first miss, and were written down before this test.

**Later.** On 15 December the same test was run again without the pieces traced on a second surface map. It failed: 9,984 points could be judged in the first slab, one patch was wrong, and the second slab was not reached. All 240,984 points numbered this way were taken back.

**For others.** Small patches on a thin neck are where numbers go wrong; leaving them out cost a few points in a hundred.

<a id="carry-numbers-up-slab-by-slab"></a>
### 4.23 Carrying turn numbers up from slab to slab

*3 December 2026 · worked in part · counted: once*

**Question.** Can turn numbers be carried into the next slabs through the part where two slabs overlap?

**What we did.** Neighbouring slabs of PHerc 0211 were traced separately but overlap. A point found in both keeps its number; from there the number spreads inside each piece and is checked against the sheets beside it. The goals were fixed first, among them not one small patch with a wrong majority. A separate checker scored one run on test slabs.

**Result.** The numbers held, the test was still missed. One, two and three slabs up 99.911, 99.992 and 99.967 % of the points were right, but 2, 1 and 1 small patches had a wrong majority.

**Limits.** Few points further out were reached.

**For others.** Reckon beforehand how likely a goal of no mistake at all is; with several hundred patches we should have expected one or two.

<a id="numbers-over-seven-slabs"></a>
### 4.24 Carrying turn numbers over seven and more slabs

*4 December 2026 · worked in part · counted: once*

**Question.** How far along the height can turn numbers be carried from one known slab?

**What we did.** With the rule that had passed for two slabs we went on in PHerc 0211, seven slabs down and seven up from one known slab, once each, and then a longer way down. Rule and goals were fixed first, and a separate checker scored each run.

**Result.** Part of the way counts: four slabs down and three up met every goal, then small patches of 98-160 points were one turn off. The count never slipped as a whole, and at each of the 14 steps at least 99.45 % were right. On the longer way everything judged was right (100 %), but fewer and fewer points were left until none came through.

**Limits.** Only the inner turns, and the number of points shrinks with every slab.

**Later.** The test that had allowed this rule failed when it was repeated on 15 December (see: carrying numbers up, second version).

**For others.** Watch the number of points as well as the share that is right; a chain can run dry without a single mistake.

<a id="grow-from-slab-to-slab"></a>
### 4.25 Growing new sheets from slab to slab

*4 December 2026 · did not work · counted: once*

**Question.** Can turn numbers be carried through the scroll by growing new sheets from each slab into the next?

**What we did.** From a slab of PHerc 0211 with known numbers we grew sheets into the next slab with two public tracing tools and gave a point a number only if at least two traces agreed. The new numbers were the start for the next slab. The rule was fixed on practice slabs and then run once on a longer way.

**Result.** The test says nothing, because of our own mistake: the program left out negative turn numbers, and 64,831 of the 64,954 points with agreeing traces had one. So 25 points were numbered in the first slab and the way ended there. On practice slabs none of 37,711 judged points had been wrong. The corrected version was tested once: in the first slab all 4,647 judged points were right, but from the fourth slab on all judged points were one turn too high.

**Limits.** Tested once, near the centre.

**For others.** Practise on cases with negative numbers too; ours had hardly any, and so the fault stayed unseen.

<a id="grow-new-surface-on-the-way"></a>
### 4.26 Growing new surface while the numbers are carried

*4 December 2026 · worked in part · counted: once*

**Question.** Can new surface be grown in each slab so that the carried numbers don't run out?

**What we did.** While carrying numbers up through PHerc 0211 we let tracing tools grow more surface from the numbered points. In the first form one trace was enough. In the second a point counted only if two different tools agreed. The second form was fixed first and scored once by a separate checker.

**Result.** The first form was given up before a test: among 411 neighbour pairs of newly grown surface 30.7 % had the same number on two sheets. The second met every goal for three slabs (99.987, 99.952 and 100 %), and the next two missed one goal (99.62 and 99.68 %). Those mistakes came from the carrying, not from the new surface.

**Limits.** One way through one scroll, and we had wanted a much longer one without a miss.

**For others.** Let two different tracing tools agree before new surface gets a number, and compare the order of neighbouring sheets.

<a id="join-two-blocks"></a>
### 4.27 Joining two separately numbered blocks

*4 December 2026 · worked in part · counted: once*

**Question.** Can two blocks that were numbered separately be joined into one count?

**What we did.** Two neighbouring blocks of PHerc 0211 share a thin overlap. Every surface point found in both votes for the shift between the two counts. The joint is accepted only with at least 1000 votes and a share of at least 0.95 for one shift; this rule was written down before the test.

**Result.** All 9 of 9 joints on practice blocks were exact, and so was the 1 joint of the test, with 2,875 votes. The clearest shares were near 1: at least 0.9933 of the votes for the true shift.

**Limits.** One single joint in the test, in the good middle part, and at the ends of the scroll the same rule refused every direct joint.

**Later.** The numbers against which the joint of the test was measured were taken back on 15 December, and with them the 209,876 points it had given.

**For others.** Join by many points in the overlap and refuse a split vote; a small minority was the edge of a whole sector with other numbers.

<a id="all-links-solved-at-once"></a>
### 4.28 All links of five slabs solved at once

*5 December 2026 · did not work · counted: once*

**Question.** Can one solution over all links carry the count from the core outward?

**What we did.** 13,811 pieces or parts of pieces were tied by three kinds of links: next layer in the surface map, same place in an overlapping slab, pieces that touch. The shifts with the least contradiction were found exactly. The numbers of a ring next to the core were left out and compared afterwards.

**Result.** On that ring it was right on 84.5 % of the flat sides, and on 93.7 % at best after pieces that lie on two sheets had been cut; 99 % was asked for. The errors are whole turns and grow along a chain: 100 % right after 2 links, about 67 % after 7.

**Limits.** The ring also served for tuning, so even the best share is on the kind side.

**For others.** A net of links can be free of contradictions and still be a turn off, because short loops cannot see an error that a whole branch shares.

<a id="chains-of-pieces-vote"></a>
### 4.29 Chains of pieces across ground without numbers

*5 December 2026 · worked in part · counted: once*

**Question.** Can chains of traced pieces carry the count over a stretch where no number is known?

**What we did.** A piece in one slab is linked to the piece that lies on it in the next slab. Chains of such links voted for one whole number, the shift between the two ends. A separate checker had shifted some ends by one turn, and we did not know which.

**Result.** In an early form 114 of 123 chains were right, and all 9 errors went the same way. Then a link had to be pure and two separate tracings had to agree, and in a test with a bar set before 229 of 229 were right.

**Limits.** One of several tries in the same part of the scroll; it holds for the flat sides and over at most four borders between slabs, and beside one fold it could never be tested. The numbers come from our notes of those days.

**For others.** Let a link count only if nearly the whole overlap goes to the same piece.

<a id="bridges-and-links-along-a-ray"></a>
### 4.30 Two new kinds of links between pieces

*5 December 2026 · did not work · counted: once*

**Question.** Do links taken from other tracings, or along a line through the roll, carry the count further out?

**What we did.** First we bridged two pieces where one larger trace of another tool runs over both. Then we linked each traced layer to the next traced one along a line outward, across overlapping slabs.

**Result.** The bridges were right in 54 % of the cases that could be checked, so they were dropped. With the links along a line the count reached 48-63 % of the outer pieces instead of 4 % at most, but only 89.5 % of the numbers were right.

**Limits.** Five practice slabs. The files of this test are gone; the numbers come from our notes of those days.

**For others.** A link to the next traced layer miscounts wherever a layer was not traced.

<a id="sure-links-nobody-used"></a>
### 4.31 Sure same-sheet links that were never used

*6 December 2026 · worked in part · counted: once*

**Question.** Why did more than two thousand sure same-sheet answers change so little?

**What we did.** Our net "same sheet or not?" had given 2,348 sure yes answers in one part of PHerc 0211, but the numbered area hardly grew. We followed each of these links through the program that grows the numbers.

**Result.** 2,142 of them, 91 %, were never looked at, because the growth reached neither end. Another 196 had no usable connection left in the program. Only 10 got as far as the next rule.

**Limits.** One part of one scroll and one growth rule. Whether the links are right was not asked.

**For others.** Before you gather more links, count how many of them the growth can reach at all.

<a id="numbers-down-from-the-top-part"></a>
### 4.32 Carrying numbers down from the top part

*7 December 2026 · did not work · counted: first look*

**Question.** How far down do the numbers of the top part reach?

**What we did.** We handed them on from slab to slab in half steps, in two ways that had to agree. Then two tracing tools started from the last slab with enough numbers.

**Result.** They died out: 90,288 points after one half step, 17,467 after four, 467 after six, though the two ways never differed. Of the 16 new starts none gave a pair of traces that passed.

**Limits.** Trials without an answer key. The new starts had a fault of our own: they gave the sheet tracer no direction.

<a id="join-pieces-by-links-alone"></a>
### 4.33 Joining strips by same-sheet links without turn numbers

*7 December 2026 · did not work · counted: once*

**Question.** Can strips without turn numbers be joined into large sheets by our net's same-sheet links alone?

**What we did.** We joined traced pieces of PHerc 0211 by same-sheet links and cut links that contradicted each other. Then we laid out the largest groups and counted the cells in which overlapping slabs put the same group at two different depths.

**Result.** We had to cut 29.5 % of the links. The 29 largest of 18,650 groups then held 95.6 % of the points. In the two groups that gave nearly all the surface 0.199 and 0.152 of the compared cells disagreed; with a limit of 0.10 none of the 195.76 cm² could be used.

**Limits.** The limit was written down after these numbers were known.

**For others.** A few wrong same-sheet links are enough to tie different turns into one group.

<a id="joining-the-lowest-part"></a>
### 4.34 Joining the lowest part to the rest

*6 to 7 December 2026 · did not work · counted: first look*

**Question.** Can the numbers of the middle of the roll be carried down to the lowest part?

**What we did.** We tried chains of traced pieces first. Then VC3D's grower was sent down slab by slab, in two separate lines. Each round began with a trial that needed 6 of 8 good traces.

**Result.** No. Not one of the chains was pure enough. In the trials the grower gave 0 and 4 good traces of 8, in a later round 8 and 7, and in the last one 2 and 3.

**Limits.** Good means here: the trace stays on one piece of another tracer. Our settings may be the reason for the failures. The numbers come from our notes of those days.

**Later.** Later tries found no number that stands out either; see the page turn-numbers.

<a id="sorting-out-wrong-links"></a>
### 4.35 Sorting out wrong links without knowing the numbers

*7 December 2026 · did not work · counted: once*

**Question.** Can wrong links between pieces be recognised by signs that need no turn number?

**What we did.** On 1,164 links with known numbers, 53 of them bad, we tried nine filters. The way to choose one was fixed before the numbers were looked at.

**Result.** No. With the best filter 96.62 % of the kept links were good, and 99.5 % had been asked for. It threw out 17 of the 53 bad ones.

**Limits.** Few bad links, so small differences between the filters mean nothing.

**For others.** Most bad links hung on pieces that lie on two sheets, so the mistake sits in the piece and not at the link.

<a id="sure-links-through-the-pressed-band"></a>
### 4.36 Sure links alone do not cross the pressed band

*7 December 2026 · did not work · counted: first look*

**Question.** Do the strictest links carry the count through the band where layers are pressed together?

**What we did.** From sure numbers below the band we let the count grow by the strict rule only and counted the pieces it reached above the band.

**Result.** It reached 3 of 295 pieces, all on one side of the roll. A test would have needed 200.

**Limits.** One band of one scroll. Only the reach was counted, not whether the numbers are right. The numbers come from our notes of those days.

<a id="why-growth-stops-on-the-flat-sides"></a>
### 4.37 Why the numbering stops on the flat sides

*7 December 2026 · did not work · counted: once*

**Question.** Why does the turn numbering stop on the flat sides of the roll, and can one more rule carry it on?

**What we did.** A new piece of PHerc 0211 got a number only when two different kinds of links agreed. We counted what was missing at the edge of the numbered area. Then we let a ladder of steps to the next sheet stand in for the second kind.

**Result.** The strips do run on: 96.5 to 98.4 % of the outer flat area hangs together with the inner part. But 91 to 93 % of the blocked pieces had agreeing links of one kind only. The new rule did not help: it reached 20 test pieces where 200 were needed.

**Limits.** The counts use no known number. They tell why the growth stops, not whether the outer links are right.

**For others.** Look for the rule that stops the growth before you ask for more data.

<a id="questions-lost-before-the-net"></a>
### 4.38 Same-sheet questions that never reached the net

*7 to 8 December 2026 · worked in part · counted: once*

**Question.** How many same-sheet questions never reach our net, and can they be saved?

**What we did.** Our net "same sheet or not?" sees each pair of traced pieces as a small cut-out built by another program. That program silently skipped some pairs. In one part of PHerc 0211 we counted the skips and their causes and changed the builder in three small ways.

**Result.** 3,770 pairs, 28.8 %, had got no cut-out, most of them because the two pieces lay on top of each other. Two changes passed the checks set before and raised the sure yes answers from 4,483 to 6,072. The third got sure answers for only 6.5 % of its pairs and was thrown out.

**Limits.** The new answers were tested for agreement with each other. The full test on known ground was never made.

**For others.** Let a program report what it leaves out: here more than a quarter of the questions was missing.

<a id="which-evidence-is-right-in-a-dispute"></a>
### 4.39 Which evidence is right when two kinds disagree?

*8 December 2026 · worked in part · counted: once*

**Question.** When the contacts in the surface map and the links between overlapping slabs ask for different turn numbers, which of them is right?

**What we did.** We took the pieces that the mending program had held back because its evidence was split, and looked at those that our careful numbering knows.

**Result.** The contacts in the map were right on 29 / 30 pieces, the links between slabs on 30 of 39. We had expected the opposite order.

**Limits.** Few pieces, all close to our careful numbering. The next version of the program used this order and still mended nothing.

**For others.** Measure your sources of evidence against each other before you let them vote.

<a id="drop-links-that-break-small-loops"></a>
### 4.40 Dropping links that break small loops

*9 December 2026 · worked in part · counted: once*

**Question.** Does it help to drop links that break small closed loops before the numbering?

**What we did.** Round a closed loop of three or four links the steps must add up to zero. We dropped links that sit in more broken loops than sound ones and then numbered known ground of PHerc 0211, with planted errors and false links, by a plain majority.

**Result.** Wrong numbers fell from 24.5 % to 18.4 %, and 143 instead of 140 of 350 planted errors were mended. On 3,000 further examples, with a slightly different numbering rule, it was 18.42 % against 25.95 %.

**Limits.** The step was chosen on the first set of examples, and the final test was never made.

**For others.** Three or four links that do not add up point to a wrong link without any known number.

<a id="harder-lessons-for-the-link-net"></a>
### 4.41 Harder lessons for the net that finds wrong links

*9 December 2026 · did not work · counted: once*

**Question.** Does the net that finds wrong links get better when it trains on the kinds of error it missed?

**What we did.** We trained our small net for links again with more examples of the errors it had missed: whole blocks and half regions of PHerc 0211 with a wrong number. Both nets then took the same new set of planted errors.

**Result.** The new net mended 343 of 714 errors, the old one 330 and a plain majority 220. But where more links were false it also gave 1.144 % wrong numbers, over the limit of 1 %. We kept the old net.

**Limits.** Planted errors on known ground, one training each.

**For others.** More lessons on the missed errors found a few more of them and also raised the false alarms.

<a id="closed-loops-do-not-exist"></a>
### 4.42 Same-sheet links that glue neighbouring turns together

*9 December 2026 · did not work · counted: once*

**Question.** Can loops of same-sheet links that go once round the axis serve as a check of the turn count?

**What we did.** We looked in the graph of all same-sheet links for loops that wrap the axis, and for how often such links join two layers that lie side by side.

**Result.** No loop wrapped the axis. In the two slabs checked 99.3 % and 98.9 % of the pairs of neighbouring layers lay inside one linked group, so the links glue turns together and a numbering made from them is wrong.

**Limits.** Two slabs only, with one set of links.

**For others.** With same-sheet links, check first that two layers side by side do not end up in one group.

<a id="trained-link-checker-on-real-ground"></a>
### 4.43 The trained link checker on real ground

*9 December 2026 · not shown · counted: once*

**Question.** Does the trained net that finds wrong links also hold up on real ground, where our careful numbering tells the answer?

**What we did.** We left parts of the careful numbering out in turn and let the net number them, once as they were and once with whole blocks moved by one turn. A plain solve without any net did the same.

**Result.** With nothing moved the net was never wrong in 4,482 answers. With moved blocks it was wrong 7 times in 4,370, and in one part of the scroll the upper bound came out at 1.02 %, just above the 1 % we had allowed. The plain solve made no mistake at all and answered more often.

**Limits.** The careful ground holds almost no reading errors, so this shows false alarms and not what the net can catch.

**For others.** On clean ground a trained checker adds nothing over the plain method, so compare it there first.

<a id="find-wrong-links-on-a-bench"></a>
### 4.44 Which way finds a wrong link between pieces best?

*9 December 2026 · worked in part · counted: once*

**Question.** When links between neighbouring pieces are made wrong on purpose, which of our methods finds them without blaming right ones?

**What we did.** We made small test graphs from ground of our careful numbering and planted wrong links and misread contacts. A small trained net, a plain solve, a search over cuts and several mixtures had to give each piece its number. The bar, at most one wrong answer in a hundred, was set beforehand.

**Result.** Only the trained net stayed under the bar: 0.40 % of its 39661 answers were wrong, and it mended all planted errors in 220 of 341 cases. The plain solve gave 10.4 % wrong answers and the search 8.6 %.

**Limits.** The errors were planted by us, in small windows. On the real map the same net failed (see the next records).

**For others.** A bench with planted errors ranks methods, but it does not license the winner for the real map.

<a id="all-same-sheet-links-as-one-graph"></a>
### 4.45 All same-sheet links as one large graph

*10 December 2026 · did not work · counted: once*

**Question.** Do same-sheet links, taken together, give sheets that go once round the roll?

**What we did.** We joined the traced pieces of PHerc 0211 by all links that say "same sheet" and followed the joined pieces round the roll.

**Result.** They ran together into one giant group of 7,018 cm² that met itself 18,668 times after one or more whole turns, which a single sheet cannot do.

**Limits.** All links counted alike.

**For others.** A few wrong links among many right ones tie all turns together.

Told at length on the page *turn-numbers*.

<a id="cut-links-until-no-contradiction"></a>
### 4.46 Cutting links until nothing contradicts itself

*10 December 2026 · did not work · counted: first look*

**Question.** If the links that lie on the most contradictory loops are cut, one after the other, does the graph of all pieces become free of contradictions?

**What we did.** In a graph of all traced pieces and their same-sheet links the program cut, round by round, the links that broke the most failing loops, and counted again.

**Result.** After 12,400 cuts in 1,253 rounds about 1,610 contradictions were left and their number no longer fell, so we stopped it.

**Limits.** The run was broken off after half an hour and wrote no files. The number of loops left is from its log.

**For others.** The contradictions sit all over the graph and not in a few bad links.

Told at length on the page *turn-numbers*.

<a id="links-between-overlapping-slabs"></a>
### 4.47 Do links between overlapping slabs keep the turn?

*10 December 2026 · worked in part · counted: once*

**Question.** Where the same sheet is traced in two overlapping slabs, does the link between the two pieces keep the turn number?

**What we did.** We linked pieces of neighbouring slabs that lie on each other for at least 20 points with the same direction. On our careful numbering, where both sides are known, we read the difference of the two numbers; bars were fixed first.

**Result.** None of 3239 links was wrong.

**Limits.** This is the best traced ground. Outside it the same kind of link, carried over several slabs, was often one turn off.

**For others.** A link that never errs on good ground still errs where sheets touch.

<a id="links-across-the-border-of-the-crushed-part"></a>
### 4.48 Links between slabs at the border of the crushed part

*10 December 2026 · did not work · counted: first look*

**Question.** Do links between slabs carry turn numbers into the crushed part of the roll?

**What we did.** Same-sheet links join strips of neighbouring slabs. At the border of the crushed part of PHerc 0211 we counted how often the best-guess numbers at the two ends of such a link agree.

**Result.** Between the first two slabs 2,288 of 3,062 links agreed. One slab further only 64 of 1,161 did, with offsets from -49 to +19 turns.

**Limits.** Both sides carry best-guess numbers, so this does not say which side is wrong.

<a id="what-two-wrong-regions-had-in-common"></a>
### 4.49 What two wrongly numbered regions had in common

*10 December 2026 · worked in part · counted: first look*

**Question.** In our test of letting in whole regions two came out wrong; what was the cause?

**What we did.** We ran the test again exactly and held every part of the two regions against our careful numbering.

**Result.** In both a single part was wrong, and it was tied to the rest only inside a piece that runs over two fused layers. The check had passed one of them on 50 pairs with 0 disagreements. A rule against such ties would split 361 of the 421 regions.

**Limits.** Two cases only, and the rule was not tested here.

**For others.** A piece that runs over two fused layers carries a wrong number into everything tied to it.

<a id="why-the-climb-stops"></a>
### 4.50 Why the climb from slab to slab stops

*10 December 2026 · did not work · counted: once*

**Question.** When the climb that starts from our careful numbering stops at one piece, is that piece alone to blame?

**What we did.** We took the piece away and let the climb run again, then set the next one aside as well. After that we sorted all pieces that it had not reached by what keeps them out.

**Result.** No: without the first piece it stopped at the next one at once, and without both it won only 0.23 cm2. Behind some 230 blocked groups of points wait 4,906 cm2, but lifting any single kind of block frees at most 1.2 cm2.

**Limits.** The areas are estimates and count overlapping slabs twice.

**For others.** Before you mend the spot where a program stops, count what waits behind all the others.

<a id="looser-links-at-slab-edges"></a>
### 4.51 A looser rule for links between slabs

*11 December 2026 · did not work · counted: once*

**Question.** If small pieces at the slab edges may be linked with fewer common points, are the new links right?

**What we did.** The rule asked for a tenth of the common points it had asked for before. All new links whose two ends our careful numbering knows were counted once; the bar was set first.

**Result.** 249 / 263 new links were right (94.7 %), and 99.5 % had been asked.

**Limits.** The wrong links were not at the edges but where larger pieces touch.

Told at length on the page *turn-numbers*.

<a id="carry-numbers-only-by-double-links"></a>
### 4.52 Carrying numbers only where two links agree

*11 December 2026 · did not work · counted: once*

**Question.** What if a piece takes a number from the slab below only when at least two linked neighbours agree?

**What we did.** We tried this stricter rule from one slab with careful numbers upward.

**Result.** It died at the first step: 216 pieces had exactly one linked neighbour and only 2 passed.

**Limits.** Between two slabs a piece has mostly one partner, so there is nothing that could agree.

**For others.** Count how many neighbours a piece has before you ask for a majority.

<a id="one-number-for-a-whole-slab"></a>
### 4.53 One number for the shift of a whole slab

*11 December 2026 · worked in part · counted: first look*

**Question.** If each slab were numbered rightly inside, could the links to the next slab fix the one number by which the two differ?

**What we did.** On slabs with careful numbers we let all links between two neighbouring slabs vote on that one shift.

**Result.** All 15 pairs of slabs got the right shift, and at least 94.9 % of the links voted for it.

**Limits.** An upper bound: the careful numbers were made in part with such links. A way to number each slab rightly inside was missing.

**For others.** Many links that vote on one number do better than a long row of small decisions.

<a id="what-the-slab-edges-cost"></a>
### 4.54 What the cuts between slabs cost

*11 December 2026 · worked in part · counted: once*

**Question.** We trace the scroll in slabs; do the cuts between them cost us connected pieces?

**What we did.** For all traced pieces we compared the share without any link and the share that fails the check with the distance to the next slab edge and to the edge of larger working blocks.

**Result.** Larger blocks cost nothing. At slab edges .74 of the area had no link, against .26 in the middle, which adds up to about 640 cm2.

**Limits.** A census, no test of a remedy. A looser rule for links at the edges was tried next and let in wrong links.

**For others.** Let slabs overlap generously and allow small pieces to be linked there.

<a id="ten-more-slabs-broke-the-numbering"></a>
### 4.55 Ten more slabs broke the numbering

*12 December 2026 · did not work · counted: once*

**Question.** If ten slabs that the solver had never been given are added, does it number the whole roll in one piece?

**What we did.** The slabs had long been traced but were missing from a list. We added them, let the unchanged solver run, and scored the well known part again. The truth here is our own careful numbering.

**Result.** It did become one piece. But in the well known part only 1/116 of the surer pairs was right, against 3352/3466 without the new slabs: the links through them had pulled it out of place.

**Limits.** Later that day we found that the single links through the new slabs were as good as elsewhere; the errors had added up over long chains of them.

**For others.** After every addition score the old known ground again; one connected piece is no proof.

<a id="tie-the-lowest-part-to-the-rest"></a>
### 4.56 Tying the lowest part of the scroll to the rest

*12 December 2026 · did not work · counted: once*

**Question.** Which single number ties the count in the lowest part of the scroll to the count in the rest?

**What we did.** We held both parts fixed and tried all numbers through the slabs in between. As a control we cut the well known part in the same way and tied it again.

**Result.** No number stands out: the best leads by 0.002 % of the evidence. In the controls the true one was always found, with a lead of 0.6-2.3 %.

**Limits.** There is no careful number in the lowest part to check anything with.

Told at length on the page *turn-numbers*.

<a id="unwrapping-like-a-radar-map"></a>
### 4.57 Unwrapping the links like a radar map

*13 December 2026 · did not work · counted: once*

**Question.** Radar maps are unwrapped by finding the smallest set of cuts that removes all contradictions; does that work for the links between our pieces?

**What we did.** We solved the graph of all same-sheet links exactly that way and compared it with a plain chain of the most trusted links. First we planted errors in a part without contradictions, then we asked our careful numbering. The bars were fixed first.

**Result.** With planted errors it was far better (0.95 against 0.48 of the pieces right). On real links it was worse: 0.349 against 0.617.

**Limits.** The careful ground that could be used for this holds only a few hundred linked pieces. The method cut links inside pieces and kept those between slabs, which seems to be the wrong way round.

**For others.** Planted random errors flatter a method; real errors come together and in the same places.

<a id="does-writing-go-on-over-a-cut"></a>
### 4.58 Does the writing go on over a cut?

*22 December 2026 · did not work · counted: once*

**Question.** Can the ink on both sides of a cut tell the right neighbour from the piece one turn further?

**What we did.** We cut inked windows of Paris 4 in the middle and took 1 mm of papyrus away. The left half then had to choose between its true right half and the one a turn away, by the height of its lines.

**Result.** The true half won in .620 of the pairs [.55, .69], where guessing gives .50; we had asked for .80. A second program counted .625.

**Limits.** A clean cut in a clean window is the easy case; real pieces end where the papyrus is damaged. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** One joint decides too little to order pieces by it.

<a id="longer-public-pieces-as-glue"></a>
### 4.59 Longer public pieces as glue between our strips

*28 December 2026 · not shown · counted: twice*

**Question.** Can longer public pieces of PHerc 0211 tell us the turn number of our own short strips?

**What we did.** A long piece touches many of our strips, so a strip without a sure number can take it from its neighbours on the same piece. We used the public pieces of ROSSAAT and asked whether the new numbers agree with our second program.

**Result.** In three classes of strips they agree on .849, .562 and .476 of the area; .90 was asked. No strip got a better grade.

**Limits.** Whether the glue or our own strips are wrong there is not shown.

**For others.** What held near the middle of the roll failed further out, so test each distance from the centre by itself.

Told at length on the page *turn-numbers*.
