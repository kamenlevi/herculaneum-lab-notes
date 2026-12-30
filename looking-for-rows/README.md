# Looking for rows of writing on 401 cm² of PHerc 0211

**We read 186 more sheets of PHerc 0211, 401 cm² of open papyrus. We saw no new writing on them.**

**Since 27 December there is much more to look at than what we read.** Forrest's public unrolling lays PHerc 0211 below the reserved third as one strip, with [ink maps by three public readers](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc0211/segments/max-unroll-20261227-vctomo/ink/reader-v3-v4-studio/). Its maker writes that two stretches hold marks that look like writing, and that this is not checked. Our "not shown" speaks only of our own sheets and our own way of reading. It says nothing against those maps.
We have not checked what it shows on these 186 sheets.

![The two counts](figures/look500.png)

*Left: do rows of dark marks keep the scribe's line distance? The bar would have to lie wholly to the right of 0. Right: how much six blind AI judges
found that a square looks like letters, from 0 to 10, in its best way round.*

This page is here for its three mistakes. Each of them would have given us a false find.

## What we did

- **The sheets.** 260 sheets, chosen by their shape alone: two lines of writing had to have room. When the time we had set was over, 186 of them were
  read: 400.9 cm² of open papyrus, front side, on scans of 9.4 µm. The count is on 183 of them, 391.5 cm²; the other three carry known writing. Six small
  sheets of the list (7.1 cm²) had been read once before.
- **The reader.** The First Letters winner's net (priyankaranke), on a Mac's [Neural Engine](../neural-engine).
- **The rules** were written down before a map existed: the program that looks for rows, the number it has to reach, the judges' question, and that it
  ends if nothing beats bare papyrus.

## What came out

| question | result | the word by our own rule |
|---|---|---|
| Do rows of dark marks stand at this scribe's line distance more often than at .8 and 1.25 times that distance? | +.1 [-2.6, +2.5] windows of 100,000; against the same maps with the marks moved up and down at random -.2 [-2.9, +2.1] | not shown |
| Do six blind judges see that the strongest 20 places have a right way up, as letters do? | the judges didn't see it on the *known* writing either: .77 spreads, two were needed | the look doesn't count |
| Do these places look like letters at all? (asked after the count, so without a word) | 3.7 of 10; turned backs, where nobody can have written, 4.0; known writing 5.2; empty papyrus 3.5 | none |

Both counts were made twice, by separate programs.

One of the 20 places got a mark above the bar we had set for a single place (7.2, bar 6.4). By our rule that is no find: the look doesn't count, only 1 of the 14 known
squares got over that bar, and a turned back got 7.3 upside down.

## Three mistakes that would have given a false find

**1. A peak at the right line distance can come from the method.** On older maps of the same scroll, rows stood at the scribe's own distance far more
often than at others: +10.1 [+3.0, +17.2] windows in 500 cm² (another unit than in the table above). We checked the scanner's bands and the squares in which the net reads, and neither explained it. Then we moved
every mark up or down by up to 120 px, so that no line distance could be left. The peak was still there, a third as high. What remained was 1.23 times
as many rows as in the moved maps, with a range of .96 to 1.63: not shown. **Always run your row finder on the same map with the lines destroyed.**

**2. Judges who agree with each other can still fail the scale.** Our six judges agreed well (r = .78). But they told up from down, not left from right:
three of the 14 known squares got higher marks mirrored than the right way round. Some of these squares were no good scale, for nobody has read a letter
there; that was our own fault. We only know all this because known writing lay unmarked in the same pile. **Put known writing into
every pile, and throw the look away if it isn't recognised.** We did.

**3. Two nets that agree are no second witness.** On known writing our own net and the winner's saw the same strokes, and we first wrote that this
is what writing does. It isn't. The likeness of the two maps was .58 on known writing, .54 on the new places, .65 on turned backs and .58 on bare papyrus. Two
nets share cracks and fibres as well.

## What it doesn't show

- **Not that these sheets are blank.** Our way may miss writing, and the public maps named at the top cover far more. The judges' sum could only speak if nearly all 20 places were writing. Two or three written places would have
  gone unseen, and we said so before the count.
- The other 74 sheets were not read. We had said that we stop if nothing beats bare papyrus.
- One reader, one way of laying the sheets. A sheet that lies a little too deep or too shallow shows no ink.

## Data and credits

Scans and surface maps: Vesuvius Challenge open data (CC BY-NC 4.0). The net: priyankaranke,
[vesuvius-studio-multiscroll-cpt](https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt). No map, no place and no picture of these sheets is
published here. Programs, tests and text were written by AI models (Claude) under a person's direction; the judges were AI models too.
