# How much of the ink does a strong ink reader really see?

**At the scan type of the Grand Prize scrolls, a strong public reader marks about 40 % of the ink that a finer scan shows on two scrolls it learned
from, and roughly 64 % on one that its maker's card says was not used; it misses mostly the faint ink, and nothing we tried with it, on these windows,
got clearly more out of it.**

![Share of the pixels that Argus V3 marks, by the strength of the ink](figures/ink_by_strength.png)

*PHerc 0139 and 0814, all pixels of 94 windows together. The stronger the ink in the map of the finer scan, the more of it the reader marks.*

This page is for people who use or build ink readers for scans with 9.4 µm voxels. It gives you a yardstick for another reader, it says which ink
is worth working on, and it lists ideas that brought us little or nothing. The reader is [Argus V3](https://github.com/ruiconte/ink-swarm), a strong
public reader by ruiconte.

Three terms first:

- **Ink** is here what another network marks on a finer scan of the same papyrus. We call that map the truth, but no person read it.
- **Ink area** is the share of this ink that the reader marks when its threshold lets 5 % of the bare papyrus through as false marks.
- **Pieces** are letter-sized pieces of ink, cut by a grid of 1.8 mm. They aren't letters. A piece counts as seen when at least 70 % of the middle line of
  its strokes is marked.

## What we found

| what holds | its limit |
|---|---|
| **A scroll that was not used to teach it, by its maker's card** (PHerc 0841): 63.6 % of the ink [54, 69], on 35 windows. | Rough. It was read once, on a Mac's graphics chip, which sometimes spoils answers (lesson 8 of our [report](../REPORT.md)). The three strips of this scroll show the same papyrus, so the range is too narrow. Two of the reader's teaching sets have no public list. |
| **Two scrolls it learned from:** 39.6 % of the ink [34, 45]. PHerc 0139 has 42.8 %, PHerc 0814 has 29.2 %. In 50 very inky windows it is 46.8 % [41, 52]. | The reader has learned both scrolls, so this is the kind side. It does not mean that it reads unknown scrolls better: the papyrus, the finer map and the choice of windows all differ from the row above. |
| **It misses the faint ink.** It marks 61 % of the strongest ink, then 40, 32 and 28 % as the ink gets fainter. | "Strong" means that the finer map has a high value there. Nobody measured how much ink it is. |
| **Pieces are seen whole or missed whole.** Of 111 pieces, 42 (38 %) have less than a tenth of their strokes marked and 47 (42 %) have eight tenths or more. Only 11 (10 %) are half-read, with four to seven tenths. The other 11 lie between these groups. | Eight strips of three scrolls, and the reader has learned all three scrolls. |
| **52 of the 111 pieces count as seen (47 %):** 30 of 38 in strong ink, 16 of 37 in middle ink, 6 of 36 in faint ink. | If whole strips are drawn again, the share runs from 26 to 64 %. With twice as many false marks it is 57 %. |
| **Missed does not mean no trace.** On 27 of 39 missed pieces the reader's answer is higher along the true strokes than along the same strokes moved onto bare papyrus. Guessing gives half. | A weak sign, and we formed this group after the first look. For missed pieces in faint ink it is 15 of 25, which may be luck. |

![How completely letter-sized pieces of ink are seen, for faint, middle and strong ink](figures/pieces_whole_or_missed.png)

*The 111 pieces in three groups of about the same size, by the strength of their ink in the finer map.*

So lessons that only mend half-read pieces could lift about one piece in ten. The larger gap is what is missed whole, and 26 of these 42 pieces are
in faint ink.

## How it was tested

- **Scans:** 9.362 µm voxels, 113 keV, 1.2 m propagation distance. **Finer maps** of the same papyrus from scans at 1.129 µm (PHerc 0139 and 0814), 2.215 µm (PHerc 0500P2)
  and 2.4 µm (PHerc 0841). A value of 128 or more, out of 255, counts as ink. 64 or less counts as bare, if every higher value is at least 8 pixels away.
- **Ink area:** the mean of 94 windows of 1,024 x 1,024 pixels from 49 strips of papyrus, drawn by lot where at least 0.5 % of the pixels are ink.
  The inkiest windows of each strip, up to six, were left out here.
- **Pieces:** 47 windows from 8 strips of PHerc 0139, 0500P2 and 0814, also drawn by lot; 33 of them hold a piece large enough to count. A mark counts
  if it lies within 2 pixels of the middle line.
- **Guessing** shows 5 % of the ink, by the way the threshold is set. For the pieces we pushed all marks aside by a fixed step (10 of 111 "seen") and
  turned the reader's map by half a turn (1 of 111).
- **Ranges** in brackets hold 95 % of the results when whole strips are drawn again with replacement.
- **Counted twice from the same stored answers:** a second, separate program added up the single windows and pieces again. It did not run the reader
  again. Counted once: PHerc 0841, ideas 3 to 5 below, the one small gain, the range 26 to 64 %, the two ways of guessing at pieces, and the effect
  of moving the maps.

## What did not work

All of this holds with this reader, on these windows.

**Other depths and new output layers,** on the same 111 pieces. Before: 52 seen, 42 missed whole. "Points" are percentage points of pieces seen.

| what we tried | what it brought |
|---|---|
| read the whole sheet at another depth, up to 6 layers away | -3.6 points [-7.2, -0.8]. Of the 42 missed pieces 1 came back |
| a depth of its own for every tile of 0.6 mm, picked from the scan | -9.9 points [-19.4, -2.8]. None came back, 5 seen pieces were lost |
| the best depth for every tile, picked with the help of the truth | -0.9 points. None came back |
| tilt the sheet by 3 layers, in four directions | -5.4 to +1.8 points |
| four new output layers on its inner features, taught on half of the strips and tested on the other half | the best: +0.9 points [-6.3, +6.0]. Two with extra lessons on misleading bare spots won 6 and 5 of the 42 missed pieces, but lost 31 and 29 of the 52 seen ones |

Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**Seven ideas from other fields,** on the 94 windows if nothing else is said. The bar was set beforehand: .60 for telling ink pixels from bare ones (.50 is
guessing, Argus V3 has .80), or 5 points more ink together with Argus V3. No idea reached it; the best one alone came to .59.

| idea | ink area alone | best version together with Argus V3, in points |
|---|---|---|
| 1. hand-built detectors of brightness and texture at several scales | 7 to 9 % | -3.1 [-4.5, -1.8] |
| 2. height of the sheet's surface, finer than a voxel | 7.8 % | -2.6 [-3.6, -1.7] |
| 3. other settings of the phase filter behind the scan (35 windows) | 6 to 12 % | not tested |
| 4. sharpening the scan (88 windows) | 5.5 to 6.3 % | not tested |
| 5. mixtures of these | | every one lowered it |
| 6. a rule of what writing looks like, laid over its map | | -0.2 [-0.5, +0.2] |
| 7. its map mixed with the maps of three other readers | | -0.7 [-2.1, +0.5] |

**One small gain:** when the layers were cut anew from the scan in full precision, a simple rule showed 2.7 points more ink [+0.2, +5.6]
(35 windows). It lies below the bar, and we did not try it with a strong reader.

**Brightness:** a single pixel's brightness tells next to nothing (.52, guessing is .50). By a later count of ours ink is 2 to 5 greys brighter
([synthetic-ink](https://github.com/kamenlevi/synthetic-ink)).

## What it doesn't show

- **Not the limit of the scan.** We measured one reader and ran it in our own way. A better reader, or a better use of this one, may show more.
- **Not that a silent place is bare.** Even on scrolls it learned from, the reader misses six tenths of the ink that the finer map shows.
- **Not how many letters a person could read.** A cell of the grid can hold part of a letter, or parts of two, and nobody read them.
- **The truth can be wrong,** because it is a network's map. Where it errs, our count errs.
- **The threshold needed the truth:** we knew which papyrus was bare. On a new scroll nobody knows that.
- **The finer maps lie 7 to 9 pixels beside the ink.** We moved the reader's maps by 8 pixels to fit them. This matters little: without the move the ink
  area in the 47 windows is 43.3 % instead of 44.4 %.

## Use the yardstick

[`ink_yardstick.py`](programs/ink_yardstick.py) holds any ink map against a finer one in the same way. `python ink_yardstick.py --example` runs it on made-up windows, without any
data. It is the readable form of [`score_public.py`](programs/score_public.py), the scorer behind the counts of pieces. On six made-up windows both gave exactly the same numbers.

## Data and credits

- **Argus V3** is by ruiconte ([code](https://github.com/ruiconte/ink-swarm), MIT). It is not shipped here.
- **Scans, sheets and the finer ink maps** of PHerc 0139, 0500P2, 0814 and 0841: [Vesuvius Challenge open data](https://scrollprize.org/data); EduceLab,
  University of Kentucky, and partners, CC BY-NC 4.0. None of it is shipped here. The numbers and pictures come from these data, so the same licence holds.
- Our programs: MIT.
- AI models (Claude) wrote the programs, ran the tests and drafted this text, under a person's direction.
