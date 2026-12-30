# 4. Depth and surfaces

32 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 4.1 | [A snap brings known letters back](#snap-brings-back-known-letters) | Yes, after the snap: 62 % of it lay within 3 voxels of the published sheet, up from 31 %, and the ink maps agreed with r 0.88. The snap to the densest layer lost the line (r 0.45 to 0.58). | worked in part | once |
| 4.2 | [Three depths in the first look](#three-depths-in-the-first-look) | No: 0.40 of the known windows stayed near the top either way. | did not work | once |
| 4.3 | [Fibre direction as a finder of the face](#fibres-as-a-face-finder) | No: it lay a median of 8.8 voxels from the ink, and within 3 voxels at only 8.5 % of the places. | did not work | once |
| 4.4 | [Ink as the referee between two surfaces](#ink-as-the-referee) | At first the published sheet seemed better, ours was closer in only 4 of 14. At 75 places ours was closer in 57 %, so the two can't be told apart. | not shown | once |
| 4.5 | [Is the inked face at one edge?](#is-the-inked-face-at-one-edge) | No: 52.6 % of it lies outward and 47.4 % inward, and 75 % on one side was needed. The median distance is 5.75 voxels. | did not work | once |
| 4.6 | [Published lines on our own surface](#published-lines-on-our-surface) | Yes: r 0.862 on the first try, 0.288 shifted and 0.051 turned round. A later, smoother surface did no better. | worked in part | once |
| 4.7 | [A shift below one voxel hardly moves a reader](#less-than-a-voxel-hardly-matters) | The grey values agree only at r = 0.24, the reader's answers still at 0.937. | worked in part | first look |
| 4.8 | [An ink reader's answers one layer off the sheet](#ink-answers-one-layer-off) | The answers came from the known sheet. With it covered they fell to 0.13 of their strength, with the sham cover to 0.70. Our first reading, that the second layer is the back of the sheet, was taken back. | worked in part | once |
| 4.9 | [Did our sheets show the reader their backs?](#do-sheets-show-their-backs) | No. Only 413 points (0.002 %) were turned, and 94.2 % faced outward clearly. | not shown | once |
| 4.10 | [How fast does a reader's answer change with depth?](#how-deep-one-answer-reaches) | After 2 voxels the maps agree at 0.95, after 6 at 0.57, after 10 at 0.14. From 12 on nothing is left (0.02). | worked in part | first look |
| 4.11 | [Are some surfaces laid back to front?](#are-surfaces-laid-back-to-front) | All 42 face the same way. The measure ran from +0.483 to +0.933, and a surface laid back to front would have been negative. | worked in part | once |
| 4.12 | [Does the bare scan show lines where a reader does?](#does-the-bare-scan-show-lines) | The brightness showed none: its rhythm had a strength of 0.35 to 1.3. | did not work | once |
| 4.13 | [Surfaces rendered from the wrong side](#surfaces-seen-from-the-wrong-side) | One set was turned round: all 87 surfaces of it faced inward, while the 1,298 others faced outward. On the same papyrus its "turned back" map agreed with the front map of the others, in 25 / 25 pairs. | worked in part | once |
| 4.14 | [Automatic and hand-made surfaces under the same reader](#automatic-and-hand-made-surfaces) | On new surfaces the two maps agreed at 0.85-0.89, front and turned back at 0.04-0.19. Our surfaces lay a pixel or two from the hand-made ones, but they covered only 30-56 % of them. | worked in part | once |
| 4.15 | [How much ink a strong reader sees](#how-much-ink-the-reader-sees) | It found 39.6 % of the ink when one in twenty bare spots was marked too; the bare brightness of the scan found no more than chance. | worked in part | once |
| 4.16 | [Reading a sheet grown by a flood-filling net](#read-a-sheet-grown-by-a-net) | The grown sheet did not pass, so nothing was read. | built, never tested | first look |
| 4.17 | [Does another depth bring missed ink back?](#other-depths-for-missed-ink) | No. One other depth for all: -3.6 points, and 1 of 42 missed pieces came back. A depth of its own for every tile: -9.9 points, 0 came back and 5 seen ones were lost. | did not work | twice |
| 4.18 | [Does the height of the surface show the ink?](#height-of-the-surface-as-ink-signal) | Hardly: it finds 7.8 % of the ink when one bare px in twenty is marked too. Added to Argus V3 it made the result worse. | did not work | twice |
| 4.19 | [Are PHerc 0500P2's layers stored upside down?](#layers-of-pherc-0500p2-as-stored) | No, they lie as stored. Read that way ink ranked higher on all four sheets, by +.181, +.202, +.181 and +.179. The same test on PHerc 0139 gave +.215. | worked in part | once |
| 4.20 | [Can the scan's brightness alone place a sheet?](#brightness-alone-cannot-place-a-sheet) | Not by brightness. Short waves had put the sheet 3.80 voxels off; brightness left it at 4.12, the map at 2.49. Long waves went from 4.01 to 3.24 by brightness and to 2.20 by the map. | did not work | once |
| 4.21 | [Do our own layers cost a reader anything?](#do-our-layers-cost-a-reader) | Can't tell. Left of the score: .91 [.78, 1.02] the old way, .95 [.89, 1.005] mended, .98 [.93, 1.02] rendered anew. | not shown | once |
| 4.22 | [Does ink fade when the layers are moved?](#does-ink-fade-in-moved-layers) | The score was .747 on the sheet, .702 moved inward, .623 moved outward. Of the letters' mean lift the reversed copy keeps .08 [-.01, .18], the outward one .34 [.23, .47], the inward one .55 [.42, .69]. The strongest spots keep their height outward: 1.00 [.87, 1.16]. | worked in part | once |
| 4.23 | [Our own layers lay half a layer off](#half-a-layer-off) | All steps agreed but the depth: in our stacks the sheet lay half a layer deeper than the readers know, and the likeness fell from .998 to .95. It has been mended since. Rows and columns agreed within .11 px. | worked in part | once |
| 4.24 | [Putting a bent sheet back with the surface map](#putting-a-bent-sheet-back) | The waves took .034 [.010, .057] of the score, and moving back gave .034 [.015, .054]. By our own filed rule there is still no word, because the control had moved a little too. | worked in part | once |
| 4.25 | [What a sheet laid too high or too low costs](#cost-of-a-misplaced-sheet) | Left of the score: .92 [.83, 1.03] at 2 voxels, .78 [.68, .90] at 4 and .43 [.32, .58] at 8. | worked in part | once |
| 4.26 | [Which way do stored layers run through a sheet?](#which-way-the-layers-run) | Yes. All 100 spots matched one order, with a likeness of .90 to .96 against at most .74 the other way round. In both kinds of stack the first layer is the outer side and the later ones go inward. | worked in part | once |
| 4.27 | [Which way do the layers of PHerc 0500P2 run?](#which-way-is-up-on-0500p2) | Open: all 46 pieces face the same way in space, but that gives one answer only if no core of a roll lies between them. Where sheets lie on each other they bend alike in 22 places and not alike in 54. Our first answer, one for all 46, is withdrawn. | not shown | once |
| 4.28 | [Readers can tell which way the layers run](#which-way-do-the-layers-run) | In the same order on all three scrolls. PHerc 0172 gave .770 and .743 as stored and .551 and .417 turned, PHerc 0841 .952 and .919 against .539 and .519, PHerc 0009B .808 and .770 against .518 and .498. | worked | once |
| 4.29 | [Does known writing survive a badly laid sheet?](#writing-on-a-bent-sheet) | Yes, narrowly: 8 of 10 stayed marked; with one fewer the word would have been 'in part'. | worked in part | twice |
| 4.30 | [How much ink is lost on sheets we lay ourselves?](#how-much-ink-is-lost-on-our-sheets) | The reader lost .042 of its score; .05 was allowed. Most of it came from one place where our sheet had run onto its neighbour; without it the loss is .009. An older, plainer program of ours lost .092. | worked in part | once |
| 4.31 | [Moving a laid sheet back onto the papyrus](#moving-a-laid-sheet-back) | It won back .695 of what a shift of 6 voxels had cost, a little more than asked (.667). But sheets that had lain right lost .0141 +- .0051 by it, more than the .010 we allowed, so it was dropped. | did not work | once |
| 4.32 | [What does a sheet at the wrong depth cost?](#what-a-wrong-depth-costs) | A move of 4 px cost .044 one way and .037 the other, counted in pairs ranked rightly. That is just under the .05 we had set as harm. | worked in part | once |

## The tests one by one

<a id="snap-brings-back-known-letters"></a>
### 4.1 A snap brings known letters back

*23 November 2026 · worked in part · counted: once*

**Question.** Can our own spiral fit show the letters that are already known on PHerc 0343?

**What we did.** We fitted a spiral without using the published sheet, moved it to the nearest sheet of the public map and read it with a public reader. The result was compared with the published ink map. Another way, a snap to the densest layer of the scan, was tried too.

**Result.** Yes, after the snap: 62 % of it lay within 3 voxels of the published sheet, up from 31 %, and the ink maps agreed with r 0.88. The snap to the densest layer lost the line (r 0.45 to 0.58).

**Limits.** Read once on the Mac's graphics chip. The letters were known before.

**For others.** The inked face is not the densest layer of the sheet.

<a id="three-depths-in-the-first-look"></a>
### 4.2 Three depths in the first look

*24 November 2026 · did not work · counted: once*

**Question.** Does the first quick look find more known letters if it reads at three depths?

**What we did.** Windows with known letters were ranked with one depth and with the best of three.

**Result.** No: 0.40 of the known windows stayed near the top either way.

**Limits.** Read once on the Mac's graphics chip; a handful of known windows.

<a id="fibres-as-a-face-finder"></a>
### 4.3 Fibre direction as a finder of the face

*25 November 2026 · did not work · counted: once*

**Question.** Does the depth at which the fibre directions differ most mark the inked face?

**What we did.** We looked for that depth at 71 places with clear ink on PHerc 0343.

**Result.** No: it lay a median of 8.8 voxels from the ink, and within 3 voxels at only 8.5 % of the places.

**Limits.** Measured against one published sheet of PHerc 0343.

<a id="ink-as-the-referee"></a>
### 4.4 Ink as the referee between two surfaces

*25 November 2026 · not shown · counted: once*

**Question.** Which lies closer to the ink, the published sheet or ours?

**What we did.** On PHerc 0343 we looked for the depth of the inked face at places with known letters, first at 14, then at 75.

**Result.** At first the published sheet seemed better, ours was closer in only 4 of 14. At 75 places ours was closer in 57 %, so the two can't be told apart.

**Limits.** Read once on the Mac's graphics chip.

**For others.** Fourteen places are too few for a referee.

<a id="is-the-inked-face-at-one-edge"></a>
### 4.5 Is the inked face at one edge?

*25 November 2026 · did not work · counted: once*

**Question.** Does the inked face lie on a fixed side of the sheet as the surface map draws it?

**What we did.** We compared the published sheet of PHerc 0343, which carries letters, with the middle of the map's sheet.

**Result.** No: 52.6 % of it lies outward and 47.4 % inward, and 75 % on one side was needed. The median distance is 5.75 voxels.

**Limits.** Measured against one published sheet of PHerc 0343.

**For others.** One fixed shift can't bring a map's surface onto the ink.

<a id="published-lines-on-our-surface"></a>
### 4.6 Published lines on our own surface

*25 to 27 November 2026 · worked in part · counted: once*

**Question.** Does our own surface on PHerc 0211 show the lines that others have published?

**What we did.** We read our surface where those lines lie and compared the maps, with the map shifted sideways and with the depth order turned round as controls.

**Result.** Yes: r 0.862 on the first try, 0.288 shifted and 0.051 turned round. A later, smoother surface did no better.

**Limits.** Read once on the Mac's graphics chip each time. The reference is itself a reader's map.

<a id="less-than-a-voxel-hardly-matters"></a>
### 4.7 A shift below one voxel hardly moves a reader

*29 November 2026 · worked in part · counted: first look*

**Question.** How much does a reader's answer change if a sheet is laid less than a voxel higher or lower?

**What we did.** Two programs laid the same strip of PHerc 0211 with a slightly different way of filling in between its points. We compared the grey values of the middle layer and then the answers of Reader V3.

**Result.** The grey values agree only at r = 0.24, the reader's answers still at 0.937.

**Limits.** One strip and one reader, read once on the Mac's graphics chip.

**For others.** Don't judge two cuts of a sheet by their grey values alone; compare what the reader says.

<a id="ink-answers-one-layer-off"></a>
### 4.8 An ink reader's answers one layer off the sheet

*29 November 2026 · worked in part · counted: once*

**Question.** Can an ink reader tell whether a second bright layer beside a sheet is another sheet or its back?

**What we did.** Beside a known sheet with published lines atlas-mini-h shows a second layer, and Reader V3 (Domenico Russo) gave weak answers there. We covered the known sheet in the scan and read again. As a sham we covered an equal stretch on its other side.

**Result.** The answers came from the known sheet. With it covered they fell to 0.13 of their strength, with the sham cover to 0.70. Our first reading, that the second layer is the back of the sheet, was taken back.

**Limits.** One place carries this. At two others the answers were at noise level or fell under the sham cover too. Read once on the Mac's graphics chip.

**For others.** A reader's answer at one depth can belong to a sheet several voxels away. Cover the neighbour before you believe it.

<a id="do-sheets-show-their-backs"></a>
### 4.9 Did our sheets show the reader their backs?

*1 December 2026 · not shown · counted: once*

**Question.** Is part of our papyrus read from behind because the direction of the sheet is turned there?

**What we did.** On the flattened sheets of one slab of PHerc 0211 we measured at 18.6 million points whether the sheet faces outward, as it must in a roll.

**Result.** No. Only 413 points (0.002 %) were turned, and 94.2 % faced outward clearly.

**Limits.** One slab and one way of laying sheets. Pieces straight from a tracer, with a direction of their own at each point, were not measured.

**For others.** Take the direction from the whole flattened sheet, not point by point.

<a id="how-deep-one-answer-reaches"></a>
### 4.10 How fast does a reader's answer change with depth?

*1 December 2026 · worked in part · counted: first look*

**Question.** If the layers are taken a little deeper, how long does a reader still give the same answer?

**What we did.** On 18 spots in the middle of PHerc 0211 we read the same place again every 2 voxels of depth and compared the maps.

**Result.** After 2 voxels the maps agree at 0.95, after 6 at 0.57, after 10 at 0.14. From 12 on nothing is left (0.02).

**Limits.** One scroll and one reader, a public offshoot of Reader V3 by broekzak. Read once on the Mac's graphics chip.

**For others.** A sheet that lies 6 voxels off shows a clearly different map, and 12 voxels off another one altogether.

<a id="are-surfaces-laid-back-to-front"></a>
### 4.11 Are some surfaces laid back to front?

*8 December 2026 · worked in part · counted: once*

**Question.** Are some of our rendered surfaces laid with their back to the front?

**What we did.** An ink reader must be told which side of a sheet is the front. For 42 rendered surfaces of PHerc 0211 we worked out, by geometry alone, whether their depth runs away from the middle of the roll or toward it.

**Result.** All 42 face the same way. The measure ran from +0.483 to +0.933, and a surface laid back to front would have been negative.

**Limits.** It assumes that our render program puts the depth of all surfaces in the same direction.

**For others.** Rule out a turned surface by geometry before you trust or blame an ink reader.

<a id="does-the-bare-scan-show-lines"></a>
### 4.12 Does the bare scan show lines where a reader does?

*11 December 2026 · did not work · counted: once*

**Question.** Where an ink reader shows lines, does the plain brightness of the scan rise and fall with them?

**What we did.** On our practice sheets of PHerc 0211 we measured the strength of the line rhythm in the brightness of the papyrus and in the map of Argus V3.

**Result.** The brightness showed none: its rhythm had a strength of 0.35 to 1.3.

**Limits.** A few sheets of one scroll. The maps are single runs on a Mac's graphics chip.

**For others.** In a scan of this kind the plain brightness of the papyrus does not show the lines.

<a id="surfaces-seen-from-the-wrong-side"></a>
### 4.13 Surfaces rendered from the wrong side

*11 December 2026 · worked in part · counted: once*

**Question.** Were all our surfaces laid into the scan the same way round before the ink reader saw them?

**What we did.** We compared the direction of every surface with the direction away from the centre of the roll, and compared ink maps where two surfaces lie on the same papyrus.

**Result.** One set was turned round: all 87 surfaces of it faced inward, while the 1,298 others faced outward. On the same papyrus its "turned back" map agreed with the front map of the others, in 25 / 25 pairs.

**Limits.** The check needs a centre line that is roughly right.

**For others.** Before you call papyrus silent, check that the reader looked at the written side.

<a id="automatic-and-hand-made-surfaces"></a>
### 4.14 Automatic and hand-made surfaces under the same reader

*11 to 12 December 2026 · worked in part · counted: once*

**Question.** Does an ink reader give the same map on our automatic surfaces as on sheets traced by hand?

**What we did.** Where our surfaces lie on the same papyrus as hand-made sheets, we compared the two ink maps point by point, and also the map of the front with that of the turned back.

**Result.** On new surfaces the two maps agreed at 0.85-0.89, front and turned back at 0.04-0.19. Our surfaces lay a pixel or two from the hand-made ones, but they covered only 30-56 % of them.

**Limits.** Only where our surfaces do lie on the same sheet. The maps are single runs on a Mac's graphics chip.

**For others.** On this scroll the holes in an automatic surface cost more than its small errors in depth.

<a id="how-much-ink-the-reader-sees"></a>
### 4.15 How much ink a strong reader sees

*11 to 12 December 2026 · worked in part · counted: once*

**Question.** How much of the ink that a much finer scan shows does a strong public reader find in a scan of our kind?

**What we did.** We ran Argus V3 (ruiconte) on 94 windows of PHerc 0139 and 0814 drawn by lot and held its map against the public ink maps of a finer scan.

**Result.** It found 39.6 % of the ink when one in twenty bare spots was marked too; the bare brightness of the scan found no more than chance.

**Limits.** The reader has learned from both scrolls, and the finer map is itself the work of a net.

Told at length on the page *how-much-ink-is-seen*.

<a id="read-a-sheet-grown-by-a-net"></a>
### 4.16 Reading a sheet grown by a flood-filling net

*13 December 2026 · built, never tested · counted: first look*

**Question.** Would the ink reader show the published lines on a sheet that a flood-filling net has grown?

**What we did.** The test was built and checked: the sheet with the published lines, the grown one and a deliberately wrong one were to be read side by side. It was to run only if the grown sheet passed a test of its shape.

**Result.** The grown sheet did not pass, so nothing was read.

**Limits.** The net itself is told on the page turn-numbers.

<a id="other-depths-for-missed-ink"></a>
### 4.17 Does another depth bring missed ink back?

*14 December 2026 · did not work · counted: twice*

**Question.** Is ink missed because the sheet was read a little too high, too low or too slanted?

**What we did.** We read the same windows with Argus V3 at other depths, at a depth of its own for every small tile, and with the sheet tilted.

**Result.** No. One other depth for all: -3.6 points, and 1 of 42 missed pieces came back. A depth of its own for every tile: -9.9 points, 0 came back and 5 seen ones were lost.

**Limits.** These public sheets already lay well, and part of the maps was read once on the Mac's graphics chip. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *how-much-ink-is-seen*.

<a id="height-of-the-surface-as-ink-signal"></a>
### 4.18 Does the height of the surface show the ink?

*14 December 2026 · did not work · counted: twice*

**Question.** Can ink be found by the height, thickness or roughness of the sheet, measured finer than a voxel?

**What we did.** On the same 94 windows of PHerc 0139 and 0814 we measured the two faces of the sheet along its depth and fitted a detector to them.

**Result.** Hardly: it finds 7.8 % of the ink when one bare px in twenty is marked too. Added to Argus V3 it made the result worse.

**Limits.** This scan is coarse and smoothed; a finer one may show more.

Told at length on the page *how-much-ink-is-seen*.

<a id="layers-of-pherc-0500p2-as-stored"></a>
### 4.19 Are PHerc 0500P2's layers stored upside down?

*22 December 2026 · worked in part · counted: once*

**Question.** Do the public layers of PHerc 0500P2 run the other way round than those of PHerc 0139?

**What we did.** Brightness by layer had hinted at it, and the shape of the meshes could not settle it. So a small reader that had never learned a letter of this scroll read its labelled windows as stored and reversed, with the sheet on the same layer both times. The rule was written before.

**Result.** No, they lie as stored. Read that way ink ranked higher on all four sheets, by +.181, +.202, +.181 and +.179. The same test on PHerc 0139 gave +.215.

**Limits.** Not checked by a second program. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**For others.** A sheet traced a little too deep can look like a stack stored upside down; bring the sheet to the same layer before you compare.

<a id="brightness-alone-cannot-place-a-sheet"></a>
### 4.20 Can the scan's brightness alone place a sheet?

*22 December 2026 · did not work · counted: once*

**Question.** Can a bent sheet be put back by the brightness of the scan, without the surface map?

**What we did.** Bent windows of PHerc 0139 were moved back once by the public surface map and once by the brightest line of the scan. We measured how far they then lay from the published sheet.

**Result.** Not by brightness. Short waves had put the sheet 3.80 voxels off; brightness left it at 4.12, the map at 2.49. Long waves went from 4.01 to 3.24 by brightness and to 2.20 by the map.

**Limits.** Windows of one scroll. The published sheet itself lies 2.11 voxels from the map's line, and which of the two is right this can't say.

**For others.** Place a sheet by the surface map, not by the greys alone.

<a id="do-our-layers-cost-a-reader"></a>
### 4.21 Do our own layers cost a reader anything?

*22 December 2026 · not shown · counted: once*

**Question.** How much of a small reader's score on known letters is left if the layers are made by our programs?

**What we did.** Small readers read nineteen windows of PHerc 0139 on the public layers and on ours, made in the old way, mended, and rendered anew.

**Result.** Can't tell. Left of the score: .91 [.78, 1.02] the old way, .95 [.89, 1.005] mended, .98 [.93, 1.02] rendered anew.

**Limits.** The readers had learned these windows, so their score is flattered.

<a id="does-ink-fade-in-moved-layers"></a>
### 4.22 Does ink fade when the layers are moved?

*22 December 2026 · worked in part · counted: once*

**Question.** Does Argus V3 (ruiconte) lose real ink if its window is moved up or down by some layers, so that such copies can serve as controls?

**What we did.** On 28 used windows of PHerc 0814 we moved the layers inward or outward, or turned them round. One test took the usual score, a second one the mean lift of the letters over bare papyrus. A half is guessing.

**Result.** The score was .747 on the sheet, .702 moved inward, .623 moved outward. Of the letters' mean lift the reversed copy keeps .08 [-.01, .18], the outward one .34 [.23, .47], the inward one .55 [.42, .69]. The strongest spots keep their height outward: 1.00 [.87, 1.16].

**Limits.** One net, one scroll, used windows. On bare papyrus its marks were even stronger in the outward copy, so that copy is no level ground.

**For others.** Test a control on known ink before you let a result depend on it.

<a id="half-a-layer-off"></a>
### 4.23 Our own layers lay half a layer off

*22 December 2026 · worked in part · counted: once*

**Question.** Do our layers of PHerc 0211 look to a reader like the public layers it learned from?

**What we did.** We made the public layers of windows of PHerc 0139 again with our own programs and compared every step, from the scan to the grey values.

**Result.** All steps agreed but the depth: in our stacks the sheet lay half a layer deeper than the readers know, and the likeness fell from .998 to .95. It has been mended since. Rows and columns agreed within .11 px.

**Limits.** That the mend helps a reader is not shown.

**For others.** Make a public window again with your own programs and compare it before you read anything new.

<a id="putting-a-bent-sheet-back"></a>
### 4.24 Putting a bent sheet back with the surface map

*22 December 2026 · worked in part · counted: once*

**Question.** If a sheet waves above and below the papyrus, can the surface map put it back so that reading recovers?

**What we did.** We bent the sheet in 18 windows of PHerc 0139 in waves, moved it back onto the ridge of the public surface map, and let five small readers of ours read all versions.

**Result.** The waves took .034 [.010, .057] of the score, and moving back gave .034 [.015, .054]. By our own filed rule there is still no word, because the control had moved a little too.

**Limits.** The readers had learned the letters of this scroll. A wrong layer in the surface map would not show.

**For others.** Say beforehand how large a change of the control matters.

<a id="cost-of-a-misplaced-sheet"></a>
### 4.25 What a sheet laid too high or too low costs

*22 December 2026 · worked in part · counted: once*

**Question.** How much of the reading is lost if the laid sheet lies some voxels off?

**What we did.** We moved the surface of windows of PHerc 0139 up and down before rendering, and small readers read them again.

**Result.** Left of the score: .92 [.83, 1.03] at 2 voxels, .78 [.68, .90] at 4 and .43 [.32, .58] at 8.

**Limits.** Windows the readers had learned; one scroll.

Told at length on the page *own-readers*.

<a id="which-way-the-layers-run"></a>
### 4.26 Which way do stored layers run through a sheet?

*22 December 2026 · worked in part · counted: once*

**Question.** Do the public layer stacks that teach ink readers run through the sheet in the same direction as our own stacks of PHerc 0211?

**What we did.** At 5 random spots in one window from each of 20 segments of PHerc 0139 and 0814 we sampled the scan along the mesh's own normal and compared it with the stored layers in both orders. Our own cutting program was tried on a made-up block whose brightness tells the depth.

**Result.** Yes. All 100 spots matched one order, with a likeness of .90 to .96 against at most .74 the other way round. In both kinds of stack the first layer is the outer side and the later ones go inward.

**Limits.** Only these segments were measured, and no scan of PHerc 0211 was read for it.

**For others.** Check the order of your layers on the scan itself before you use a turned stack as a control.

<a id="which-way-is-up-on-0500p2"></a>
### 4.27 Which way do the layers of PHerc 0500P2 run?

*22 December 2026 · not shown · counted: once*

**Question.** Do the public pieces of PHerc 0500P2 all have their written side on the same side of the stack?

**What we did.** From the shapes alone we asked whether the pieces face the same way and whether they bend the same way, as sheets on one side of a roll would.

**Result.** Open: all 46 pieces face the same way in space, but that gives one answer only if no core of a roll lies between them. Where sheets lie on each other they bend alike in 22 places and not alike in 54. Our first answer, one for all 46, is withdrawn.

**Limits.** Shapes only; no scan value and no label was used. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**Later.** A small reader settled it on four sheets the same day: the layers lie as stored (see: layers of PHerc 0500P2 as stored).

**For others.** On a flattened roll sheets above and below the core face the same way but have opposite written sides.

<a id="which-way-do-the-layers-run"></a>
### 4.28 Readers can tell which way the layers run

*23 December 2026 · worked · counted: once*

**Question.** Are the layers of a public set stored in the same order as in the scrolls our nets learned from, or the other way round?

**What we did.** Two of our nets read the same letters with the layers as stored and turned round. For PHerc 0172 the bar stood before any answer was opened. Neither net had learned these scrolls. A half is guessing.

**Result.** In the same order on all three scrolls. PHerc 0172 gave .770 and .743 as stored and .551 and .417 turned, PHerc 0841 .952 and .919 against .539 and .519, PHerc 0009B .808 and .770 against .518 and .498.

**Limits.** It needs labels and a net that sees the ink at all.

**For others.** Settle the direction of the layers before you teach or read; a net taught in one order fails in the other.

<a id="writing-on-a-bent-sheet"></a>
### 4.29 Does known writing survive a badly laid sheet?

*25 December 2026 · worked in part · counted: twice*

**Question.** Do judges still see known writing when the sheet is bent off its papyrus as our program's sheets are?

**What we did.** Known writing was read again on a surface bent by up to 9 px in depth, and AI judges marked it blind. The bar was fixed before.

**Result.** Yes, narrowly: 8 of 10 stayed marked; with one fewer the word would have been 'in part'.

**Limits.** Few squares, one scroll, one net.

Told at length on the page *REPORT.md*.

<a id="how-much-ink-is-lost-on-our-sheets"></a>
### 4.30 How much ink is lost on sheets we lay ourselves?

*25 December 2026 · worked in part · counted: once*

**Question.** Does an ink reader lose letters if the sheet was laid by our program and not taken from the published tracing?

**What we did.** At nine places of PHerc 0139 with public ink labels we laid the sheet anew from one point. The same reader read both sheets.

**Result.** The reader lost .042 of its score; .05 was allowed. Most of it came from one place where our sheet had run onto its neighbour; without it the loss is .009. An older, plainer program of ours lost .092.

**Limits.** Nine places of one scroll with clear layers.

**Later.** A later program of ours was read at the same nine places: see "Does known writing survive on our own sheets?" in the lists on reading ink. The two losses belong to two programs.

**For others.** One slip onto the neighbouring sheet costs more than all small errors together.

<a id="moving-a-laid-sheet-back"></a>
### 4.31 Moving a laid sheet back onto the papyrus

*25 December 2026 · did not work · counted: once*

**Question.** Can a program find out where a laid sheet lies too high or too low, and move it back?

**What we did.** It compares the greys across the sheet, field by field, with those of well laid sheets. We shifted sheets of PHerc 0139 on purpose, let the program mend them, and asked an ink reader what came back.

**Result.** It won back .695 of what a shift of 6 voxels had cost, a little more than asked (.667). But sheets that had lain right lost .0141 +- .0051 by it, more than the .010 we allowed, so it was dropped.

**Limits.** Sheets bent in waves did not come back at all. An earlier form of the program called squares right even after the layers had been taken out of the scan.

**For others.** Try every repair on sheets that need none and on papyrus without layers.

<a id="what-a-wrong-depth-costs"></a>
### 4.32 What does a sheet at the wrong depth cost?

*25 December 2026 · worked in part · counted: once*

**Question.** How much of known writing does the First Letters winner's net lose when a sheet lies a few pixels too high or too low?

**What we did.** On squares of PHerc 0139 with known ink the public sheet was moved up and down as a whole, and the net read it again.

**Result.** A move of 4 px cost .044 one way and .037 the other, counted in pairs ranked rightly. That is just under the .05 we had set as harm.

**Limits.** One scroll that the net knows, a few squares, and whole moves only. A sheet that wanders may cost more.

**For others.** Measure the depth a reader forgives before you decide whether a sheet is good enough.
