# 6. Judges and checks

64 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 6.1 | [Hand-made rules never say yes](#yes-no-rules-never-say-yes) | Never: 0 of 5 and then 0 of 7 known windows passed. They also passed none of 16 empty places. | did not work | once |
| 6.2 | [Does our reading chain match the team's maps?](#our-chain-against-the-teams-maps) | Yes: r 0.977 and 0.978 on PHerc 0343, and 0.972 on PHerc 0211. With the depth turned round it was 0.30. | worked | once |
| 6.3 | [The same fit twice is not the same](#is-a-fit-repeatable) | The two spiral runs had nearly the same loss (235.3 and 235.8) but surfaces a median of 2.22 voxels apart. The Lasagna runs lay 2.67 apart, only because sums were added in another order. | worked in part | once |
| 6.4 | [A depth rule that threw out known letters](#a-depth-rule-that-threw-out-letters) | No: it kept only 9 of 24 marks on one strip. It was loosened to a first filter. | did not work | once |
| 6.5 | [An AI judge of ink maps needs examples first](#ai-judge-needs-solved-examples) | Without examples it named nothing on all 27 squares, the known ones too. With examples it said yes at 2 of 2 squares of our own map of the known sheet and at 0 of 15 turned ones. | worked in part | once |
| 6.6 | [Which number tells the right layer order?](#number-for-the-right-layer-order) | The plain share fails: 10.7 % against 4.6 %, 2.32 times. The stroke count passes: 0.177 % against 0.000 %. | worked in part | once |
| 6.7 | [Rounded positions make false laps](#rounded-positions-make-false-laps) | The rounding made them: 31 pieces with rounded points, 1 with exact ones. A point that lands across the start ray adds a whole turn. | worked in part | once |
| 6.8 | [Turned layers are no silent control at every depth](#turned-layers-are-not-silent) | Only at the sheet's own depth: there the turned order marks about 0. One sheet face away it answers too, on up to 57 % of a square, probably to the outer faces of the neighbouring sheets. | worked in part | first look |
| 6.9 | [Folder names are not piece numbers](#folder-names-are-not-piece-numbers) | No. In many slabs the two numbers are shifted, in the worst one for 0.91 of the area. Some strips had taken another piece's turn number. Since then every folder is matched by where its points lie. | worked in part | once |
| 6.10 | [A row finder that also likes turned maps](#row-finder-and-turned-maps) | No. The right maps scored 3.40 and 4.06 and the reversed ones 0.62 and 0.88, but the turned ones scored 4.10 and 6.27, and less than 1.0 had been asked for. It answers to any regular pattern of marks. | did not work | once |
| 6.11 | [A check that stops a run which cannot show anything](#count-the-input-before-a-run) | On the input of the empty test it found 0 usable rows in 11 of 11 slabs and refused. On a good input it counted 5,210 rows, of which 3,071 could change the result, and let the run pass. | worked | once |
| 6.12 | [Do our own sheets give the published ink map?](#own-sheets-at-a-published-place) | Yes, at this one place. The maps of our strip go along with those of the published sheet at a correlation of 0.85 (Reader V3) and 0.87 (Argus V3), in reversed order at -0.10 and -0.08. The later sheet gives 0.898 and 0.940. | worked in part | once |
| 6.13 | [An inverted or shuffled scan still shows the rows](#inverted-or-shuffled-scan-is-no-control) | No. With inverted greys both readers still showed the rows, stronger in the right layer order than in the turned one. With shuffled layers the rows were much fainter, but 4 of 45 low pieces still passed. | did not work | once |
| 6.14 | [Are rows in the turned map the next sheet's?](#rows-in-the-turned-map) | Not shown. 0.30 of them did on the outer side and 0.29 on the inner one; the forecast was 0.50, and chance gives 0.25. Rows moved by half a line did hardly worse. | not shown | once |
| 6.15 | [Finding lines of writing in torn strips](#finding-lines-in-torn-strips) | Through 16 of 21 outlines the first version could not see any line. The second passed at 4 of 14 places (11 needed), the third at 14 of 20 (15 needed). The third also answered to reversed maps, 0.124 and 0.187 where 0.05 was allowed. | did not work | once |
| 6.16 | [One pooled front and back number is a poor meter](#one-pooled-front-and-back-number) | For Argus V3 (ruiconte) the pooled ratio ran from 0.43 to 2.33 when the surfaces were drawn anew at random. Leaving out a single surface moved it from 0.60 to 0.78. So the number says little. | did not work | once |
| 6.17 | [Seven checks for a mark gave no steady verdict](#seven-checks-for-a-mark) | Only 15.0 % passed the first five. And on the same papyrus the verdict changed with the sheet it was read on and with where the picture was cut. | did not work | once |
| 6.18 | [The same papyrus laid twice: the same answers?](#same-papyrus-laid-twice) | In part: the middle agreement was 0.564, and 0.61 to 0.94 where much papyrus is shared. Single marks were found again in only 30 of 114 cases. And the maps of the turned layers agreed just as well (0.564). | worked in part | once |
| 6.19 | [Three readers agree on pure air too](#readers-agree-on-pure-air) | No. All three agreed on 100 % of the area of air and of plain grey, and on 98 % of the noise. | did not work | once |
| 6.20 | [Papyrus with ink that looks blank to our tests](#windows-with-ink-that-look-blank) | On 38 % of these windows the tests were silent. So a sheet that looks silent to them is no evidence of bare papyrus. | worked in part | once |
| 6.21 | [Do the next sheets repeat the lines?](#do-the-next-sheets-repeat-the-lines) | None of the 8 pairs with a next sheet matched, none of the 8 with a far one and none of 16 scrambled ones. But within our practice sheets themselves the test saw the match in only 2 of 4. | worked in part | once |
| 6.22 | [On short strips a test for rows mostly guesses](#short-strips-hide-rows) | On strips 1,024 px tall it chose the right one 70 times and the wrong one 21 times, and gave no word otherwise. At 2,560 px it was 148 to 11. With noise alone it still chose one 28 and the other 32 times. | worked in part | once |
| 6.23 | [Does a broken connection read as empty scan?](#does-a-network-fault-read-as-air) | Only one old library (zarr 2) returned zeros without a word. The Challenge team's own reader stops with an error, so no fix was needed. | not shown | once |
| 6.24 | [How much writing would our search have missed?](#how-much-writing-would-our-rule-miss) | At the strength of the published lines the two readers found 3 and 6 of 16 such areas. With the bar that a search over 53 areas needs, they found 0 of 16. | did not work | once |
| 6.25 | [Which score finds planted lines best?](#which-score-finds-planted-lines) | The plain line rhythm of the front was best with .53 of the copies found; with the turned back taken off it was .31. Of the copies of the second example it found .06, no more than chance. | worked in part | once |
| 6.26 | [How small a gain can 47 windows show?](#smallest-gain-that-can-be-seen) | 4.2 points over all pieces of ink and 9.4 points for the faint ones. Only 33 of the 47 windows hold enough ink to count. | worked in part | once |
| 6.27 | [Does a letter's old place still look like ink?](#a-letters-old-place-without-its-ink) | Can't tell. The old place stood +.0557 [-.0079, +.1192] above other bare papyrus, and the scaling's share of it was +.0197 [-.0114, +.0508]. The ink itself added +.0547 [+.0247, +.0846]. | not shown | once |
| 6.28 | [How many places does a lesson test need?](#how-many-places-a-test-needs) | About 80 places on each side to see a gain of +.01 in 80 % of tries, 40 for +.013 and 20 for +.018. Places matter more than starts: the scatter by place was .0059, by start .0033. | worked in part | once |
| 6.29 | [Two halves of a scroll without shared papyrus](#two-halves-without-shared-papyrus) | The program stands and has a self-test. We found no result that was made with such a split. | built, never tested | first look |
| 6.30 | [How many starts does a fair comparison need?](#how-many-starts-a-comparison-needs) | With six starts a true +.030 was seen in 71 to 82 % of the worlds, with three in 30 to 62 %, at the same cost. Drawing errors also by whole sheets cost 4 to 15 points of that, but without it false words ran up to 39 %. A better formula for the range won part of it back: 73 to 79 % instead of 60 to 69 %. | worked in part | once |
| 6.31 | [How often our ranking errs when all are equal](#false-words-when-all-are-equal) | With the scatter of our first real look 2.2 % of the worlds held a false word. It rose to 9.3 % when the starts scattered widely and one candidate was twice as noisy, and to 23.5 % when places of one sheet shared 20 % of their luck. | worked in part | once |
| 6.32 | [A control that hung on one lucky split](#control-that-hung-on-one-split) | The first answer, 1.94 on PHerc 0814 and .36 on PHerc 0139, is withdrawn. With 20 other ways of halving the number on PHerc 0814 ran from .44 to 2.73, middle .95. | test was faulty | withdrawn |
| 6.33 | [A program that asks whether marks lie in known rows](#do-marks-lie-in-known-rows) | Without lines it says yes in at most 1.2 % on 22 kinds of strips. It finds lines that hold half the marks in 80 % of tries, three tenths in 28 %. On public papyrus it gave +.18 [+.07, +.26]; on wholly new pieces nothing was shown. | worked in part | once |
| 6.34 | [A second reader finds that a night run would stop](#second-reader-of-a-program) | The run would have stopped at the 77th of 373 sheets, at every start. The list promised 163.0 cm²; at most 138.2 could be read. | worked in part | once |
| 6.35 | [Does a Mac's graphics chip repeat its answers?](#does-the-graphics-chip-repeat) | Mostly: 12 of 1,872 answers differed. In 5 of them the first pass was wrong and moved a window's score by up to .17, without a message. They were tied to no reader and no place. | worked in part | twice |
| 6.36 | [Does an ink map look like lines of handwriting?](#does-a-map-look-like-lines) | Not settled: a true map got the higher answer in .645 [.46, .80] of pairs, where a half is guessing. It was not shown to be better than plain measures. | not shown | once |
| 6.37 | [How high can a score go with these labels?](#how-high-can-a-score-go) | It gets .805 on all marks and .905 on the clear ones. That is a rough upper mark for what these labels can show, not for what the scan holds. | worked in part | once |
| 6.38 | [How many letters show that ink is brighter?](#letters-needed-to-see-brightness) | 15 letters at 5 places show it in 0.18 of the tries, 160 letters at 20 places in 0.83. If three in ten letters are wrong the latter falls to 0.64. | worked in part | first look |
| 6.39 | [Short trainings as a cheap test](#short-trainings-as-a-test) | In part: they cost a twentieth and show .23 to .38 of the gain. That finds large effects cheaply; it can't throw small ones out. | worked in part | once |
| 6.40 | [Ten ways to judge readers with less noise](#ten-calmer-ways-to-judge) | None held. Counting only bare papyrus near the letters had 86 % of the usual error where it was found, and 99 % [91, 107] on new pairs. | did not work | once |
| 6.41 | [Two readers agree where there is no ink too](#two-readers-that-agree-beside-ink) | No. It follows them at .90, and at .88 where they lie beside the labelled ink. | did not work | once |
| 6.42 | [Why small gains between two readers stay unseen](#why-small-gains-stay-unseen) | With 3 starts in 38 to 43 % of tries, with 8 in 81 %. 85 % of the luck of a start moves all places together, so more places don't cure that part. | worked in part | once |
| 6.43 | [Wider drawing can pass for better reading](#wider-drawing-or-better-reading) | Only in part. For clear marks a winner by width alone lost 62 to 87 % of its gap and was caught; for faint marks it lost 24 to 32 % and was missed. A winner by true contrast lost 32 to 68 % on clear marks and was sometimes flagged wrongly. | worked in part | first look |
| 6.44 | [One fixed quick check for all our readers](#one-fixed-quick-check) | 90 windows at 57 places of three scrolls. Differences under about .03 can't be told apart. Other programs of ours got the same numbers for four versions. | worked | twice |
| 6.45 | [Ranking readers on papyrus without labels](#ranking-readers-without-labels) | The gates were never read on real maps, because the reading they waited for never came. The made-up maps showed that the first gate could pass although the ruler was useless: its number held the labels it was tested against, a likeness of .99. With the bare papyrus taken from another sheet it gave anything from -.54 to +.31. | built, never tested | first look |
| 6.46 | ['Which way is up' does not prove writing](#which-way-is-up-is-not-enough) | No. Made-up bands that are heavier on top leaned by 3 to 6 spreads, with no letter in them. Asked in four ways at once (upright, turned, mirrored, flipped), the same bands gave .8, -1.2, .7 and -.1. Raw bare papyrus of PHerc 0139 did not lean: -.6, .1 and .1. | worked in part | first look |
| 6.47 | [A simple rule from other scrolls as a second witness](#simple-rule-from-other-scrolls) | No: the known lines got 0.609 on our own sheets, the net's marks on bare papyrus 0.671, where a half is guessing. Its good start, .707 [.635, .775] on the published lines, only showed that it likes what the nets like. | did not work | twice |
| 6.48 | [AI judges against a plain number on faint maps](#judges-against-a-plain-number) | On the fresh fields the judges were ahead: .89 [.65,1.00] against .67. On the eight real weak fields, used for practice, it was the other way round: .80 against .97. So it is not settled. | not shown | once |
| 6.49 | [AI judges against a stricter threshold](#judges-against-a-stricter-threshold) | Not shown. The judges did raise the share of ink from .728 to .815 and kept 83 % of the known ink. But cutting the map harder did as well at the same number of pixels: judges less that cut -.042 [-.147, +.064]. They did as well on mirrored fields, so they went by form and not by letters. | not shown | twice |
| 6.50 | [Can AI judges name single letters?](#can-ai-judges-name-letters) | No: of 71 sure letters 22 were wrong; 1 in 20 was allowed. On bare papyrus and turned letters they were never sure. Of 29 letters that were sure in two draws 6 were wrong both times. | did not work | twice |
| 6.51 | [Can a scribe's own letter shapes pick the true line?](#a-scribes-own-letter-shapes) | Yes on this scroll. With the scribe's own shapes the true text was among the first ten for 14 of 14 lines, with drawn letters for 5. The order of Greek letters alone betrays little: forwards beat backwards on 9 of 14 lines. | worked in part | first look |
| 6.52 | [Do false marks go through to the next turn?](#do-false-marks-go-through-the-roll) | No. The likeness was +.01 +- .02 over 77 pairs of sheets. | worked in part | once |
| 6.53 | [Does the hand of one scribe help to name letters?](#hand-of-one-scribe) | No answer. The program had a fault: with nothing written it said 'closed' in 25 of 25 cases, where a fair one says so in about 80 of 100. With eleven letters the scribe's hand was not better than plain drawn letters. | stopped | first look |
| 6.54 | [Taking the turned back off the front](#right-way-less-turned-back) | It cuts both ways. Bare fields are loud or quiet both ways alike (+.85), so it takes livelier papyrus out. But .35 of the ink's effect shows from behind too: the front alone is right in .93 [.78,1.00] of pairs, less the back in .71 [.44,.95]. | worked in part | once |
| 6.55 | [Which plain number of an ink map finds faint writing?](#which-number-finds-faint-writing) | At a fifth the mean answer of the net was about twice as good as the share over a half (ratio 2.0 and 2.1). But it was right in only .54 to .70 of pairs, where a half is guessing. No filter did better in practice. | worked in part | once |
| 6.56 | [A better depth score, but no better reading](#a-better-depth-score-is-no-better-reading) | No. After the move 8 of 8 squares passed the measure, before it 5 of 9, but the reader gained nothing: -.007 ± .007. | not shown | once |
| 6.57 | [Can AI judges see ink in the bare greys?](#ink-in-bare-greys-without-a-net) | They marked 3 of 8 written sides and 0 of 8 backs, so the test ended there. All marked places were on Paris 4, 3 of 4. | did not work | once |
| 6.58 | [Half of the pixels can't check the other half](#every-second-pixel-is-no-witness) | The two halves agree in 96 to 100 of 100 cases, so the second half says nothing new. | did not work | once |
| 6.59 | [Is a second net a second witness?](#is-a-second-net-a-second-witness) | No. On the bare edges it repeats .62 of the first net's false marks. | did not work | twice |
| 6.60 | [Older squares of PHerc 0211 beside known writing](#older-squares-beside-known-writing) | Only 5 of 106 are, so the comparison was not made. | stopped | twice |
| 6.61 | [Fewer right squares as the run went on](#fewer-right-squares-as-the-run-went-on) | No fault was found, and the three repeats were the same to the bit. The share had fallen from 10 of 24 to 2 of 19, which luck alone gives with a chance of .016. | not shown | once |
| 6.62 | [Do turned backs stay quiet behind known writing?](#do-turned-backs-stay-quiet) | Yes. 10 of 15 fronts were marked and 0 of 15 backs. | worked in part | twice |
| 6.63 | [Does known writing survive under a mask?](#writing-half-covered) | Yes. 11 of 15 were marked under masks, 10 of 15 without. | worked in part | twice |
| 6.64 | [Did the AI judge look at every picture?](#did-the-judge-look-at-every-picture) | Under the first instructions a judge took 1.4 to 1.9 minutes; those judges were set aside unread. With one note a picture it took 3.3 to 4.3. In the last five orders 20 fresh judges worked and none had to be replaced. | worked | once |

## The tests one by one

<a id="yes-no-rules-never-say-yes"></a>
### 6.1 Hand-made rules never say yes

*24 November 2026 · did not work · counted: once*

**Question.** Do our yes/no rules for a find say yes to letters that are known?

**What we did.** Rules for strength, rows and a turned-back control were set by hand and tried on known letters and on empty places.

**Result.** Never: 0 of 5 and then 0 of 7 known windows passed. They also passed none of 16 empty places.

**Limits.** Read once on the Mac's graphics chip.

**For others.** A rule that never says yes looks safe and is useless; try it on a yes first.

<a id="our-chain-against-the-teams-maps"></a>
### 6.2 Does our reading chain match the team's maps?

*23 to 25 November 2026 · worked · counted: once*

**Question.** Do our own steps from scan to ink map give the same map as the Challenge team's?

**What we did.** We rendered published sheets of PHerc 0343 and PHerc 0211 ourselves, read them with Reader V3 and Argus V3, and compared the result with the published maps. As a control the depth order was turned round.

**Result.** Yes: r 0.977 and 0.978 on PHerc 0343, and 0.972 on PHerc 0211. With the depth turned round it was 0.30.

**Limits.** Read once on the Mac's graphics chip.

**For others.** Check the direction of the layers first; the wrong one looks like bad ink.

<a id="is-a-fit-repeatable"></a>
### 6.3 The same fit twice is not the same

*22 to 25 November 2026 · worked in part · counted: once*

**Question.** How far apart are two runs of one and the same fit?

**What we did.** We ran a spiral fit twice on the Mac's graphics chip, and a Lasagna fit on the processor with one and with two threads.

**Result.** The two spiral runs had nearly the same loss (235.3 and 235.8) but surfaces a median of 2.22 voxels apart. The Lasagna runs lay 2.67 apart, only because sums were added in another order.

**Limits.** Two fits on one machine.

**For others.** A change must move the surface by more than a second run does before it counts.

<a id="a-depth-rule-that-threw-out-letters"></a>
### 6.4 A depth rule that threw out known letters

*26 November 2026 · did not work · counted: once*

**Question.** Does a strict rule for how ink fades with depth keep marks on known writing?

**What we did.** The rule wanted marks to fade quickly past the best depth. We tried it on the published lines of PHerc 0211.

**Result.** No: it kept only 9 of 24 marks on one strip. It was loosened to a first filter.

**Limits.** Read once on the Mac's graphics chip.

**For others.** Try every filter on known writing before it may throw anything away.

<a id="ai-judge-needs-solved-examples"></a>
### 6.5 An AI judge of ink maps needs examples first

*29 November 2026 · worked in part · counted: once*

**Question.** Can an AI model tell maps of a known sheet from the same maps read with turned layers?

**What we did.** The squares were numbered, and the AI didn't know which was which. In a first try it got no examples. Later it was shown solved examples and asked about other squares.

**Result.** Without examples it named nothing on all 27 squares, the known ones too. With examples it said yes at 2 of 2 squares of our own map of the known sheet and at 0 of 15 turned ones.

**Limits.** Only two known squares, and the examples showed the same papyrus, so the AI may have been led. The pile held other squares, which are not part of this test.

**Later.** Later looks showed that careful AI judges also mark bare papyrus, and that they can be sure and wrong (see the lab notes).

**For others.** Show the judge solved examples first, and put turned layers into every pile.

<a id="number-for-the-right-layer-order"></a>
### 6.6 Which number tells the right layer order?

*29 November 2026 · worked in part · counted: once*

**Question.** Which simple count on a reader's map is clearly higher in the right order of the layers than in the turned one?

**What we did.** On our own sheets at a practice place of PHerc 0211 we counted two things in both orders: the share of px over one half, and the share of px that stand out from their surroundings at the width of a stroke. A count had to be 3 times as high in the right order.

**Result.** The plain share fails: 10.7 % against 4.6 %, 2.32 times. The stroke count passes: 0.177 % against 0.000 %.

**Limits.** The stroke count was empty in both orders on 2 of 5 pieces, and it also follows the contrast of a map. Read once on the Mac's graphics chip.

**For others.** Count the turned order beside the right one, and don't rank sheets by the plain share of bright px.

<a id="rounded-positions-make-false-laps"></a>
### 6.7 Rounded positions make false laps

*1 December 2026 · worked in part · counted: once*

**Question.** Why did one count find many pieces that go once round the roll, and another almost none?

**What we did.** One program had read the points rounded to half a voxel, the other exactly. We counted the laps of the same pieces both ways.

**Result.** The rounding made them: 31 pieces with rounded points, 1 with exact ones. A point that lands across the start ray adds a whole turn.

**Limits.** One slab.

**For others.** Count laps away from the start ray, with the exact positions.

<a id="turned-layers-are-not-silent"></a>
### 6.8 Turned layers are no silent control at every depth

*1 December 2026 · worked in part · counted: first look*

**Question.** If the layers are given to a reader in turned order, is it silent at every depth?

**What we did.** At spots in the middle of PHerc 0211 we read both layer orders at many depths with a public offshoot of Reader V3 (by broekzak).

**Result.** Only at the sheet's own depth: there the turned order marks about 0. One sheet face away it answers too, on up to 57 % of a square, probably to the outer faces of the neighbouring sheets.

**Limits.** One scroll and one reader, read once on the Mac's graphics chip.

**For others.** Use turned layers as a control only at the sheet's own depth.

<a id="folder-names-are-not-piece-numbers"></a>
### 6.9 Folder names are not piece numbers

*2 December 2026 · worked in part · counted: once*

**Question.** Did every strip in our pictures get the turn number of its own piece?

**What we did.** Traced pieces lie in numbered folders, and their turn numbers in a second file. We placed each folder on the piece its points really lie on.

**Result.** No. In many slabs the two numbers are shifted, in the worst one for 0.91 of the area. Some strips had taken another piece's turn number. Since then every folder is matched by where its points lie.

**Limits.** It concerns the way we exported the pieces.

**For others.** Match pieces by where their points lie, never by a running number.

<a id="row-finder-and-turned-maps"></a>
### 6.10 A row finder that also likes turned maps

*5 December 2026 · did not work · counted: once*

**Question.** Does our program that looks for rows of writing notice in which direction the rows run?

**What we did.** We gave it ink maps of a published place, the same maps in reversed layer order, and the same maps turned by a quarter.

**Result.** No. The right maps scored 3.40 and 4.06 and the reversed ones 0.62 and 0.88, but the turned ones scored 4.10 and 6.27, and less than 1.0 had been asked for. It answers to any regular pattern of marks.

**Limits.** One published place of PHerc 0211. The maps of the two readers were made once on the Mac's graphics chip, which sometimes spoils answers. The numbers come from our notes of those days.

**For others.** Turn the map by a quarter before you trust a row finder.

<a id="count-the-input-before-a-run"></a>
### 6.11 A check that stops a run which cannot show anything

*6 December 2026 · worked · counted: once*

**Question.** Can a quick count before a run tell that the run cannot show anything?

**What we did.** One of our tests had run on input that never touched the thing under test, so all its arms had to come out the same. We added a step that counts, before any computing, how many input rows lie in the tested ground and how many could change the result. It stops the run if either count is too small.

**Result.** On the input of the empty test it found 0 usable rows in 11 of 11 slabs and refused. On a good input it counted 5,210 rows, of which 3,071 could change the result, and let the run pass.

**Limits.** Shown on recorded inputs. The step counts rows; it does not say whether the test itself is a good one.

**For others.** Count first whether the input reaches the thing you test: an empty test looks just like a null result.

<a id="own-sheets-at-a-published-place"></a>
### 6.12 Do our own sheets give the published ink map?

*5 to 7 December 2026 · worked in part · counted: once*

**Question.** If we lay a sheet with our own programs, do the ink readers answer there as on the published sheet?

**What we did.** One of our strips and one sheet made later each cross a published sheet of PHerc 0211. We compared the ink maps of the same readers point by point, in the right and in the reversed order.

**Result.** Yes, at this one place. The maps of our strip go along with those of the published sheet at a correlation of 0.85 (Reader V3) and 0.87 (Argus V3), in reversed order at -0.10 and -0.08. The later sheet gives 0.898 and 0.940.

**Limits.** Read once on the Mac's graphics chip, which sometimes spoils answers. One place, 0.373 cm² for the later sheet. The numbers come from our notes of those days.

**For others.** Run the whole chain at a published place before you read new ground.

<a id="inverted-or-shuffled-scan-is-no-control"></a>
### 6.13 An inverted or shuffled scan still shows the rows

*8 December 2026 · did not work · counted: once*

**Question.** Is a scan with inverted greys, or with its layers in random order, an empty control for ink readers?

**What we did.** We changed the scan of a practice sheet of PHerc 0211 in both ways, read it with Argus V3 and Reader V3 and ran our row test on the maps.

**Result.** No. With inverted greys both readers still showed the rows, stronger in the right layer order than in the turned one. With shuffled layers the rows were much fainter, but 4 of 45 low pieces still passed.

**Limits.** One sheet, read once on the Mac's graphics chip.

**For others.** Take air, noise or bare papyrus as the empty control, not a changed copy of a sheet that carries ink.

<a id="rows-in-the-turned-map"></a>
### 6.14 Are rows in the turned map the next sheet's?

*8 December 2026 · not shown · counted: once*

**Question.** A row finder also finds rows when the layers are read in turned order. Do these rows come from the sheet behind?

**What we did.** On 45 of 109 sheets around the known one of PHerc 0211 our program found rows in the turned map. For 420 pairs of sheets we counted how often those rows fall onto rows of the neighbouring sheet. The forecast, written down before, was half of them.

**Result.** Not shown. 0.30 of them did on the outer side and 0.29 on the inner one; the forecast was 0.50, and chance gives 0.25. Rows moved by half a line did hardly worse.

**Limits.** Whole rows hit or miss together, so a pair of sheets is worth about one draw. Read once on the Mac's graphics chip.

**For others.** Don't explain rows in a turned map away as the next sheet's. Count them as false finds.

<a id="finding-lines-in-torn-strips"></a>
### 6.15 Finding lines of writing in torn strips

*7 to 8 December 2026 · did not work · counted: once*

**Question.** Can a program find lines of writing in an ink map if the strip is full of holes?

**What we did.** We laid the torn outlines of our strips over ink maps of a published place and ran our line finder on what was left of the known text. Two mended versions followed, each with a bar set before.

**Result.** Through 16 of 21 outlines the first version could not see any line. The second passed at 4 of 14 places (11 needed), the third at 14 of 20 (15 needed). The third also answered to reversed maps, 0.124 and 0.187 where 0.05 was allowed.

**Limits.** The known text is one published place of PHerc 0211, laid under holes by program. Its ink maps were made once on the Mac's graphics chip, which sometimes spoils answers.

**For others.** If a line finder is silent on a torn strip, lay a known text under the same holes first.

<a id="one-pooled-front-and-back-number"></a>
### 6.16 One pooled front and back number is a poor meter

*8 December 2026 · did not work · counted: once*

**Question.** Is one number for front against back, pooled over all surfaces, a good meter for an ink reader?

**What we did.** Ink lies on the front of a sheet, so a reader that sees ink should mark the front more than the back. We had pooled this ratio over about a dozen test surfaces of PHerc 0211 and asked how much it depends on which surfaces are in the pool.

**Result.** For Argus V3 (ruiconte) the pooled ratio ran from 0.43 to 2.33 when the surfaces were drawn anew at random. Leaving out a single surface moved it from 0.60 to 0.78. So the number says little.

**Limits.** Few surfaces of one scroll, read once on the Mac's graphics chip. This is about the meter, not about what is on the scroll.

**For others.** Give the front and back ratio surface by surface: one odd surface can carry the pooled number.

<a id="seven-checks-for-a-mark"></a>
### 6.17 Seven checks for a mark gave no steady verdict

*8 December 2026 · did not work · counted: once*

**Question.** Can a list of fixed checks tell real ink marks from fibres, holes and noise?

**What we did.** A mark had to be seen by two readers, stay silent with turned layers, show no echo of a hole, not repeat on the next sheet, and lie in rows; two more checks could be made on a few sheets only. We tried the list on 109 sheets around the known one of PHerc 0211 and expected at least 70 % of the marked area to pass.

**Result.** Only 15.0 % passed the first five. And on the same papyrus the verdict changed with the sheet it was read on and with where the picture was cut.

**Limits.** One scroll and two readers, read once on the Mac's graphics chip. The limits of the checks came from a single sheet.

**Later.** It was replaced by a test of the rhythm of rows: see rows-by-program-and-size.

**For others.** Before a check may judge, show that it gives the same answer on two pictures of the same papyrus.

<a id="same-papyrus-laid-twice"></a>
### 6.18 The same papyrus laid twice: the same answers?

*8 December 2026 · worked in part · counted: once*

**Question.** If two sheets trace the same papyrus, does a reader mark the same spots on both?

**What we did.** Around a practice sheet of PHerc 0211 we took 44 pairs of traced sheets that share papyrus, read them with Argus V3 and compared the answers point by point. The forecasts were written down before.

**Result.** In part: the middle agreement was 0.564, and 0.61 to 0.94 where much papyrus is shared. Single marks were found again in only 30 of 114 cases. And the maps of the turned layers agreed just as well (0.564).

**Limits.** One reader and one neighbourhood, read once on the Mac's graphics chip. Small overlaps agree worst.

**For others.** That two traces give the same marks doesn't prove ink: the papyrus itself repeats as well.

<a id="readers-agree-on-pure-air"></a>
### 6.19 Three readers agree on pure air too

*8 December 2026 · did not work · counted: once*

**Question.** If three readers mark the same spot, is that a sign of ink?

**What we did.** Argus V3, Reader V3 and Reader V4 (Domenico Russo) read the same pictures without ink: air, plain grey and noise. Each map was scaled by its own brightest values, and we counted where all three mark.

**Result.** No. All three agreed on 100 % of the area of air and of plain grey, and on 98 % of the noise.

**Limits.** The scaling is to blame, which was our choice: a map without any strong answer is blown up until it looks full. Read once on the Mac's graphics chip.

**For others.** Scale every map by fixed values, not by its own brightest px, before you count agreement.

<a id="windows-with-ink-that-look-blank"></a>
### 6.20 Papyrus with ink that looks blank to our tests

*12 December 2026 · worked in part · counted: once*

**Question.** We had called whole sheets silent when the reader answered no more to the front than to the turned back; what does that test say where ink is known?

**What we did.** We ran the same tests on the public windows with ink and counted how often they come out silent although the reader does see ink there.

**Result.** On 38 % of these windows the tests were silent. So a sheet that looks silent to them is no evidence of bare papyrus.

**Limits.** Windows of about one square centimetre, while we had judged whole sheets with these tests.

**For others.** Try a test for "nothing there" where you know that something is.

<a id="do-the-next-sheets-repeat-the-lines"></a>
### 6.21 Do the next sheets repeat the lines?

*13 December 2026 · worked in part · counted: once*

**Question.** We use the next sheet as a control. Does it show the same lines at the same heights by itself?

**What we did.** We compared the line heights of our practice sheets with those of the next sheets inside and outside, of the fifth sheet away, and of scrambled copies.

**Result.** None of the 8 pairs with a next sheet matched, none of the 8 with a far one and none of 16 scrambled ones. But within our practice sheets themselves the test saw the match in only 2 of 4.

**Limits.** The two places where it did see them lie on nearly the same surface; elsewhere "no match" only means "not seen". The maps are single runs on a Mac's graphics chip.

<a id="short-strips-hide-rows"></a>
### 6.22 On short strips a test for rows mostly guesses

*13 December 2026 · worked in part · counted: once*

**Question.** How tall must a strip be before a test for even rows can tell rows from noise?

**What we did.** By program we made 240 pairs of strips of smooth noise and added even rows, as strong as the noise, to one of each pair. Our usual row test then had to say which one has the rows.

**Result.** On strips 1,024 px tall it chose the right one 70 times and the wrong one 21 times, and gave no word otherwise. At 2,560 px it was 148 to 11. With noise alone it still chose one 28 and the other 32 times.

**Limits.** Made-up noise is not papyrus. The numbers hold for this one test.

**For others.** Give a row finder tall strips, or pool several, before you believe its silence.

<a id="does-a-network-fault-read-as-air"></a>
### 6.23 Does a broken connection read as empty scan?

*14 December 2026 · not shown · counted: once*

**Question.** If the connection breaks while a scan is read, does the program say so or does it return zeros?

**What we did.** A small server that breaks on purpose stood in front of a test volume, read through three common ways.

**Result.** Only one old library (zarr 2) returned zeros without a word. The Challenge team's own reader stops with an error, so no fix was needed.

**Limits.** Made-up data and a local server.

**For others.** If you read scans with an old library, check for blocks of zeros.

<a id="how-much-writing-would-our-rule-miss"></a>
### 6.24 How much writing would our search have missed?

*14 December 2026 · did not work · counted: once*

**Question.** If an area held writing as strong as the published lines, would our search rule find it?

**What we did.** We took the readers' answer to published lines of PHerc 0211 and added it, shifted at random, to their maps of other papyrus. The unchanged rule then had to find it. A first try was withdrawn, because the added pattern had hard edges that spoiled the count.

**Result.** At the strength of the published lines the two readers found 3 and 6 of 16 such areas. With the bar that a search over 53 areas needs, they found 0 of 16.

**Limits.** It tests the rule, not the readers, with a pattern from one place, on maps that were read once on a Mac's graphics chip.

**For others.** Try your search on known lines before you search: silence means nothing if the rule can't find them.

<a id="which-score-finds-planted-lines"></a>
### 6.25 Which score finds planted lines best?

*14 December 2026 · worked in part · counted: once*

**Question.** Which way of scoring an ink map finds lines of known strength when copies of them are planted in real noise?

**What we did.** We planted copies of an ink map with lines into 32 real areas of the scroll and compared many scores at the same share of false alarms: line rhythm with and without the turned back, inked area, texture, narrower and wider bands. Then we repeated it with a second example.

**Result.** The plain line rhythm of the front was best with .53 of the copies found; with the turned back taken off it was .31. Of the copies of the second example it found .06, no more than chance.

**Limits.** The scores work only for lines like those of the first example, and our first planted copies had brightened the papyrus and so made another score win. The maps are single runs, at least in part on a Mac's graphics chip.

**For others.** Planted marks must not change the mean of the map, or you test for brightness.

<a id="smallest-gain-that-can-be-seen"></a>
### 6.26 How small a gain can 47 windows show?

*15 December 2026 · worked in part · counted: once*

**Question.** How much better must a reader become before our 47 practice windows can show it?

**What we did.** We taught Argus V3 three times with the same recipe and measured how far the three differ by luck. From that we calculated the smallest gain that three trainings against three would show in 8 of 10 cases.

**Result.** 4.2 points over all pieces of ink and 9.4 points for the faint ones. Only 33 of the 47 windows hold enough ink to count.

**Limits.** It holds for this recipe and these windows. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**For others.** Measure how far equal trainings differ before you believe a gain of two or three points.

<a id="a-letters-old-place-without-its-ink"></a>
### 6.27 Does a letter's old place still look like ink?

*17 December 2026 · not shown · counted: once*

**Question.** When a letter's ink is replaced by bare papyrus, does a reader still rate the place above other bare papyrus, and is the net's own scaling of each crop the reason?

**What we did.** Four readers taught on real ink scored 392 letters at 19 places of PHerc 0814 on the processor, each crop once alone and once inside its window.

**Result.** Can't tell. The old place stood +.0557 [-.0079, +.1192] above other bare papyrus, and the scaling's share of it was +.0197 [-.0114, +.0508]. The ink itself added +.0547 [+.0247, +.0846].

**Limits.** One scroll, few places, and labels that lay beside the ink.

**For others.** A net that scales each crop by its own content answers the same pixels differently in another crop: here by .016 at the centre.

<a id="how-many-places-a-test-needs"></a>
### 6.28 How many places does a lesson test need?

*17 December 2026 · worked in part · counted: once*

**Question.** How many separate places of papyrus must a test have to see that one lesson teaches a reader a little better than another?

**What we did.** Before any such test we worked it out from the scatter in the lessons of one of our small readers on PHerc 0814.

**Result.** About 80 places on each side to see a gain of +.01 in 80 % of tries, 40 for +.013 and 20 for +.018. Places matter more than starts: the scatter by place was .0059, by start .0033.

**Limits.** The scatter was measured on test letters painted by us on one scroll; another scroll may scatter more. The bench it was made for is told in synthetic-ink.

**For others.** Work out before a test how small a gain it could see; most of ours could not see the gains we hoped for.

<a id="two-halves-without-shared-papyrus"></a>
### 6.29 Two halves of a scroll without shared papyrus

*17 December 2026 · built, never tested · counted: first look*

**Question.** Can the places of PHerc 0211 be split into two halves, one to teach and one to test, that share no papyrus on any turn?

**What we did.** A program cuts the places by a plane along the roll, drops those that lie across it and asks for marks of every strength on both sides.

**Result.** The program stands and has a self-test. We found no result that was made with such a split.

**Limits.** Nothing was measured with it.

**For others.** Split teaching and test papyrus in space, with a gap on every turn, not by the names of the pieces.

<a id="how-many-starts-a-comparison-needs"></a>
### 6.30 How many starts does a fair comparison need?

*21 December 2026 · worked in part · counted: once*

**Question.** How should a comparison of three candidates be set up so that a true gain of +.030 is seen and luck is not?

**What we did.** Made-up worlds with the scatter measured in our own tests. We changed the number of starting readers, the way errors are drawn, and the formula for the range.

**Result.** With six starts a true +.030 was seen in 71 to 82 % of the worlds, with three in 30 to 62 %, at the same cost. Drawing errors also by whole sheets cost 4 to 15 points of that, but without it false words ran up to 39 %. A better formula for the range won part of it back: 73 to 79 % instead of 60 to 69 %.

**Limits.** Made-up worlds. Where the scatter from start to start comes from isn't known.

**For others.** Take more starts, and draw errors by whole sheets as well as by places.

<a id="false-words-when-all-are-equal"></a>
### 6.31 How often our ranking errs when all are equal

*21 December 2026 · worked in part · counted: once*

**Question.** How often does our way of ranking readers call one better or worse although all are equally good?

**What we did.** For each case we made 5,000 worlds of made-up scores, with scatter as in our real scores, and ran our unchanged ranking programs on them. Beforehand we aimed for one false word in twenty.

**Result.** With the scatter of our first real look 2.2 % of the worlds held a false word. It rose to 9.3 % when the starts scattered widely and one candidate was twice as noisy, and to 23.5 % when places of one sheet shared 20 % of their luck.

**Limits.** Made-up worlds. How much luck places of one sheet really share isn't known.

**For others.** Draw errors by whole sheets as well as by places.

<a id="control-that-hung-on-one-split"></a>
### 6.32 A control that hung on one lucky split

*22 December 2026 · test was faulty · counted: withdrawn*

**Question.** Is a map read with the layers in reverse order a fair picture of bare papyrus, for one of our small readers?

**What we did.** We compared the strength of the marks in reversed maps with those on real bare papyrus. The places were halved once: one half set the scale, the other gave the count.

**Result.** The first answer, 1.94 on PHerc 0814 and .36 on PHerc 0139, is withdrawn. With 20 other ways of halving the number on PHerc 0814 ran from .44 to 2.73, middle .95.

**Limits.** One small reader and public windows only. Whether reversed maps are fair stays open.

**For others.** Halve your places in many ways, not once, before you believe a ratio.

<a id="do-marks-lie-in-known-rows"></a>
### 6.33 A program that asks whether marks lie in known rows

*22 December 2026 · worked in part · counted: once*

**Question.** Can a program tell whether a reader's marks prefer rows where writing is known to stand?

**What we did.** It compares the marks in the known rows with those between them. We tried it on made-up strips with and without lines, then on public papyrus that the reader had not learned.

**Result.** Without lines it says yes in at most 1.2 % on 22 kinds of strips. It finds lines that hold half the marks in 80 % of tries, three tenths in 28 %. On public papyrus it gave +.18 [+.07, +.26]; on wholly new pieces nothing was shown.

**Limits.** It counts the rim beside missing papyrus as empty, which leans a little towards yes.

**For others.** Leave a rim out beside holes when you compare rows with gaps.

<a id="second-reader-of-a-program"></a>
### 6.34 A second reader finds that a night run would stop

*22 December 2026 · worked in part · counted: once*

**Question.** Does it pay to let another AI read and try a program before it runs for a night?

**What we did.** An AI model that had not written the program read it, ran it on made-up pieces and compared its list with the outlines of the sheets.

**Result.** The run would have stopped at the 77th of 373 sheets, at every start. The list promised 163.0 cm²; at most 138.2 could be read.

**Limits.** One program and one night; how often such a reading finds nothing was not counted.

**For others.** Let somebody who didn't write it try your program on made-up data before a long run.

<a id="does-the-graphics-chip-repeat"></a>
### 6.35 Does a Mac's graphics chip repeat its answers?

*22 December 2026 · worked in part · counted: twice*

**Question.** Does the graphics chip of a Mac give the same ink map twice?

**What we did.** Every reading of a test was made twice, by two programs one after the other, and the bytes were compared. What differed was made again on the processor.

**Result.** Mostly: 12 of 1,872 answers differed. In 5 of them the first pass was wrong and moved a window's score by up to .17, without a message. They were tied to no reader and no place.

**Limits.** One Mac; we don't know the cause.

Told at length on the page *REPORT.md*.

<a id="does-a-map-look-like-lines"></a>
### 6.36 Does an ink map look like lines of handwriting?

*22 December 2026 · not shown · counted: once*

**Question.** Can a small net tell from a whole ink map whether it shows lines of writing, without naming a letter?

**What we did.** It learned on made-up maps with lines, scattered letters and noise. Then it saw maps of Argus V3 (ruiconte) of 28 used windows of PHerc 0814, the right way and with the layers reversed.

**Result.** Not settled: a true map got the higher answer in .645 [.46, .80] of pairs, where a half is guessing. It was not shown to be better than plain measures.

**Limits.** Few windows and few noise maps.

<a id="how-high-can-a-score-go"></a>
### 6.37 How high can a score go with these labels?

*22 December 2026 · worked in part · counted: once*

**Question.** How well does another fine ink map do on our test, if it is judged by our labels?

**What we did.** The Challenge team publishes a second ink map of PHerc 0814, made from a finer scan. We scored it like one of our readers. A half is guessing.

**Result.** It gets .805 on all marks and .905 on the clear ones. That is a rough upper mark for what these labels can show, not for what the scan holds.

**Limits.** Both maps come from nets and may share mistakes. One scroll.

**For others.** Score a finer map on your own test before you set a goal for a reader.

<a id="letters-needed-to-see-brightness"></a>
### 6.38 How many letters show that ink is brighter?

*22 December 2026 · worked in part · counted: first look*

**Question.** How many letters must be measured until ink like that of PHerc 0139 stands out as brighter than bare papyrus?

**What we did.** We drew letters and places again and again from the clear letters of PHerc 0139 and counted how often the range lay wholly above zero.

**Result.** 15 letters at 5 places show it in 0.18 of the tries, 160 letters at 20 places in 0.83. If three in ten letters are wrong the latter falls to 0.64.

**Limits.** Reckoned from one scroll, with labels that still lay beside the ink.

**For others.** Many places count more than many letters at one place.

<a id="short-trainings-as-a-test"></a>
### 6.39 Short trainings as a cheap test

*22 December 2026 · worked in part · counted: once*

**Question.** Can short trainings from a finished net replace whole trainings when two recipes are compared?

**What we did.** We compared the gain after a short training with the gain after a whole one, for two pairs of recipes.

**Result.** In part: they cost a twentieth and show .23 to .38 of the gain. That finds large effects cheaply; it can't throw small ones out.

**Limits.** Two pairs only.

<a id="ten-calmer-ways-to-judge"></a>
### 6.40 Ten ways to judge readers with less noise

*22 December 2026 · did not work · counted: once*

**Question.** Is there a way of scoring stored maps that tells two readers apart with fewer trainings?

**What we did.** Ten ways of scoring were tried on the same maps: other weights for letters or places, bare papyrus near the letters only, blurred maps and others. All were counted in one unit, the error divided by the size of the gap.

**Result.** None held. Counting only bare papyrus near the letters had 86 % of the usual error where it was found, and 99 % [91, 107] on new pairs.

**Limits.** Small readers on PHerc 0814 and Paris 4. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Try a calmer measure on pairs it was not found on; ours looked better and was nothing.

<a id="two-readers-that-agree-beside-ink"></a>
### 6.41 Two readers agree where there is no ink too

*22 December 2026 · did not work · counted: once*

**Question.** If a small reader marks the same spots as Argus V3 (ruiconte), does that speak for ink?

**What we did.** We compared how well the small reader follows Argus V3's marks on labelled ink and beside it.

**Result.** No. It follows them at .90, and at .88 where they lie beside the labelled ink.

**Limits.** Papyrus that both had learned from.

**For others.** Two nets that agree are no second witness.

Told at length on the page *REPORT.md*.

<a id="why-small-gains-stay-unseen"></a>
### 6.42 Why small gains between two readers stay unseen

*22 December 2026 · worked in part · counted: once*

**Question.** How often does a comparison of two readers see a true gain of +.03, if each is taught from several random starts?

**What we did.** From finished tables of small readers we took apart how much of the luck comes from the start of a training and how much from the places, and made up many comparisons with the same luck.

**Result.** With 3 starts in 38 to 43 % of tries, with 8 in 81 %. 85 % of the luck of a start moves all places together, so more places don't cure that part.

**Limits.** Small readers on PHerc 0814 and Paris 4. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Write down before a comparison which gain your number of starts could show.

<a id="wider-drawing-or-better-reading"></a>
### 6.43 Wider drawing can pass for better reading

*22 December 2026 · worked in part · counted: first look*

**Question.** Can we tell whether a reader scores higher because it reads better, or only because it draws its strokes wider?

**What we did.** On made-up maps with letters 21 px wide, two readers' maps were widened or narrowed to the same best width before they were compared again.

**Result.** Only in part. For clear marks a winner by width alone lost 62 to 87 % of its gap and was caught; for faint marks it lost 24 to 32 % and was missed. A winner by true contrast lost 32 to 68 % on clear marks and was sometimes flagged wrongly.

**Limits.** Made-up maps only.

**For others.** Print beside every score how much a reader marks just outside the letters.

<a id="one-fixed-quick-check"></a>
### 6.44 One fixed quick check for all our readers

*22 to 23 December 2026 · worked · counted: twice*

**Question.** Can all versions of our readers be compared on the same squares, quickly and without a graphics card?

**What we did.** One program reads two fixed squares of each window on the processor. The squares were chosen by the labels alone and are the same for every reader. The number says how often a letter pixel beats a bare one.

**Result.** 90 windows at 57 places of three scrolls. Differences under about .03 can't be told apart. Other programs of ours got the same numbers for four versions.

**Limits.** Used places that also chose the versions, so its numbers are on the kind side. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *own-readers*.

<a id="ranking-readers-without-labels"></a>
### 6.45 Ranking readers on papyrus without labels

*21 to 23 December 2026 · built, never tested · counted: first look*

**Question.** Can readers be ranked on a scroll without any label, by how much more they mark there than on bare papyrus?

**What we did.** Two gates on a scroll with known letters were written that such a ruler had to pass first, and tried on made-up maps.

**Result.** The gates were never read on real maps, because the reading they waited for never came. The made-up maps showed that the first gate could pass although the ruler was useless: its number held the labels it was tested against, a likeness of .99. With the bare papyrus taken from another sheet it gave anything from -.54 to +.31.

**Limits.** Made-up maps only.

**For others.** Test a ruler for unlabelled papyrus with its bare papyrus taken from another sheet, as it will have to be used.

<a id="which-way-is-up-is-not-enough"></a>
### 6.46 'Which way is up' does not prove writing

*24 December 2026 · worked in part · counted: first look*

**Question.** Do marks that fit letters better upright than on their head prove that somebody wrote them?

**What we did.** Bare papyrus of PHerc 0139 and made-up bands without a single letter were asked the same question as pieces of writing: how much better do known letters fit upright than after half a turn?

**Result.** No. Made-up bands that are heavier on top leaned by 3 to 6 spreads, with no letter in them. Asked in four ways at once (upright, turned, mirrored, flipped), the same bands gave .8, -1.2, .7 and -.1. Raw bare papyrus of PHerc 0139 did not lean: -.6, .1 and .1.

**Limits.** Counted once in one night. The four ways cost much of the test's strength.

**For others.** Ask in four ways, never only up or down: a band such as a scanner can leave has a top and a bottom too.

<a id="simple-rule-from-other-scrolls"></a>
### 6.47 A simple rule from other scrolls as a second witness

*23 to 24 December 2026 · did not work · counted: twice*

**Question.** Can a simple linear rule, learned from the ink of two other scrolls, tell known ink of PHerc 0211 from false marks of a net?

**What we did.** First we asked whether it puts strokes that two nets had drawn on published lines above the bare papyrus beside them. Then we gave it marks that the First Letters winner's net (priyankaranke) makes on bare papyrus.

**Result.** No: the known lines got 0.609 on our own sheets, the net's marks on bare papyrus 0.671, where a half is guessing. Its good start, .707 [.635, .775] on the published lines, only showed that it likes what the nets like.

**Limits.** Only nine strokes of known writing could be used in the end, and the ground had been opened before. It speaks neither for nor against ink at any place.

**For others.** Ask a second witness first whether it tells known ink from known false marks.

<a id="judges-against-a-plain-number"></a>
### 6.48 AI judges against a plain number on faint maps

*24 December 2026 · not shown · counted: once*

**Question.** Do AI judges tell faint writing in an ink map better than the mean answer of the net does?

**What we did.** Both had to pick the written field out of pairs from PHerc 0139: strokes laid at a third of their strength on six fresh fields, and before that eight fields whose real writing is weak.

**Result.** On the fresh fields the judges were ahead: .89 [.65,1.00] against .67. On the eight real weak fields, used for practice, it was the other way round: .80 against .97. So it is not settled.

**Limits.** Few fields of one scroll. Laid strokes seem to be too easy for eyes.

**For others.** Check judges on really faint writing, not only on strokes laid by a program.

<a id="judges-against-a-stricter-threshold"></a>
### 6.49 AI judges against a stricter threshold

*23 to 24 December 2026 · not shown · counted: twice*

**Question.** Can AI judges pick the ink out of a net's strokes better than simply cutting the net's map harder?

**What we did.** 37 AI judges called strokes in 32 fields of PHerc 0139 ink or crack, on windings the First Letters winner's net never learned. A finer scan's map was the truth. The bars were written before it was opened.

**Result.** Not shown. The judges did raise the share of ink from .728 to .815 and kept 83 % of the known ink. But cutting the map harder did as well at the same number of pixels: judges less that cut -.042 [-.147, +.064]. They did as well on mirrored fields, so they went by form and not by letters.

**Limits.** One scroll. The truth is a network's map of a finer scan, and it is silent on more than half of the strokes' pixels.

**For others.** Set judges against a plain rule that costs nothing, not only against doing nothing.

<a id="can-ai-judges-name-letters"></a>
### 6.50 Can AI judges name single letters?

*24 December 2026 · did not work · counted: twice*

**Question.** When five AI judges are sure of a letter in a faded ink map, is it the right letter?

**What we did.** They named single letters on published lines of Paris 4, on the published picture of 2023, faded to look like PHerc 0211, on turned letters and on bare papyrus. The bars were filed before.

**Result.** No: of 71 sure letters 22 were wrong; 1 in 20 was allowed. On bare papyrus and turned letters they were never sure. Of 29 letters that were sure in two draws 6 were wrong both times.

**Limits.** Five judges are one AI model five times.

**For others.** Test the naming of letters on known text; bare papyrus doesn't show this fault.

Told at length on the page *REPORT.md*.

<a id="a-scribes-own-letter-shapes"></a>
### 6.51 Can a scribe's own letter shapes pick the true line?

*24 December 2026 · worked in part · counted: first look*

**Question.** If the text of a line is known, does an ink map fit it better than other Greek lines when the letter shapes are learned from the same scribe?

**What we did.** On stored ink maps of 14 published lines of Paris 4, the shapes of the letters were learned from the other lines. Each line's true text was then set against 1,000 wrong lines of equal length, once with the scribe's own shapes and once with plain drawn letters.

**Result.** Yes on this scroll. With the scribe's own shapes the true text was among the first ten for 14 of 14 lines, with drawn letters for 5. The order of Greek letters alone betrays little: forwards beat backwards on 9 of 14 lines.

**Limits.** Counted once in one night, on clear maps that a program had thinned. It checks a text one already has; it doesn't read a new one. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**Later.** A later program that had learned the hand from only eleven letters did no better than plain drawn letters (see: the hand of one scribe).

**For others.** Learn the letter shapes from the same scribe's published lines, and hold every score against the same strip cut into slices and shuffled.

<a id="do-false-marks-go-through-the-roll"></a>
### 6.52 Do false marks go through to the next turn?

*24 December 2026 · worked in part · counted: once*

**Question.** Do a net's marks on papyrus of PHerc 0211 that we take for bare show again on the turn that touches it, as a crack or pressure would?

**What we did.** On sheets of PHerc 0211 that touch each other we compared the winner's net's marks at facing spots.

**Result.** No. The likeness was +.01 +- .02 over 77 pairs of sheets.

**Limits.** One net and one scroll, where nobody knows for certain which papyrus is bare.

**For others.** What a net invents belongs to one face of a sheet, or to the net. So looking at the neighbouring turn won't unmask it, and marks that stand together on one piece are no sign of writing by themselves.

<a id="hand-of-one-scribe"></a>
### 6.53 Does the hand of one scribe help to name letters?

*24 December 2026 · stopped · counted: first look*

**Question.** Do letters fit a line better if a program knows the shapes of one scribe's other letters?

**What we did.** A program learned the pen and the letter shapes of a hand from a few letters and asked whether they fit their places better than shuffled ones. It was tried on made-up cases and on used lines of Paris 4, then stopped.

**Result.** No answer. The program had a fault: with nothing written it said 'closed' in 25 of 25 cases, where a fair one says so in about 80 of 100. With eleven letters the scribe's hand was not better than plain drawn letters.

**Limits.** Twelve cases each, and the fault was not mended. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Run your test on empty places first; ours leaned against the letters.

<a id="right-way-less-turned-back"></a>
### 6.54 Taking the turned back off the front

*24 December 2026 · worked in part · counted: once*

**Question.** Does it help to subtract what a net shows on the same place with its layers reversed?

**What we did.** Ten written and eight bare fields of PHerc 0139 were read both ways round with the First Letters winner's net (priyankaranke).

**Result.** It cuts both ways. Bare fields are loud or quiet both ways alike (+.85), so it takes livelier papyrus out. But .35 of the ink's effect shows from behind too: the front alone is right in .93 [.78,1.00] of pairs, less the back in .71 [.44,.95].

**Limits.** Few fields, one net, one scroll. In three of the ten written fields more showed from behind, and we don't know why.

**For others.** Turned backs are a good guard against lively papyrus, but they can also take real ink away.

<a id="which-number-finds-faint-writing"></a>
### 6.55 Which plain number of an ink map finds faint writing?

*24 December 2026 · worked in part · counted: once*

**Question.** If writing is faint, which simple number of an ink map tells a written field from a bare one best?

**What we did.** Real strokes of PHerc 0139 were laid on bare fields at a third and a fifth of their strength. We compared filters, the share of pixels over a half and the mean answer of the field. The rule was filed before six fresh fields were opened.

**Result.** At a fifth the mean answer of the net was about twice as good as the share over a half (ratio 2.0 and 2.1). But it was right in only .54 to .70 of pairs, where a half is guessing. No filter did better in practice.

**Limits.** Six bare fields of one scroll, and laid strokes instead of truly faint writing.

**For others.** Use the mean answer of a field, not the share of loud pixels, when you look for faint ink.

<a id="a-better-depth-score-is-no-better-reading"></a>
### 6.56 A better depth score, but no better reading

*25 December 2026 · not shown · counted: once*

**Question.** If a published sheet does better on our measure of depth after a move, does it also read better?

**What we did.** We moved published sheets of PHerc 0139 softly onto the nearest lines of the public surface map. We asked our measure of depth before and after, and then an ink reader.

**Result.** No. After the move 8 of 8 squares passed the measure, before it 5 of 9, but the reader gained nothing: -.007 ± .007.

**Limits.** The reader and the measure of depth were asked at different places of the scroll.

**For others.** If a measure of the shape rises, that is no proof that reading gets better.

Told at length on the page *REPORT*.

<a id="ink-in-bare-greys-without-a-net"></a>
### 6.57 Can AI judges see ink in the bare greys?

*25 December 2026 · did not work · counted: once*

**Question.** Can judges see strokes of known writing in small grey pictures of a sheet's face, without any ink net?

**What we did.** Three AI judges looked at 16 pictures from Paris 4 and PHerc 0172, both with known ink: each place once from its written side and once from its back. By a rule written before, they had to mark at least 4 of the 8 written sides and at most 1 of the 8 backs before any other scroll was shown to them.

**Result.** They marked 3 of 8 written sides and 0 of 8 backs, so the test ended there. All marked places were on Paris 4, 3 of 4.

**Limits.** Few places and one way of showing them; the judges were AI models. The marked places lie on Paris 4. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Show judges places with known ink first, and stop if they miss it.

<a id="every-second-pixel-is-no-witness"></a>
### 6.58 Half of the pixels can't check the other half

*25 December 2026 · did not work · counted: once*

**Question.** Can a result on half of the pixels of a square be checked on the other half?

**What we did.** Fields of laid sheets were split into two halves woven pixel by pixel, and we compared what each half says about the depth.

**Result.** The two halves agree in 96 to 100 of 100 cases, so the second half says nothing new.

**Limits.** Asked for one question only, the depth of a sheet.

**For others.** Keep a free rim between the fields you fit on and the fields you test on.

<a id="is-a-second-net-a-second-witness"></a>
### 6.59 Is a second net a second witness?

*25 December 2026 · did not work · counted: twice*

**Question.** Does a second public reader, taught on largely the same scrolls, confirm or deny the first net's marks independently?

**What we did.** We compared the marks of both nets on known ink and on bare edges of PHerc 0211. The bar was fixed before.

**Result.** No. On the bare edges it repeats .62 of the first net's false marks.

**Limits.** Two nets. That these edges are bare is likely, not certain.

**For others.** Nets taught on the same scrolls share their mistakes; agreement between them is no proof.

Told at length on the page *REPORT.md*.

<a id="older-squares-beside-known-writing"></a>
### 6.60 Older squares of PHerc 0211 beside known writing

*25 December 2026 · stopped · counted: twice*

**Question.** Can our earlier squares of PHerc 0211 be judged side by side with squares of known writing from another scroll?

**What we did.** For a fair pile every square had to be laid on nine tenths of its area. We counted how many of the earlier squares are.

**Result.** Only 5 of 106 are, so the comparison was not made.

**Limits.** It says nothing about ink.

**For others.** Count the whole squares before you plan a pile for judges.

<a id="fewer-right-squares-as-the-run-went-on"></a>
### 6.61 Fewer right squares as the run went on

*26 December 2026 · not shown · counted: once*

**Question.** Fewer and fewer laid squares of PHerc 0826 came out right as the run went on: had something broken?

**What we did.** We searched programs, loading and disk for a fault and laid three squares a second time.

**Result.** No fault was found, and the three repeats were the same to the bit. The share had fallen from 10 of 24 to 2 of 19, which luck alone gives with a chance of .016.

**Limits.** The cause of the fall is not known.

**For others.** Repeat a few early results to the bit before you blame the machine.

<a id="do-turned-backs-stay-quiet"></a>
### 6.62 Do turned backs stay quiet behind known writing?

*27 December 2026 · worked in part · counted: twice*

**Question.** Is the same place read with its layers in the opposite order a fair blank, even where the front surely has writing?

**What we did.** AI judges marked fronts with known writing and their turned backs in one pile, without knowing which was which.

**Result.** Yes. 10 of 15 fronts were marked and 0 of 15 backs.

**Limits.** One net and one kind of scan.

**For others.** Use turned backs as blanks: they share papyrus, cracks and brightness with the front.

Told at length on the page *REPORT.md*.

<a id="writing-half-covered"></a>
### 6.63 Does known writing survive under a mask?

*27 December 2026 · worked in part · counted: twice*

**Question.** Do judges still see known writing when half of each square is covered?

**What we did.** The same squares of known writing were shown to AI judges with and without masks. Such masks are needed where neighbouring papyrus must stay hidden.

**Result.** Yes. 11 of 15 were marked under masks, 10 of 15 without.

**Limits.** Few squares, one scroll, one net.

Told at length on the page *REPORT.md*.

<a id="did-the-judge-look-at-every-picture"></a>
### 6.64 Did the AI judge look at every picture?

*24 to 28 December 2026 · worked · counted: once*

**Question.** How do we know that an AI judge looked at each picture and didn't answer in one go?

**What we did.** Each judge had to open one picture a step and write a note before the next. A program read the judge's own log: order, number of pictures, notes, files opened outside. Judges who broke the rule were replaced before anybody counted.

**Result.** Under the first instructions a judge took 1.4 to 1.9 minutes; those judges were set aside unread. With one note a picture it took 3.3 to 4.3. In the last five orders 20 fresh judges worked and none had to be replaced.

**Limits.** The log shows that a picture was opened, not how well it was judged.

**For others.** Ask AI judges for one picture a step with a note each, and check it in their log, not in their answer.
