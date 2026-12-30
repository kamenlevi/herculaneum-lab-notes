# Teaching our own ink reader: what we tried, and what each change was worth

**Labels laid on the ink, papyrus of a second scroll and holes left out of the averages each helped a small reader by two to three pairs in a hundred; two hundred
times the weights made it worse, and the best reader we built stayed behind the First Letters winner's.**

![Twelve changes to a small reader and what each was worth](figures/changes.png)

*Twelve changes to one small reader, all asked on PHerc 0814. Dot: the gain against no change. Line: its 95 % range (for the labels 98 %, for the weights 97.5 %).*

**The number on this page.** Take an ink pixel and a bare pixel of the same window. How often does the ink get the higher answer? .5 is guessing, 1 is
perfect, and +.01 is one more pair in a hundred. Square brackets and ± are ranges. Between 7 and 23 December 2026 we built two families of ink readers, Atra
and Lector, and changed many things about how such a net is taught. If you teach one yourself, start with the first table and skip the second. Lessons
with *made* ink have [their own repository](https://github.com/kamenlevi/synthetic-ink).

## What we found

All of it with the small reader: half a million weights, taught from nothing.

| what holds | its limit |
|---|---|
| **Put the labels on the ink first.** Moved 9 px up and left: .683 to .703, +.020 [+.006, +.034] ([lab notes](../REPORT.md), lesson 7). | Three starts, counted three times. For faint letters alone it isn't settled. |
| **Add a second scroll.** A block of Paris 4, about 15,000 letters and their bare papyrus, beside 238 letters: .641 to .672, +.032 [+.010, +.053]. | Three starts, counted twice. Letters or bare papyrus, we can't say which. If every piece counts alike: +.028 [-.016, +.071], not shown. |
| **Leave holes out of the net's averages.** Same weights, but its means and spreads are taken over papyrus only: .688 to .714, +.026 [+.001, +.051]. | Three starts, counted twice. Only just clear of 0. |
| **Average three starts** (trainings that differ only in their random beginning): .717 to .737, +.020 [+.017, +.023]. | Counted twice. Readers of different kinds averaged: -.009 [-.019, +.001], no gain. |
| **Average eight turned and mirrored views:** +.017 ± .014 (lesson 9). | Counted twice. Plain blurring alone already gives +.008. |
| **Don't teach a new scroll with its bare papyrus alone.** After such lessons at one place: .714 to .676, -.039 [-.063, -.014]. | Two starts, counted once, and compared only after the numbers were known. |

## How it was tested

- **The places.** 57 windows at 39 places of PHerc 0814; the "one place" rows of the chart were asked on 28 places. The small reader had learned three other
  windows of this scroll. All places had been used before: they help to choose a recipe and prove nothing about a new scroll.
- **"Ink"** is what networks of the Challenge team drew on finer scans, not what a person saw.
- **Rules first.** For the labels, the second scroll, the holes, the weights and the one place, question and bar were written down before any number was seen.
  "Counted twice" means that a second program got the same sums, not that the experiment was repeated.
- **Luck.** Three starts see a true gain of +.03 here in only 38 to 43 of 100 tries. So "not shown" is not "no use".

## What did not work

**More weights, more of the same, one place of the new scroll** (the small reader, the same test)

| change | gain | what to know |
|---|---|---|
| 107 million weights instead of half a million, the same 2,216 letters | .669 to .637, -.032 [-.055, -.009] | Worse. Three starts, counted twice. Holes may trouble the large net more. Says nothing about size with many more letters |
| 789 letters instead of 238, from the same papyrus | +.005 [-.040, +.049] | Not shown, a side count |
| 1,427 letters of Paris 4 beside those 789 | +.042 [-.006, +.089] | Not shown, a side count. It points the same way as the second scroll above |
| lessons at one place of PHerc 0814, about one line of writing, with its true letters | -.015 [-.040, +.009] | Not shown. Two starts, counted once |
| the same place, with Argus V3's marks taken for letters | -.003 [-.024, +.019] | Not shown. Two starts, counted once |

**Argus V3 taught further, and large nets from nothing.** Another measure: the share of ink pixels found when 5 % of the bare ones are marked, so 5 % is
guessing. The rows have different windows, compare only inside a row. Each was read once.

| change | learned from PHerc | ink found, and Argus V3 beside it |
|---|---|---|
| Argus V3 taught further, 6,000 steps | 0139, 0814, 0500P2 | 44.4 %, before the lessons 45.0 % |
| the same, 2,000 steps at half the rate | 0139, 0814 | 36.7 %, Argus V3 37.9 %: -1.2 points [-7.9, +5.1] |
| a part on top of Argus V3 that sees about 1,000 px | 0139, 0814 | -2.0 points [-4.95, +.29] against Argus V3 alone |
| a net of some 100 million weights, from nothing | 0139, 0814, 0500P2 | 13.2 %, Argus V3 45 % |
| the same, after lessons without labels on PHerc 0211's papyrus | 0139, 0814, 0500P2 | 14.0 %: nothing shown, 3 points more were asked for |
| the same, rewarded for whole letters | 0139, 0814, 0500P2 | 5.3 % |
| a net that reads the volume without sheets | 0139, 0814 | 8.5 %, Argus V3 52.3 % |

The first two rows and the three large nets learned with labels beside the ink; the large nets had 2.1 of 6.7 planned hours. So: "not this way", not "never".

**Smaller tries, counted once or twice**

- **A wider view.** Atra v10 learns from crops of 256 px, Lector sees 65 px to each side. With everything beyond 80 px replaced by bare papyrus Atra v10 lost
  nothing we could show: +.001 ± .033 on 18 pieces of PHerc 0009B, -.013 ± .046 on 12 places of PHerc 0343P.
- **The net's own averages.** Taken from the lessons instead of the scroll being read, they cost Atra v10 .127 ± .072 on PHerc 0009B.
- **Depth.** Moving every spot to its sheet's own depth cost Argus V3 ink: -9.9 points [-19.4, -2.8]. And a sheet laid wrong costs more than any change here
  brings: .92 of the reading is left at 2 voxels off, .78 at 4, .43 at 8 (a small reader, windows of PHerc 0139 it had learned).
- **No gain either:** straightening public sheets, and a second stage that looks for letters (lab notes, lesson 9). **Never measured alone:** the loss, the
  step rule (Muon against AdamW: the lesson's own loss .782 against .787, no gain shown), labels weighed by their certainty.

## The versions

| version | began from | learned from | what came out, and why it ended |
|---|---|---|---|
| **Atra v1**, 7 December | Reader V3 | PHerc 0211, with that reader's own answers as labels | tried, nothing shown |
| **Atra v2 to v4**, 7 to 8 December | Argus V3 | PHerc 0211, with the answers both readers share; as "not ink" also reversed layers (v2), air, shuffled layers and noise (v3), more bare papyrus (v4) | tried, nothing shown |
| **Atra v6 and v7**, 8 to 11 December | Argus V3 | PHerc 0841, 0139, 0814, 0500P2 with public ink labels; after them (v6) or beside them (v7) PHerc 0211, bare papyrus and public readers' answers | tried, nothing shown |
| **Atra v8**, 14 to 15 December, six forms | Argus V3, nothing, or our own lessons without labels | PHerc 0139, 0814, 0500P2; two forms first PHerc 0211 without labels; one form also made ink on PHerc 0211's papyrus | no gain, see the table above; the form with made ink came back void |
| **Small reader**, 22 December | nothing | PHerc 0139, Paris 4, three windows of 0814, bare papyrus of 0500P2 | the yardstick of the first two tables; the variants there, the large net too, learned from the same scrolls or fewer |
| **Atra v9**, 22 December, Argus V3's layout, 34.5 million weights | nothing | PHerc 0139, Paris 4 | stopped for Lector after 1,050 of 18,000 steps, never checked |
| **Atra v10**, 22 to 23 December, the same layout | nothing | PHerc 0139, Paris 4 | quick check .762 at step 25,500, .770 at 40,000. A third part, with PHerc 0009B, broke off and isn't used |
| **Lector, first form**, 22 December, our own layout, 5.4 million weights | nothing | PHerc 0139, Paris 4, partly on papyrus damaged by program | next to nothing learned in 1,201 steps: loss .870, and .874 is knowing nothing |
| **Lector**, 22 to 23 December, mended | nothing | PHerc 0139, Paris 4, partly on damaged papyrus, then also 0500P2, from step 12,902 on 0009B, later 0172 and 0841; made ink too: real strokes of 0139, 0500P2 and Paris 4, moved or joined anew | quick check .720 at step 8,001, .728 at 12,902, .746 at 19,450; no further rise shown. Stopped at step 64,629, when the card was needed elsewhere |
| **Lector on free cards**, 22 to 23 December, the same net | nothing | PHerc 0139, Paris 4, real ink only | quick check .735 at step 5,500, .763 at 21,600. The next lessons were too large for the machine |

- **Quick check:** 51 places of PHerc 0343P and 0814, about .03 either way, each number counted twice; the same places again and again, to choose versions, one start each, so on the kind side.
- **What came with the start.** Argus V3 had learned PHerc 0139, 0814, 0500P2, 0009B, 0343P, 0172, 1667 and Paris 4 from its maker, Reader V3 the first six.
- **More lessons on PHerc 0211:** a copy of Lector (ink of PHerc 0139, 0009B and Paris 4 laid on its papyrus) and a part in front of Argus V3 (no labels; beside
  it PHerc 0139 and 0814). Tried, nothing shown.
- **Never ran:** Atra v5, v11, v12, a wider Lector. Nets grown from the winner's net aren't told here; one has [its own card](https://github.com/kamenlevi/synthetic-ink/blob/main/docs/MODEL_K128.md).

## Mistakes in the training data

| mistake | its size | what to do instead |
|---|---|---|
| Papyrus that nobody had read was taught as bare (lab notes, lesson 6) | 33 % of the bare places in one set of PHerc 0139, 42 % in another. A second public map marks 10 to 25 % of the open pixels there as ink. What it cost isn't known | a third class, "not known" |
| Labels beside the ink (lesson 7) | 9 px; a pen stroke is about 24 px wide | move them once, when the data are packed |
| Crop turned first, label moved afterwards | right in 2 of 8 views, 17 px off in 4, 24 px off in 2 | move first, then turn |
| Letters always in the middle of the window | the place alone told real ink from bare papyrus at .73 and .72 | draw windows until the place alone tells .55 at most |
| A few letters filled the lessons | 17,298 letters on the list were worth 307 used equally often; 67 faint ones came back about 1,030 times each | count first: 1 / sum of p², with p a letter's share |
| Pieces counted as letters | "213 clear letters" were 213 cuts of 114 marks from 21 places | draw errors by place, never by letter |
| Nothing bare beside the strokes | of all "not ink" pixels 8 % lay 12 to 30 px from ink, none nearer than 12 px | mark bare papyrus there; what that brings was never measured |
| Two scrolls of another kind of scan listed in PHerc 0139's group | its own share fell from about 60 to 31 % of the letters | print the shares by scroll before every lesson |
| "New" windows that weren't new | all 34 windows of one table stood in the reader's own lessons; 17 of 28 windows "not on Argus V3's list" shared papyrus with pieces on it | compare the sheets in space, not by name, before you call a window new |

## Beside the public readers

In the one comparison planned beforehand the First Letters winner's net was ahead of the best of ours. It was made on scrolls we keep aside for a test, so we give no numbers.

**Argus V3** ranked .780 of the pairs right on the 28 places of PHerc 0814, our small reader .714 (two starts). It had learned some of these pieces, so that
isn't fair to ours. But it also stood above every version of ours on the quick check's places of that scroll, and no further lesson of ours made it better.

## What it doesn't show

- Nothing about writing on PHerc 0211, and nothing about scrolls that aren't named here.
- The first two tables rest on one small net and one scroll. Nobody else has repeated any of this.
- A reader that scores well agrees with the networks that drew the labels. Whether it sees more ink than they did wasn't measured.
- Part of Paris 4 was closed for a later test, and some of our tests touched it by mistake. Several pieces of PHerc 0500P2 show the same papyrus, so a place
  kept back there was not surely unseen.

## Data and credits

Scans, sheets and public ink labels: [Vesuvius Challenge open data](https://scrollprize.org/data), CC BY-NC 4.0. Other people's work, with their own licences:
Argus V3 by ruiconte ([ink-swarm](https://github.com/ruiconte/ink-swarm), MIT), Reader V3 by Domenico Russo ([reader-v3](https://huggingface.co/domenicor046/reader-v3), MIT),
the First Letters winner's net by priyankaranke ([vesuvius-studio-multiscroll-cpt](https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt), weights CC BY-NC 4.0).
The label shift was first published by evilaliv3 ([villa issue 2243](https://github.com/ScrollPrize/villa/issues/2243)). The weights of Atra and Lector are not published.
Programs, tests and text were written by AI models (Claude) under a person's direction.
