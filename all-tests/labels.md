# 3. Ink labels

20 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 3.1 | [Training on a reader's own map](#training-on-the-readers-own-map) | Stopped. The published ink map was the reader's own output: our copy of the reader already gave r 0.972 with it, so there was nothing to learn. | stopped | once |
| 3.2 | [How much public ink label exists for such scans](#how-much-public-ink-label) | For scans with the same settings there were 3.69 cm² of marked ink in 12.16 cm² of checked surface, on 11 pieces of 4 scrolls. | worked in part | once |
| 3.3 | [Laying ink maps of a finer scan on ours](#ink-maps-of-a-finer-scan-laid-on-ours) | 49 / 50 pieces fitted. But the shift was the same everywhere, 8 pixels one way and 8.5 the other, and we put it down to the reader's map. | worked in part | once |
| 3.4 | [Are public labels shifted differently from tile to tile?](#labels-shifted-from-tile-to-tile) | Can't tell. One step for all, 8 px up and 10 px left, was confirmed. For single tiles the two halves gave unrelated answers. | not shown | once |
| 3.5 | [A list of surely real ink marks of Paris 4](#a-list-of-sure-ink) | 163 large marks pass, with a share of false ones of about .034 [.018, .055]. No faint mark and no small one is sure by this rule. | worked in part | once |
| 3.6 | [Are Paris 4's public ink labels free of a model?](#how-hand-labels-were-made) | No. By the pages they begin as strokes drawn by hand and are refined in rounds with a model's predictions. They also leave most unclear spots out: only 81 of 307 lone faint marks lie where the labels say anything. | worked in part | once |
| 3.7 | [Are faint marks the ink of the next sheet?](#is-faint-ink-the-next-sheets-ink) | Hardly any: share explained 0.003 [-0.042, 0.059] on each side. | not shown | once |
| 3.8 | [Can a second ink map fill gaps in labels?](#labels-from-a-second-ink-map) | Strong marks passed: .950 of 40 marks lay on ink of the best map. The bare papyrus came out right on its bar, with .030 of it ink in the best map. Weak marks are no labels: of those with values of 128 to 160 only .24 lay on ink. | worked in part | once |
| 3.9 | [Do labels laid on the ink teach better?](#labels-laid-on-the-ink) | Yes on PHerc 0814: from .683 to .703, +.020 [+.006, +.034]. | worked in part | twice |
| 3.10 | [How many letters really teach in a pile of lessons](#how-many-letters-really-teach) | The first set had 1,637 marks, worth 772 evenly used ones; with more windows it had 2,172, worth 1,289. | worked in part | once |
| 3.11 | [Is ink bright, or does the labeller like bright papyrus?](#is-brightness-the-labellers-taste) | Can't tell. Marks in gaps are +4.45 grey values brighter than their surroundings, with a range of [-1.04, +10.06]; marks on lines +0.57 [-2.05, +2.72]. A planted difference came back exactly. | not shown | once |
| 3.12 | [Unread papyrus was taught as bare](#unread-papyrus-taught-as-bare) | In one of our sets 33 % of the bare places, in another 42 %, lay on papyrus nobody had read. A second public map marks 10 to 25 % of the open pixels there as ink. | worked in part | once |
| 3.13 | [Where public ink labels lie, scroll by scroll](#where-labels-lie-on-other-scrolls) | They lie down and right of the ink by about 10 x (1 - f / c) pixels, f and c being the pixel sizes of the fine and the coarse scan. For PHerc 0500P2 that rule gives 7.63; measured 7.6 and 7.8. | worked in part | once |
| 3.14 | [Do PHerc 0841's labels lie beside the ink too?](#label-shift-on-pherc-0841) | Yes: 6.6 pixels down and 7.2 right on all three pieces; the known rule says 7.4. The readers gave no sure word, because one of them missed its control. | worked in part | twice |
| 3.15 | [Do hand-drawn labels of PHerc 0172 lie on the ink?](#drawn-labels-beside-the-ink) | On four yes, within 4.5 pixels. On two the drawing lies 24 and 26 pixels left of the ink; they were left out. On every piece ink is brighter than papyrus, by 2 to 9 grey values. | worked in part | once |
| 3.16 | [How many strokes that a net draws are ink?](#strokes-drawn-by-a-net) | Of the pixels with a known label 57 % [39, 76] lay on ink and 43 % on bare papyrus, although the net had learned most of these windows. For the strongest 5 % of Argus V3's marks it was .64 [.51, .77]. | worked in part | once |
| 3.17 | [How sure is an ink label, by its strength?](#how-sure-is-a-label-by-strength) | Of the strongest marks 0.88 [0.85, 0.90] are confirmed, of the next class 0.63 [0.59, 0.66], at a strength of 192 to 208 0.43 [0.39, 0.47], and at 176 to 192 only 0.33 [0.28, 0.37]. | worked in part | once |
| 3.18 | [Is papyrus close to a stroke surely bare?](#is-papyrus-beside-a-stroke-bare) | At 16 to 24 px from our ink it marks 9.8 % of the pixels as ink, beyond 80 px 4.8 %. Of our labelled ink itself it confirms only 45.9 %. | worked in part | once |
| 3.19 | [Is the label shift the same on every piece?](#label-shift-on-every-piece) | Yes, as far as we can tell. The map of the finest scan lies 8.9 px down and 8.7 px right on all 37 pieces, and the two maps agree to 2 px on 34 of them. | worked in part | once |
| 3.20 | [A ruler for drawn labels that can't tell](#ruler-for-drawn-labels-is-blind) | The planted shift was found on all five, the real place on none. A shift of 10 px or so is not excluded. | not shown | once |

## The tests one by one

<a id="training-on-the-readers-own-map"></a>
### 3.1 Training on a reader's own map

*25 and 26 November 2026 · stopped · counted: once*

**Question.** Can Reader V3 be trained further on the published lines of PHerc 0211?

**What we did.** Before the training we checked where the labels come from.

**Result.** Stopped. The published ink map was the reader's own output: our copy of the reader already gave r 0.972 with it, so there was nothing to learn.

**Limits.** Read once on the Mac's graphics chip.

**For others.** Ask where a label comes from before you train on it.

<a id="how-much-public-ink-label"></a>
### 3.2 How much public ink label exists for such scans

*7 December 2026 · worked in part · counted: once*

**Question.** How much public ink label is there for scans made like the one of PHerc 0211?

**What we did.** We measured the areas of all 33 public sets of ink labels and sorted them by the settings of the scan.

**Result.** For scans with the same settings there were 3.69 cm² of marked ink in 12.16 cm² of checked surface, on 11 pieces of 4 scrolls.

**Limits.** As of 7 December 2026, counted from the public files. How good the labels are was not tested.

<a id="ink-maps-of-a-finer-scan-laid-on-ours"></a>
### 3.3 Laying ink maps of a finer scan on ours

*11 December 2026 · worked in part · counted: once*

**Question.** Do the public ink maps from a 1.129 micrometre scan land on the right spot of the coarser scan that our readers learn from?

**What we did.** We laid the maps of 53 pieces of PHerc 0139 and 0814 on the coarse scan and looked for the shift at which they fit the map of Argus V3 best. The bar was fixed first.

**Result.** 49 / 50 pieces fitted. But the shift was the same everywhere, 8 pixels one way and 8.5 the other, and we put it down to the reader's map.

**Limits.** We went on teaching with the shift for some time.

**Later.** Later it turned out that the labels lie beside the ink, not the reader's map.

**For others.** A shift that is the same everywhere is a mistake to be mended, not a detail.

Told at length on the page *REPORT.md*.

<a id="labels-shifted-from-tile-to-tile"></a>
### 3.4 Are public labels shifted differently from tile to tile?

*14 December 2026 · not shown · counted: once*

**Question.** Public ink labels lie beside the ink by one fixed step. Does the step also change from tile to tile?

**What we did.** For small tiles of PHerc 0139, 0814 and 0500P2 we looked for the shift that fits the label best to Argus V3's map, twice, with separate halves of each tile. A second program used the middle lines of the strokes instead.

**Result.** Can't tell. One step for all, 8 px up and 10 px left, was confirmed. For single tiles the two halves gave unrelated answers.

**Limits.** The step was measured against a net's map, not against ink itself. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**For others.** Fit the two halves of a tile apart. If they disagree, the shift you found is noise.

<a id="a-list-of-sure-ink"></a>
### 3.5 A list of surely real ink marks of Paris 4

*21 to 22 December 2026 · worked in part · counted: once*

**Question.** Which marks of a public ink map can be called ink with little doubt, without a person reading them?

**What we did.** A mark had to be clear, large and to stand on a line of writing. How many false marks slip through was reckoned from the marks between the lines.

**Result.** 163 large marks pass, with a share of false ones of about .034 [.018, .055]. No faint mark and no small one is sure by this rule.

**Limits.** The map itself comes from a net. Small and thin ink can't get onto such a list. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Score a reader on clear marks that stand on a line; leave the faint ones out of the vote.

<a id="how-hand-labels-were-made"></a>
### 3.6 Are Paris 4's public ink labels free of a model?

*21 to 22 December 2026 · worked in part · counted: once*

**Question.** Can the public hand labels of Paris 4 serve as a witness that no ink net has touched?

**What we did.** We read the public pages about the labels and the files' own notes. No scan was opened.

**Result.** No. By the pages they begin as strokes drawn by hand and are refined in rounds with a model's predictions. They also leave most unclear spots out: only 81 of 307 lone faint marks lie where the labels say anything.

**Limits.** How many rounds each piece had is not public. This is how such labels are made, no fault in them. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Don't count agreement with such labels as an independent witness for faint ink.

<a id="is-faint-ink-the-next-sheets-ink"></a>
### 3.7 Are faint marks the ink of the next sheet?

*21 to 22 December 2026 · not shown · counted: once*

**Question.** Do faint marks between the lines of Paris 4 come from clear ink on the sheet behind or in front?

**What we did.** Through the public shapes we projected the clear ink of the neighbouring sheet onto the window and counted how many faint marks in the gaps lie on this shadow, against the same outlines at random places.

**Result.** Hardly any: share explained 0.003 [-0.042, 0.059] on each side.

**Limits.** Only where a traced neighbour lies close by, about a quarter of the cases. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

<a id="labels-from-a-second-ink-map"></a>
### 3.8 Can a second ink map fill gaps in labels?

*22 December 2026 · worked in part · counted: once*

**Question.** PHerc 0139's best ink map covers only a band of the scroll: can a second public ink map, made on a less fine scan, give labels outside it?

**What we did.** A rule took only strong marks of the second map as ink, those with a middle value of 224 or more, and only papyrus at least 24 px from any of its marks as bare. It was written down and then tried on windows, not used for it, where both maps exist.

**Result.** Strong marks passed: .950 of 40 marks lay on ink of the best map. The bare papyrus came out right on its bar, with .030 of it ink in the best map. Weak marks are no labels: of those with values of 128 to 160 only .24 lay on ink.

**Limits.** Both maps were drawn by networks from the same papyrus, so an error that both make stays hidden. No person marked these letters.

**For others.** Take only the strong marks of a second map, and leave the rest as not known.

<a id="labels-laid-on-the-ink"></a>
### 3.9 Do labels laid on the ink teach better?

*22 December 2026 · worked in part · counted: twice*

**Question.** Does a small reader learn more when the public labels are moved onto the ink before the lesson?

**What we did.** The same small reader was taught with crooked and with moved labels, three starts each. Question and bar were written before the first lesson.

**Result.** Yes on PHerc 0814: from .683 to .703, +.020 [+.006, +.034].

**Limits.** One small reader, on letters that had been scored before. For faint letters alone it isn't settled.

**For others.** Put the labels on the ink first.

Told at length on the page *own-readers*.

<a id="how-many-letters-really-teach"></a>
### 3.10 How many letters really teach in a pile of lessons

*22 December 2026 · worked in part · counted: once*

**Question.** How many different letters does a set of lessons hold, if some come far more often than others?

**What we did.** We counted how often each mark is drawn and turned that into the number of letters that would teach as evenly.

**Result.** The first set had 1,637 marks, worth 772 evenly used ones; with more windows it had 2,172, worth 1,289.

**Limits.** A count of the plan, not of what a net learned.

Told at length on the page *own-readers*.

<a id="is-brightness-the-labellers-taste"></a>
### 3.11 Is ink bright, or does the labeller like bright papyrus?

*22 December 2026 · not shown · counted: once*

**Question.** On PHerc 0139 labelled ink is brighter than bare papyrus. Is that ink, or did the net that drew the labels choose bright papyrus?

**What we did.** Between two lines nobody writes. So we compared faint marks in the gaps between lines with faint marks on the lines. If the ones in the gaps are as bright, brightness shows the taste of the labeller. Labels were first moved onto the ink.

**Result.** Can't tell. Marks in gaps are +4.45 grey values brighter than their surroundings, with a range of [-1.04, +10.06]; marks on lines +0.57 [-2.05, +2.72]. A planted difference came back exactly.

**Limits.** Few marks lie in gaps, and some of those may be ink of letters that reach out of their line.

<a id="unread-papyrus-taught-as-bare"></a>
### 3.12 Unread papyrus was taught as bare

*22 December 2026 · worked in part · counted: once*

**Question.** Is papyrus outside the finest scan of PHerc 0139 really bare where the public ink map shows no ink?

**What we did.** That map comes from a scan that covers only a band of the scroll. Outside it the picture is empty because nobody read there. We counted how many of our bare places lay there.

**Result.** In one of our sets 33 % of the bare places, in another 42 %, lay on papyrus nobody had read. A second public map marks 10 to 25 % of the open pixels there as ink.

**Limits.** What the mistake cost our readers isn't known, and the second map is the less clean one.

**For others.** Make a third class, not known, before you train.

Told at length on the page *REPORT.md*.

<a id="where-labels-lie-on-other-scrolls"></a>
### 3.13 Where public ink labels lie, scroll by scroll

*22 December 2026 · worked in part · counted: once*

**Question.** By how much do ink labels that were drawn on a finer scan lie beside the ink of the coarse scan?

**What we did.** We worked out the shift from the public shapes and the match of the scans for several scrolls. On PHerc 0139 we also compared pictures of both scans.

**Result.** They lie down and right of the ink by about 10 x (1 - f / c) pixels, f and c being the pixel sizes of the fine and the coarse scan. For PHerc 0500P2 that rule gives 7.63; measured 7.6 and 7.8.

**Limits.** Pictures were compared on PHerc 0139 only; within one piece the shift varies. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *label-shift*.

<a id="label-shift-on-pherc-0841"></a>
### 3.14 Do PHerc 0841's labels lie beside the ink too?

*23 December 2026 · worked in part · counted: twice*

**Question.** Is the public ink map of PHerc 0841, made on a finer scan, shifted against the coarse scan like those of other scrolls?

**What we did.** We fitted the canvases of the two scans on each other, on three pieces. Two readers then looked for the best place of the moved map.

**Result.** Yes: 6.6 pixels down and 7.2 right on all three pieces; the known rule says 7.4. The readers gave no sure word, because one of them missed its control.

**Limits.** The place is known to about five pixels only.

Told at length on the page *label-shift*.

<a id="drawn-labels-beside-the-ink"></a>
### 3.15 Do hand-drawn labels of PHerc 0172 lie on the ink?

*23 December 2026 · worked in part · counted: once*

**Question.** Do public labels that people drew on PHerc 0172 lie on the ink of the scan we read?

**What we did.** On six pieces we moved the drawing to all sides and looked where it fits the ink best.

**Result.** On four yes, within 4.5 pixels. On two the drawing lies 24 and 26 pixels left of the ink; they were left out. On every piece ink is brighter than papyrus, by 2 to 9 grey values.

**Limits.** Why these two lie beside the ink is not known. One scroll.

**For others.** Measure where a label lies on every piece, not once a scroll.

<a id="strokes-drawn-by-a-net"></a>
### 3.16 How many strokes that a net draws are ink?

*22 to 23 December 2026 · worked in part · counted: once*

**Question.** If a net draws the strokes itself, how much of them lies on ink?

**What we did.** On windows of PHerc 0139 we drew strokes from the map of the First Letters winner's net (priyankaranke) alone and held them against public labels from a finer scan. A day before, the strongest marks of Argus V3 (ruiconte) had been held against such labels too.

**Result.** Of the pixels with a known label 57 % [39, 76] lay on ink and 43 % on bare papyrus, although the net had learned most of these windows. For the strongest 5 % of Argus V3's marks it was .64 [.51, .77].

**Limits.** Twelve windows of one scroll in both cases; the labels come from nets as well. Our way of drawing the strokes may be part of it.

**For others.** Don't teach a net with its own strokes as if they were sure ink.

<a id="how-sure-is-a-label-by-strength"></a>
### 3.17 How sure is an ink label, by its strength?

*23 December 2026 · worked in part · counted: once*

**Question.** How often does a second fine ink map of PHerc 0139 show the same mark as the first one?

**What we did.** We sorted the marks of one public ink map by their strength and looked whether another public map, from another scan, shows them too. Chance places were taken off.

**Result.** Of the strongest marks 0.88 [0.85, 0.90] are confirmed, of the next class 0.63 [0.59, 0.66], at a strength of 192 to 208 0.43 [0.39, 0.47], and at 176 to 192 only 0.33 [0.28, 0.37].

**Limits.** Both maps come from nets, so they may share mistakes, and a mark that one map misses can still be ink.

**For others.** Teach and judge with the strongest class of labels, and call the weak ones unknown.

<a id="is-papyrus-beside-a-stroke-bare"></a>
### 3.18 Is papyrus close to a stroke surely bare?

*23 December 2026 · worked in part · counted: once*

**Question.** How often is papyrus beside a labelled stroke called ink by a second ink map?

**What we did.** On PHerc 0814 we asked the Challenge team's second fine map, made from another scan, about papyrus at several distances from our labelled ink.

**Result.** At 16 to 24 px from our ink it marks 9.8 % of the pixels as ink, beyond 80 px 4.8 %. Of our labelled ink itself it confirms only 45.9 %.

**Limits.** One scroll. Both maps come from nets and may err alike.

**For others.** Labels of bare papyrus near a stroke are surer than the ink labels themselves; use them from about 16 px on.

<a id="label-shift-on-every-piece"></a>
### 3.19 Is the label shift the same on every piece?

*23 December 2026 · worked in part · counted: once*

**Question.** Do the ink labels of PHerc 0139 lie beside the ink by the same step on every piece?

**What we did.** For 37 public pieces the step was worked out from the meshes of both scans. As a second check the two public ink maps were laid on each other.

**Result.** Yes, as far as we can tell. The map of the finest scan lies 8.9 px down and 8.7 px right on all 37 pieces, and the two maps agree to 2 px on 34 of them.

**Limits.** On the other pieces the two maps can't tell better than about 4 px.

**For others.** Move labels once, by the step worked out from the meshes, and check it with a second map.

Told at length on the page *label-shift*.

<a id="ruler-for-drawn-labels-is-blind"></a>
### 3.20 A ruler for drawn labels that can't tell

*24 December 2026 · not shown · counted: once*

**Question.** Can the brightness of the papyrus show how far a hand-drawn label lies beside the ink?

**What we did.** On five pieces of PHerc 0172 and 0009B a program moved the drawing by up to 30 pixels and looked where the papyrus under it is brightest. A planted shift of 12 down and 8 left had to be found first.

**Result.** The planted shift was found on all five, the real place on none. A shift of 10 px or so is not excluded.

**Limits.** Few drawn zones on each piece. This says nothing against the drawings.

**For others.** A ruler that finds a planted shift can still be blind to the real one.
