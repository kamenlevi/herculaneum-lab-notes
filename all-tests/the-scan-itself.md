# 5. The scan itself

24 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 5.1 | [Does ink stand up from the papyrus?](#ink-as-a-bump) | No. Height told ink from bare papyrus with an area under the curve of 0.469, and shifted labels gave 0.450 to 0.538. Added to brightness it brought +0.001. | did not work | once |
| 5.2 | [Two X-ray energies to find metal in ink](#two-energies-for-metal-in-ink) | Not shown. Lead would have to make up about 15 % of the ink layer by mass to show in a single voxel, and no strong spot lay on a papyrus surface. | not shown | once |
| 5.3 | [Is our compressed copy of the scan exact?](#is-our-copy-of-the-scan-exact) | All 3 blocks were identical to the last byte. | worked in part | once |
| 5.4 | [A coarse scan calculated from a fine one](#coarse-scan-made-from-a-fine-one) | Not well enough: the structure agreed at .46 where .50 was asked, and the texture had .34 to .83 of the real strength (.67 to 1.5 asked). The darkest and brightest greys lay at 45 and 136 and not at 18 and 175. So no reader was taught with it. | did not work | once |
| 5.5 | [Do the published layers lose ink by rounding?](#layers-in-full-precision) | A little: in full precision the detector finds 2.7 points more of the ink [+0.2, +5.6]. The bar for a new idea was 5 points, so it counts as a small gain only. | worked in part | once |
| 5.6 | [Other settings of the phase filter](#other-phase-filter-settings) | No setting was better than the usual one. All find 6 to 12 % of the ink when one bare px in twenty is marked too. | did not work | once |
| 5.7 | [PHerc 0211 is brighter and flatter than public scrolls](#greys-of-pherc-0211) | They lie outside the public range. In a layer near the surface the mean grey is 128 and not 101, and on the surface the spread is 30 and not 41. 89 % of the blocks are flatter than nearly all public ones. | worked in part | first look |
| 5.8 | [Sharpening the scan to bring out ink](#sharpening-the-scan) | Every setting was worse than the untouched scan: 5.5 to 6.3 % of the ink when one bare px in twenty is marked too. | did not work | once |
| 5.9 | [Is real faint ink smoother than its brightness?](#is-faint-ink-smoother-than-its-brightness) | In the two main ink layers the letters were relatively smoother, -.094 [-.140, -.053] on a log scale, against -.034 [-.074, +.014] on bare papyrus. Coarser detail and the upper layers showed nothing beyond bare papyrus. | worked in part | once |
| 5.10 | [Does cancelling papyrus grain uncover real ink?](#one-average-look-of-ink) | Not shown. On the plain layers the fixed look was as good as guessing, .496. With everything cancelled it was .520 [.485, .551]. Cancelling the grain brought .0282 [-.016, .0697]. | not shown | once |
| 5.11 | [How the papyrus of PHerc 0211 looks in the scan](#papyrus-of-pherc-0211-in-the-scan) | The sheet looks 40 µm wide against 61 on Paris 4, and its texture, measured against the contrast of the sheet, is about a third as strong. The scan settings are those of PHerc 0139 and 0814. | worked in part | once |
| 5.12 | [Can a finer scan be filtered to look coarse?](#filtering-a-finer-scan-to-look-coarse) | Mostly, except for the finest pattern. After our filter the two were alike by .612 at waves of 2.5 to 4 px, and by .817, .873 and .898 at longer ones. Of the coarse scan's strength at the finest waves a share of .579 could not be explained by any filter. | worked in part | first look |
| 5.13 | [Do four scans look alike to an ink reader?](#four-scans-in-the-eyes-of-argus) | Three are alike. On Paris 4 the step from layer to layer is .76 against .51 to .55, about 40 % rougher, and the spread 1.05 against .86 to .91. | worked in part | once |
| 5.14 | [Is a scan's finest pattern papyrus or noise?](#finest-pattern-papyrus-or-noise) | Mostly papyrus. The pattern fitted the finer scan by .67 +- .08, the wrong pairs by -.001. That the pattern repeats from layer to layer is mostly the scan's blur. | worked in part | once |
| 5.15 | [Is ink where bare papyrus predicts wrongly?](#what-bare-papyrus-does-not-explain) | Not shown. The plain layers gave .535, the misses .016 [-.010, +.041] more. | not shown | first look |
| 5.16 | [What does the coarse scan cost a reader?](#what-the-coarse-scan-costs-a-reader) | Yes. The coarse scan cost at least 5 points, that is pairs in a hundred, though the net had learned these places only in the coarse scan. | worked in part | first look |
| 5.17 | [Can raw greys alone show lines of writing?](#lines-in-the-raw-scan-without-labels) | No. At the two distances tried the chance of such a beat was .99 and .50, where .0025 was asked. A second program found none either. Taught with labels, the best mixture put ink above bare papyrus in 65.1 of 100 pairs [63.6, 66.7] on windings it had not learned; shuffled labels gave 50.4. | did not work | twice |
| 5.18 | [Does cutting layers out of the scan hide ink?](#does-our-own-cutting-hide-ink) | Hardly. One more cut cost .002 [-.003, +.008] on the coarse scan. On the sharper scan it cost .012 [.003, .022]. | not shown | once |
| 5.19 | [The scanner's own rhythm looks like lines of text](#the-scanners-rhythm-looks-like-lines) | They can. As it is, the scan shows a rhythm of 4.54 mm, half a turn of the scanner, 20.2 spreads above chance. With the bands taken out it is -1.3, and the real lines of this scroll stand at 5.9 mm. | test was faulty | once |
| 5.20 | [Are the published lines clearer in the new volume?](#new-volume-at-the-published-lines) | Not shown. On PHerc 0211 it gave .951 on the old volume and .936 on the new one, -.015 [-.039, +.009], a 99 % range; .5 is guessing. On PHerc 0009B it gave .965 and .962. | not shown | twice |
| 5.21 | [Does a sheet's surface follow the fibres beneath it?](#does-the-surface-follow-its-fibres) | Yes. Loosened papyrus read .68 [.64, .71] of the untouched on PHerc 0139 and .70 [.66, .73] on PHerc 0009B, an untouched copy 1.02. The surface followed its fibres by .87 and .84 there, and by only .49 on one group of our own sheets of PHerc 0211. | worked in part | once |
| 5.22 | [Does ink read better in the new volume?](#new-volume-ink-or-only-a-filter) | A little. The linear reader went from .778 to .788, +.0095 [+.001, +.020]; .5 is guessing. The small nets went from .827 to .848, but the old volume with the filter already gave .842, and what the new one had beyond that was +.005 [-.006, +.020]: mostly a filter. | worked in part | once |
| 5.23 | [Is ink missed more far from the scanner's axis?](#ink-far-from-the-scanners-axis) | Not shown. The net missed .230 of the far marks and .171 of the near ones, a difference of +.059 [-.005, +.125]. | not shown | once |
| 5.24 | [Is the second reconstruction of a scan sharper?](#new-volume-sharper) | At waves of 2.5 to 8 voxels the new volume is more like the finer scan, by +.109 [+.083, +.136], and on 18 of 18 pieces. | worked in part | once |

## The tests one by one

<a id="ink-as-a-bump"></a>
### 5.1 Does ink stand up from the papyrus?

*22 November 2026 · did not work · counted: once*

**Question.** Is ink seen as a small bump on the sheet in the sharpest public scan?

**What we did.** On the sharp scan of PHerc 0139 we measured the height of the sheet's face at known ink and beside it. As a control we did the same with shifted labels.

**Result.** No. Height told ink from bare papyrus with an area under the curve of 0.469, and shifted labels gave 0.450 to 0.538. Added to brightness it brought +0.001.

**Limits.** One scroll, one scan.

**For others.** On this scroll the ink can't be found by its thickness.

<a id="two-energies-for-metal-in-ink"></a>
### 5.2 Two X-ray energies to find metal in ink

*22 November 2026 · not shown · counted: once*

**Question.** Do two scans at different energies show metal in the ink?

**What we did.** PHerc Paris 4 was scanned at 78 and at 137 keV. We laid one scan on the other and looked for places that differ more than papyrus should.

**Result.** Not shown. Lead would have to make up about 15 % of the ink layer by mass to show in a single voxel, and no strong spot lay on a papyrus surface.

**Limits.** The scans did not lie on each other exactly, and that sets the floor.

<a id="is-our-copy-of-the-scan-exact"></a>
### 5.3 Is our compressed copy of the scan exact?

*11 December 2026 · worked in part · counted: once*

**Question.** Did we lose detail in pressed places because we work with a compressed copy of the public scan?

**What we did.** We loaded three blocks of pressed layers from the public server and compared them with our copy, value by value.

**Result.** All 3 blocks were identical to the last byte.

**Limits.** Three small blocks out of a whole scroll.

**For others.** It takes minutes to rule out your own copy as the cause.

<a id="coarse-scan-made-from-a-fine-one"></a>
### 5.4 A coarse scan calculated from a fine one

*14 December 2026 · did not work · counted: once*

**Question.** Can the fine scan of a scroll be turned by calculation into the kind of scan the Grand Prize scrolls have?

**What we did.** That would give readers many more lessons. We calculated coarse windows of PHerc 0139 from its fine scan, with the filters of the coarse one and some noise, and held them against the real coarse scan of the same papyrus. The bars were written down before.

**Result.** Not well enough: the structure agreed at .46 where .50 was asked, and the texture had .34 to .83 of the real strength (.67 to 1.5 asked). The darkest and brightest greys lay at 45 and 136 and not at 18 and 175. So no reader was taught with it.

**Limits.** Six windows and one way of calculating. Argus V3 read both kinds about equally well on average, but not window by window. The numbers come from our notes of those days.

**For others.** The calculated scan lacks the slow changes of grey. Compare the strength of every width, not only the picture.

<a id="layers-in-full-precision"></a>
### 5.5 Do the published layers lose ink by rounding?

*14 December 2026 · worked in part · counted: once*

**Question.** The published layers of a sheet are stored in whole grey steps. Is ink lost by that?

**What we did.** We cut the layers of 35 windows of PHerc 0139 anew from the scan in full precision and fitted the same simple detector to both.

**Result.** A little: in full precision the detector finds 2.7 points more of the ink [+0.2, +5.6]. The bar for a new idea was 5 points, so it counts as a small gain only.

**Limits.** It was never tried with a strong reader.

Told at length on the page *how-much-ink-is-seen*.

<a id="other-phase-filter-settings"></a>
### 5.6 Other settings of the phase filter

*14 December 2026 · did not work · counted: once*

**Question.** Does ink stand out better if the filter that turns the raw scan into greys is set differently?

**What we did.** For 35 windows of PHerc 0139 a version of the scan without this filter is public. We applied the filter ourselves with many settings and fitted the same simple detector each time.

**Result.** No setting was better than the usual one. All find 6 to 12 % of the ink when one bare px in twenty is marked too.

**Limits.** Asked with a simple detector; a net that learned on another setting was not tried.

Told at length on the page *how-much-ink-is-seen*.

<a id="greys-of-pherc-0211"></a>
### 5.7 PHerc 0211 is brighter and flatter than public scrolls

*14 December 2026 · worked in part · counted: first look*

**Question.** Do sheets of PHerc 0211 look in the scan like the public scrolls that readers learned from?

**What we did.** We compared the greys of blocks from PHerc 0211 with public windows of PHerc 0139 and 0814, all from the same kind of scan.

**Result.** They lie outside the public range. In a layer near the surface the mean grey is 128 and not 101, and on the surface the spread is 30 and not 41. 89 % of the blocks are flatter than nearly all public ones.

**Limits.** One sample of blocks. The papyrus, the scan or the depth of our sheets may be the cause.

**Later.** Giving PHerc 0211 the public greys made the reader worse: see evening-out-the-greys.

**For others.** Look at the greys of a new scroll before you trust a reader's silence on it.

<a id="sharpening-the-scan"></a>
### 5.8 Sharpening the scan to bring out ink

*14 December 2026 · did not work · counted: once*

**Question.** Does ink stand out better if the known blur of the scan is calculated back?

**What we did.** We sharpened 88 windows of PHerc 0139 and 0814 with four settings of two known methods and fitted the same simple detector as before.

**Result.** Every setting was worse than the untouched scan: 5.5 to 6.3 % of the ink when one bare px in twenty is marked too.

**Limits.** Asked with a simple detector, not with a strong reader.

Told at length on the page *how-much-ink-is-seen*.

<a id="is-faint-ink-smoother-than-its-brightness"></a>
### 5.9 Is real faint ink smoother than its brightness?

*18 December 2026 · worked in part · counted: once*

**Question.** Does faint ink raise the fine detail of papyrus less than its brightness?

**What we did.** Layer by layer we compared the fine detail inside real faint letters, divided by their brightness, with a ring round them. We did the same on bare papyrus.

**Result.** In the two main ink layers the letters were relatively smoother, -.094 [-.140, -.053] on a log scale, against -.034 [-.074, +.014] on bare papyrus. Coarser detail and the upper layers showed nothing beyond bare papyrus.

**Limits.** The ring is no neutral reference: bare papyrus shows an offset of its own, about a third as large.

**For others.** If you compare a small spot with a large ring, always do the same on bare papyrus.

Told at length on the page *synthetic-ink*.

<a id="one-average-look-of-ink"></a>
### 5.10 Does cancelling papyrus grain uncover real ink?

*21 December 2026 · not shown · counted: once*

**Question.** Does knowing how bare papyrus varies from pixel to pixel help to tell clear ink of Paris 4 from bare papyrus by one fixed look?

**What we did.** The average look of ink, learned at other places, was held against 231 clear letters: on the plain layers, and with the links between layers and between neighbouring pixels cancelled. The rule was written before.

**Result.** Not shown. On the plain layers the fixed look was as good as guessing, .496. With everything cancelled it was .520 [.485, .551]. Cancelling the grain brought .0282 [-.016, .0697].

**Limits.** One scroll, letters chosen by a network, one fixed look for all of them. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** One average look of ink, held against each place, finds nothing.

<a id="papyrus-of-pherc-0211-in-the-scan"></a>
### 5.11 How the papyrus of PHerc 0211 looks in the scan

*20 to 21 December 2026 · worked in part · counted: once*

**Question.** Does the papyrus of PHerc 0211 differ in the scan from papyrus that ink readers know?

**What we did.** We measured bare papyrus of laid sheets of PHerc 0211 and of Paris 4 with one program: depth, width of the sheet, texture and direction of the fibres.

**Result.** The sheet looks 40 µm wide against 61 on Paris 4, and its texture, measured against the contrast of the sheet, is about a third as strong. The scan settings are those of PHerc 0139 and 0814.

**Limits.** Five places only. The two scrolls were rendered in different ways, which may make part of the difference. The spacing of the fibres could not be measured. Part of Paris 4 was closed for a later test, and some of our tests touched it by mistake.

<a id="filtering-a-finer-scan-to-look-coarse"></a>
### 5.12 Can a finer scan be filtered to look coarse?

*22 December 2026 · worked in part · counted: first look*

**Question.** Can PHerc 0139's finer scan be filtered so that it looks like the coarse scan that readers must read?

**What we did.** We took 29 pairs of windows on 11 pieces that show the same papyrus in both scans, tried filters on the finer one, and compared the patterns at four ranges of wave length.

**Result.** Mostly, except for the finest pattern. After our filter the two were alike by .612 at waves of 2.5 to 4 px, and by .817, .873 and .898 at longer ones. Of the coarse scan's strength at the finest waves a share of .579 could not be explained by any filter.

**Limits.** One scroll. The unexplained share holds noise of both scans and errors in laying one on the other.

**Later.** A later test on the raw volumes, told in synthetic-ink, found the filtered finer scan and the real coarse one much more alike.

<a id="four-scans-in-the-eyes-of-argus"></a>
### 5.13 Do four scans look alike to an ink reader?

*22 December 2026 · worked in part · counted: once*

**Question.** Do the scans of PHerc 0139, 0814, 0500P2 and Paris 4 look alike to Argus V3 (ruiconte) once it has scaled them its own way?

**What we did.** We scaled windows from all four as the net does and measured the spread, the fine detail and the step from one layer to the next. No label was used.

**Result.** Three are alike. On Paris 4 the step from layer to layer is .76 against .51 to .55, about 40 % rougher, and the spread 1.05 against .86 to .91.

**Limits.** Grey values only; whether the difference costs a reader anything was not tested. Part of this scroll was closed for a later test, and some of our tests touched it by mistake. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

<a id="finest-pattern-papyrus-or-noise"></a>
### 5.14 Is a scan's finest pattern papyrus or noise?

*22 December 2026 · worked in part · counted: once*

**Question.** Is the finest pattern in the coarse scan of PHerc 0139 real papyrus, or noise of the scanner?

**What we did.** At 12 spots we held the coarse scan against a finer scan (2.399 um) of the same papyrus, and against finer spots that did not belong to it.

**Result.** Mostly papyrus. The pattern fitted the finer scan by .67 +- .08, the wrong pairs by -.001. That the pattern repeats from layer to layer is mostly the scan's blur.

**Limits.** One scroll, spots picked by us, and no rule written beforehand. It says nothing about ink.

**For others.** A net that guesses a hidden layer from its neighbours may earn much of its mark by learning the blur.

<a id="what-bare-papyrus-does-not-explain"></a>
### 5.15 Is ink where bare papyrus predicts wrongly?

*22 December 2026 · not shown · counted: first look*

**Question.** If a predictor learns bare papyrus, do its misses tell ink from bare papyrus better than the plain layers do?

**What we did.** On training papyrus of Paris 4 a predictor learned each pixel from its surroundings. It explained a share of .954 of the layers on bare papyrus of other windows. A plain judge then used either the layers or the misses.

**Result.** Not shown. The plain layers gave .535, the misses .016 [-.010, +.041] more.

**Limits.** Few windows and a very simple judge. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

<a id="what-the-coarse-scan-costs-a-reader"></a>
### 5.16 What does the coarse scan cost a reader?

*22 December 2026 · worked in part · counted: first look*

**Question.** Does the same net read the same letters better in a finer scan shrunk to the same pixel size?

**What we did.** We took 58 clear pieces of ink on PHerc 0139 and let one of our nets read the same pixels in the coarse scan and in the finer one, shrunk and filtered.

**Result.** Yes. The coarse scan cost at least 5 points, that is pairs in a hundred, though the net had learned these places only in the coarse scan.

**Limits.** One net, clear ink only, places it had learned from, and no rule written before.

**For others.** Part of what a reader misses is lost in the coarse scan, not in the net.

<a id="lines-in-the-raw-scan-without-labels"></a>
### 5.17 Can raw greys alone show lines of writing?

*23 December 2026 · did not work · counted: twice*

**Question.** Can plain numbers from the raw scan, without a net and without labels, find the lines of writing on PHerc 0139?

**What we did.** We searched 58 plain numbers of the layers, such as brightness and how alike neighbouring layers are, for a beat at the distance of the lines. One half of the scroll was used to build the search; the other half was counted once, by a rule written before.

**Result.** No. At the two distances tried the chance of such a beat was .99 and .50, where .0025 was asked. A second program found none either. Taught with labels, the best mixture put ink above bare papyrus in 65.1 of 100 pairs [63.6, 66.7] on windings it had not learned; shuffled labels gave 50.4.

**Limits.** One scroll and one form of the idea.

**For others.** The scanner leaves a band of its own, here every 4.65 mm, close to the distance of the lines; take it out before you count lines.

<a id="does-our-own-cutting-hide-ink"></a>
### 5.18 Does cutting layers out of the scan hide ink?

*22 to 23 December 2026 · not shown · counted: once*

**Question.** Layers are sampled between the voxels by a straight-line mean, which blurs a little: does that hide ink from a reader?

**What we did.** The same pieces of ink on PHerc 0139 were cut once more in the same way, to see what one more cut costs one of our nets.

**Result.** Hardly. One more cut cost .002 [-.003, +.008] on the coarse scan. On the sharper scan it cost .012 [.003, .022].

**Limits.** One net and clear ink only. The cost of the first cut itself can't be seen this way, only guessed from the second.

**For others.** On a coarse scan a better way of sampling the layers isn't where the ink is lost.

<a id="the-scanners-rhythm-looks-like-lines"></a>
### 5.19 The scanner's own rhythm looks like lines of text

*23 December 2026 · test was faulty · counted: once*

**Question.** Can the bands that a spiral scan leaves behind pass for lines of writing?

**What we did.** On PHerc 0009B we looked for an even distance of lines twice: once in the scan as it is, once with the scanner's bands taken out.

**Result.** They can. As it is, the scan shows a rhythm of 4.54 mm, half a turn of the scanner, 20.2 spreads above chance. With the bands taken out it is -1.3, and the real lines of this scroll stand at 5.9 mm.

**Limits.** Measured on one scroll. PHerc 0211 has such bands too, about a quarter as strong.

**For others.** Take the scanner's period out before you look for lines, and be wary of a rhythm that is the same at every depth.

<a id="new-volume-at-the-published-lines"></a>
### 5.20 Are the published lines clearer in the new volume?

*24 December 2026 · not shown · counted: twice*

**Question.** Does the First Letters winner's net tell strokes from bare papyrus better in the new reconstruction of PHerc 0211 than in the old one, at the place of the published lines?

**What we did.** The same net read both volumes on the processor. It was scored on strokes that networks had drawn on the old volume. It also read 200 places of PHerc 0009B in both volumes.

**Result.** Not shown. On PHerc 0211 it gave .951 on the old volume and .936 on the new one, -.015 [-.039, +.009], a 99 % range; .5 is guessing. On PHerc 0009B it gave .965 and .962.

**Limits.** The net grew up on old volumes and the strokes come from maps of the old volume; both are unfair to the new one. The same windows had been asked several questions before. Nets drew those strokes, so .951 shows how well nets agree, not how well the ink is seen.

**For others.** A net taught on the old reconstruction can't show what a new one is worth; teach one on each.

<a id="does-the-surface-follow-its-fibres"></a>
### 5.21 Does a sheet's surface follow the fibres beneath it?

*24 December 2026 · worked in part · counted: once*

**Question.** Can the coarse scan show how closely a sheet's surface follows the fibres a few pixels beneath it?

**What we did.** The height of the surface was compared with the greys just beneath it, only at pixels where the face was found. As a test, bare papyrus was loosened from its fibres by program. The rule was written before and tried on fresh places.

**Result.** Yes. Loosened papyrus read .68 [.64, .71] of the untouched on PHerc 0139 and .70 [.66, .73] on PHerc 0009B, an untouched copy 1.02. The surface followed its fibres by .87 and .84 there, and by only .49 on one group of our own sheets of PHerc 0211.

**Limits.** The low number on PHerc 0211 may come from how our sheets lie, not from the papyrus. It says nothing about ink.

**For others.** Count only pixels where the sheet's face is really found; filled-in guesses made an earlier version of this measure blind.

<a id="new-volume-ink-or-only-a-filter"></a>
### 5.22 Does ink read better in the new volume?

*24 December 2026 · worked in part · counted: once*

**Question.** Can a reader tell ink from bare papyrus better in the new reconstruction, and is any gain more than a sharpening filter would give?

**What we did.** On 60 windows of PHerc 0009B a simple linear reader and small nets were taught anew on each volume. The old volume was also put through one fixed filter that gives it the new one's strength at every wave length.

**Result.** A little. The linear reader went from .778 to .788, +.0095 [+.001, +.020]; .5 is guessing. The small nets went from .827 to .848, but the old volume with the filter already gave .842, and what the new one had beyond that was +.005 [-.006, +.020]: mostly a filter.

**Limits.** One scroll; the ranges are 97.5 % ranges. A control failed for the small nets, and both readers hardly notice lost fine detail, so a real gain from finer detail could be there unseen.

**For others.** Before you pay for a new volume, sharpen the old one with one fixed filter and compare.

<a id="ink-far-from-the-scanners-axis"></a>
### 5.23 Is ink missed more far from the scanner's axis?

*24 December 2026 · not shown · counted: once*

**Question.** Does the First Letters winner's net miss real ink more often where the papyrus lay far from the scanner's turning axis?

**What we did.** On PHerc 0139, on windings the net had not learned, we compared marks beyond 1,250 px from the axis with nearer ones. Maps of a finer scan said where ink is. The rule was written before, and a planted difference of .15 was found in 10 of 10 tries.

**Result.** Not shown. The net missed .230 of the far marks and .171 of the near ones, a difference of +.059 [-.005, +.125].

**Limits.** One scroll, and two sets of marks that lean by different amounts.

<a id="new-volume-sharper"></a>
### 5.24 Is the second reconstruction of a scan sharper?

*24 December 2026 · worked in part · counted: once*

**Question.** Is the new public reconstruction of a scan closer to a finer scan of the same papyrus than the old one?

**What we did.** The Challenge team put a second reconstruction of several scans online. On PHerc 0009B we matched the voxel grids of the old and the new volume and held both, piece by piece, against that scroll's own finer scan. The question was written down before any number.

**Result.** At waves of 2.5 to 8 voxels the new volume is more like the finer scan, by +.109 [+.083, +.136], and on 18 of 18 pieces.

**Limits.** One scroll. The measure hardly notices a mere blur, and in dark places inside the scroll fine noise is 1.4 times stronger in the new volume.

**For others.** Hold a new reconstruction against a finer scan of the same papyrus before you cut everything anew from it.
