# 8. The scan itself

31 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 8.1 | [Is there always a gap between touching sheets?](#no-gap-where-sheets-press) | Often not: 42 % of the tight contacts show no dip. | did not work | once |
| 8.2 | [Would sharpening an ordinary scan help part sheets?](#would-a-sharper-scan-part-sheets) | Little. In the tightest third of 287,642 contact pairs the ordinary scan already showed the dip for 71.4 %, the sharp one for 76.3 %. | did not work | once |
| 8.3 | [How even is the space between sheets?](#how-even-is-the-spacing) | A lot. In pressed places the median is 13.9 voxels with a spread of 0.48, in open places 23.6 with 0.42. | worked in part | once |
| 8.4 | [Missing pieces of a scan that read as air](#missing-pieces-that-read-as-air) | With all pieces present 49 of 51 cuts came out different. | test was faulty | once |
| 8.5 | [Seeing the two layers inside a sheet](#the-two-layers-inside-a-sheet) | Yes, on average: a change of +0.351 with an error of 0.011, in all 9 slabs. | worked in part | once |
| 8.6 | [Does one layer of papyrus always weigh the same?](#does-one-layer-always-weigh-the-same) | No. Single layers scatter by 0.48 of their mean, places along one sheet by 0.45. Below 0.12 is needed to tell one from two. | did not work | once |
| 8.7 | [How close can two layers lie and be told apart?](#how-sharp-is-the-scan) | The blur is at most 1.63 voxels wide. The noise of air is 3.25 grey levels a voxel. The closest pairs that stand out (the lowest twentieth) lie 5.53 voxels apart, the middle pair 10.2. | worked in part | first look |
| 8.8 | [Is there a finer scan of PHerc 0211?](#is-there-a-finer-scan) | Yes, by the volume's own notes: the 9.362 µm volume is a two-fold average of a scan at 4.681 µm. We found no finer version on the public servers. | worked in part | first look |
| 8.9 | [Is the weight of a turn steadier than its width?](#weigh-a-turn-or-measure-it) ◊ | No. Three turns out the weight placed 48 % within half a turn, plain distance 54 %. | did not work | once |
| 8.10 | [How much of the roll is loose, detached or gone](#loose-and-missing-papyrus) | Loose pieces make up 0.08 % of the sheet surface, and everything outside the body together 0.52 %. The notches in the outline come to 0.2-0.3 %. If the whole air gap to the container had once been papyrus, it would be 4.8 % at most. | worked in part | once |
| 8.11 | [What lies in the gaps of the surface map?](#what-lies-in-the-gaps) | The first way was thrown out: noise without any sheets passed it as often as papyrus (0.836 against 0.839). By the second, the gaps in the outer turns are to 46-63 % papyrus with layers that the map skipped, to 21-36 % dense papyrus without clear layers, and to 13-20 % mostly air. | worked in part | first look |
| 8.12 | [Withdrawn: missed layers in the dark gaps](#do-dark-gaps-hide-a-layer) | The control ended it: between true neighbours the scan shows such a peak about every 13 voxels too, and the gaps hold only 0.65 of that rate, further out 0.34. The first claim, that 92 % of the nearer gaps hide a missed layer, was taken back. | test was faulty | withdrawn |
| 8.13 | [Does the flattened roll turn along its height?](#does-the-roll-turn-along-its-height) | In the middle part the direction changes by only -4 to +6 degrees. In the lower part the shape is turned by about 144 to 152 degrees. In the upper part it jumps by about 170 degrees from one slab to the next; we couldn't tell a real twist from a mix-up of the two folds. | worked in part | first look |
| 8.14 | [Finding the centre of the roll by program](#find-the-centre-by-program) | Two ways worked in part. The balance of sheet counts accepts the trusted line on 96.1 % of planes and refuses a shift of 300 voxels on 81.6-100 %, but it also refused a clear round core elsewhere. Following the material from both ends stayed within 47 voxels on 6 of 6 stretches; from one end only it drifts by about 125. | worked in part | first look |
| 8.15 | [Two cores side by side, and a jump between them](#two-cores-side-by-side) | The papyrus is not broken there. Two whorl-like cores run side by side through the whole stretch, about 2,000 voxels apart, and the marks change from one to the other. In this upper part we could keep the line only in two short stretches, where it lies on one closed core. | worked in part | once |
| 8.16 | [Does the public fibre net see fibres in PHerc 0211?](#fibre-net-on-0211) | It seems so. At 52 % of 1.37 million surface points it reports a fibre close by, and 81 % of those directions lie in the plane of the sheet, as fibres must. | worked in part | first look |
| 8.17 | [Made-up pressed layers did not trouble the tracer](#made-up-pressed-layers) | Not in a useful way: the tracer gave 2,296 and 2,318 pieces, and 2,338 without the change. In the real pressed band the number of pieces roughly doubles. There the papyrus is crumpled, not only close together. | did not work | once |
| 8.18 | [Why the chains of pieces break in one band](#why-chains-break-in-one-band) | Three tries left 3, 0 and 3 chains. The likely cause is the papyrus: a band in which layers are pressed together. Link purity falls from 0.94-0.95 to 0.80-0.87 there and rises again above it. | worked in part | once |
| 8.19 | [Does the scan show gaps the map does not?](#is-there-a-gap-between-fused-sheets) | Two peaks showed in 0.57 to 0.67 of the thick places, and in 0.10 to 0.14 of the thin ones, so about half can be told apart. After slight smoothing only 0.13 to 0.24 showed them. | worked in part | first look |
| 8.20 | [Is the dark end of the public volume cut off?](#is-the-dark-end-cut-off) | Nothing is cut off at the dark end: air lies around 50 and papyrus around 139. A turn in a pressed place weighs about as much as a free one, 958 against 934. | worked in part | once |
| 8.21 | [Finer voxels or a shorter distance to the detector?](#finer-voxels-or-shorter-distance) | Finer voxels at the same distance separated 7.6 % of the places, against 15 points asked. The scan from a short distance separated 60.0 %, but that part did not count by our own rule, because our stand-in for the coarse scan was already too sharp. | did not work | once |
| 8.22 | [Is it the coarse scan or real contact?](#coarse-scan-or-real-contact) ◊ | At a distance of 7-8.5 pixels the count skipped a turn in 50 % of the steps between truly pressed layers, but only in 24 % between coarsened ones. So most of the failure comes from contact and not from the pixel size. | worked in part | once |
| 8.23 | [Undoing the smoothing of the reconstruction](#undo-the-smoothing-of-the-scan) | It split 60.3 % of the places with two layers but also 35.2 % of the places with one, a gain just short of what we had asked for. | did not work | once |
| 8.24 | [How loosely are the thirteen prize scrolls packed?](#how-loosely-are-thirteen-scrolls-packed) | PHerc 0826 came first, with the most air (.49) and the fewest layers that run together (.46). Behind it neighbours can't be told apart. | worked in part | twice |
| 8.25 | [Layers that seem to touch mostly don't](#layers-that-seem-to-touch) | The closer scan shows a gap in .66 of such pairs on PHerc 0814 and in .64 on PHerc 0139. But most of these pairs are the two halves of one sheet, so the shares say nothing about sheets that touch. | test was faulty | twice |
| 8.26 | [Which simple measure tells how tightly layers lie?](#which-measure-tells-real-touching) | The share of air: rank correlation -.47 [-.77, +.02] on PHerc 0814 and -.81 [-.93, -.56] on PHerc 0139; no connection would be 0. But most of these pairs are the two halves of one sheet, so this is no test of touching sheets. | test was faulty | twice |
| 8.27 | [How far apart neighbouring sheets lie](#distance-between-sheets) | Middle values: 13 to 18 voxels on PHerc 0211, 10.7 to 13.4 on PHerc 0139, 18.8 to 20.0 on PHerc 0814. One voxel is 9.36 µm. | worked in part | once |
| 8.28 | [Are layers clearer in the recalculated scans?](#are-layers-clearer-in-the-recalculated-scans) | No difference shown. On PHerc 0358 12 of 100 places have no clear layers in the old scan and 12 in the new one, on PHerc 0211 33 and 33 of 88. PHerc 0009B, 0191 and 0813 say the same. | not shown | once |
| 8.29 | [Can separate layers be seen at all?](#can-layers-be-seen-at-all) | On PHerc 0139, where ink readers do well, they can be seen everywhere. On the other scrolls they are often fused, crumpled, or finer than the scan can part. | worked in part | twice |
| 8.30 | [Which end of a roll is up, by its winding](#which-end-is-up-by-the-winding) | On drawn rolls with little damage it was right 8 times of 8, with more damage 6 times, and silent the other 2. On PHerc 0813 not one of 1,500 walkers got round. | did not work | once |
| 8.31 | [Which side of a sheet faces the middle?](#which-side-faces-the-middle) | It was right at 21 of 21 practice places of PHerc 0139 and 0211. On PHerc 1545 the published sheet contradicts it at some 4 of 50 places. | worked in part | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="no-gap-where-sheets-press"></a>
### 8.1 Is there always a gap between touching sheets?

*22 November 2026 · did not work · counted: once*

**Question.** In the sharpest scan, can a gap be seen between two sheets that press on each other?

**What we did.** We took tight contacts from hand tracing in the hardest part of a sharp scan and looked for a dip in density between the two sheets.

**Result.** Often not: 42 % of the tight contacts show no dip.

**Limits.** The hardest part of one scan.

**For others.** A gap can't be the only sign that one sheet ends and the next begins.

<a id="would-a-sharper-scan-part-sheets"></a>
### 8.2 Would sharpening an ordinary scan help part sheets?

*22 November 2026 · did not work · counted: once*

**Question.** How much could a net win that turns an ordinary scan into a sharp one?

**What we did.** On PHerc 0139 both scans exist. For hand-traced contacts we asked in which of them a dip between the sheets can be seen.

**Result.** Little. In the tightest third of 287,642 contact pairs the ordinary scan already showed the dip for 71.4 %, the sharp one for 76.3 %.

**Limits.** A bound from one scroll. No such net was built.

**For others.** Measure the most an idea can bring before you build it.

<a id="how-even-is-the-spacing"></a>
### 8.3 How even is the space between sheets?

*25 November 2026 · worked in part · counted: once*

**Question.** How much does the distance between neighbouring sheets vary?

**What we did.** We measured it between known sheets, in pressed places and in open ones.

**Result.** A lot. In pressed places the median is 13.9 voxels with a spread of 0.48, in open places 23.6 with 0.42.

**Limits.** Measured against one published sheet of PHerc 0343.

**For others.** Any rule that counts on even spacing will fail in pressed places.

<a id="missing-pieces-that-read-as-air"></a>
### 8.4 Missing pieces of a scan that read as air

*27 November 2026 · test was faulty · counted: once*

**Question.** Why did the same cut come out differently on two days?

**What we did.** Near the borders of a slab the program needs pieces of the scan that belong to the neighbours. If they had not been loaded, they read as empty air, without a warning.

**Result.** With all pieces present 49 of 51 cuts came out different.

**Limits.** One slab was checked.

**For others.** Make a missing piece stop the program; don't let it read as air.

<a id="the-two-layers-inside-a-sheet"></a>
### 8.5 Seeing the two layers inside a sheet

*28 November 2026 · worked in part · counted: once*

**Question.** Can the two crossing fibre layers of one sheet be seen in the ordinary scan of PHerc 0211?

**What we did.** We measured how the fibre direction changes through the thickness of sheets in nine slabs.

**Result.** Yes, on average: a change of +0.351 with an error of 0.011, in all 9 slabs.

**Limits.** An average over many places. For a single place, or on leaning sheets, it was too weak to use.

<a id="does-one-layer-always-weigh-the-same"></a>
### 8.6 Does one layer of papyrus always weigh the same?

*29 November 2026 · did not work · counted: once*

**Question.** Is the summed brightness across a single layer steady enough to tell one sheet from two?

**What we did.** In one tall slab we summed the brightness across single, well separated layers with a measured line shape, then compared neighbouring places on one and the same sheet.

**Result.** No. Single layers scatter by 0.48 of their mean, places along one sheet by 0.45. Below 0.12 is needed to tell one from two.

**Limits.** One tall slab of PHerc 0211 at the public voxel size.

**Later.** A later try to weigh whole turns along a ray failed too; it is on the page turn-numbers.

**For others.** Brightness is no scale for sheets in this scan.

<a id="how-sharp-is-the-scan"></a>
### 8.7 How close can two layers lie and be told apart?

*29 November 2026 · worked in part · counted: first look*

**Question.** What blur and noise does the public scan of PHerc 0211 have, and how close can two layers lie and still show as two?

**What we did.** We fitted the outermost edge of the papyrus against air, took the noise from clean air, and measured the distances between layers that stand out clearly.

**Result.** The blur is at most 1.63 voxels wide. The noise of air is 3.25 grey levels a voxel. The closest pairs that stand out (the lowest twentieth) lie 5.53 voxels apart, the middle pair 10.2.

**Limits.** One tall slab. How many pairs stand out depends on the noise level one sets.

**For others.** Sheets that touch lie closer than this and show as one layer.

<a id="is-there-a-finer-scan"></a>
### 8.8 Is there a finer scan of PHerc 0211?

*1 December 2026 · worked in part · counted: first look*

**Question.** Was PHerc 0211 scanned finer than the public 9.362 µm volume?

**What we did.** We read the notes stored with the public volume and the lists of files on the public servers. Nothing was downloaded.

**Result.** Yes, by the volume's own notes: the 9.362 µm volume is a two-fold average of a scan at 4.681 µm. We found no finer version on the public servers.

**Limits.** From file names and notes, as of that day.

**For others.** Read the notes inside a public volume. They can say more than the web page.

<a id="weigh-a-turn-or-measure-it"></a>
### 8.9 Is the weight of a turn steadier than its width?

*2 December 2026 · did not work · counted: once*

**Question.** Loose plies and gaps add no papyrus. So is the summed brightness from turn to turn steadier than the distance?

**What we did.** On rays through known inner turns we compared both: the distance over several turns, and the brightness above air summed over the same way.

**Result.** No. Three turns out the weight placed 48 % within half a turn, plain distance 54 %.

**Limits.** The truth is our own careful turn numbering, inner turns only. The brightness of the public scan is not a calibrated density.

<a id="loose-and-missing-papyrus"></a>
### 8.10 How much of the roll is loose, detached or gone

*3 December 2026 · worked in part · counted: once*

**Question.** How much papyrus of the flattened roll lies loose beside it, and how much is missing from its outline?

**What we did.** On regular planes through the middle part of PHerc 0211 a program separated the container wall, the body of the roll and everything lying outside it. Notches in the outline were filled in to estimate what is gone. Areas are lengths of sheet times height.

**Result.** Loose pieces make up 0.08 % of the sheet surface, and everything outside the body together 0.52 %. The notches in the outline come to 0.2-0.3 %. If the whole air gap to the container had once been papyrus, it would be 4.8 % at most.

**Limits.** Papyrus that both the surface map and the tracer miss can't be seen this way, and only the middle part of the height was measured.

**For others.** Take the container wall out first; in the scan it is as bright as papyrus and would count as an extra sheet.

<a id="what-lies-in-the-gaps"></a>
### 8.11 What lies in the gaps of the surface map?

*3 December 2026 · worked in part · counted: first look*

**Question.** Is there air, crushed papyrus or a missed layer where the surface map shows a wide gap?

**What we did.** In PHerc 0211 we took wide gaps between two layers of the public surface map (surface-m7) and sorted them by the scan. The first way of sorting looked for ripples along the ray. The second asked whether a ripple is a line across many neighbouring rays, as a sheet would be.

**Result.** The first way was thrown out: noise without any sheets passed it as often as papyrus (0.836 against 0.839). By the second, the gaps in the outer turns are to 46-63 % papyrus with layers that the map skipped, to 21-36 % dense papyrus without clear layers, and to 13-20 % mostly air.

**Limits.** Whether a skipped layer is a whole sheet or a fibre layer of the next one can't be told: narrow places without a sheet pass the second way too. It was made after the first had failed.

**For others.** Test a layer finder on noise with the same brightness and the same ripples; one that looks along a single ray can't tell them apart.

<a id="do-dark-gaps-hide-a-layer"></a>
### 8.12 Withdrawn: missed layers in the dark gaps

*3 December 2026 · test was faulty · counted: withdrawn*

**Question.** Does the scan show a layer in the gaps where the surface map shows none?

**What we did.** In PHerc 0211 we took wide gaps between two traced layers in which the public surface map has nothing, and looked for bright peaks in the scan. Then we did the same between layers that surely are neighbours, where nothing can be missing.

**Result.** The control ended it: between true neighbours the scan shows such a peak about every 13 voxels too, and the gaps hold only 0.65 of that rate, further out 0.34. The first claim, that 92 % of the nearer gaps hide a missed layer, was taken back.

**Limits.** It can't say which single gap hides a layer. A small sample from one scroll.

**For others.** Run a finder on places where nothing can be missing before you believe what it finds.

<a id="does-the-roll-turn-along-its-height"></a>
### 8.13 Does the flattened roll turn along its height?

*4 December 2026 · worked in part · counted: first look*

**Question.** Do the folds of the flattened roll keep the same direction from the lower to the upper end?

**What we did.** For each slab of PHerc 0211 we drew a profile round the axis: how much of the sheet surface points along the radius, which is most at the folds. The profile of the middle part was then turned until it fitted best.

**Result.** In the middle part the direction changes by only -4 to +6 degrees. In the lower part the shape is turned by about 144 to 152 degrees. In the upper part it jumps by about 170 degrees from one slab to the next; we couldn't tell a real twist from a mix-up of the two folds.

**Limits.** The fit is weak at both ends, and for some slabs no direction could be given. The two folds look much alike.

**For others.** Rules that name an angle, such as keep away from the folds, must be turned with the scroll.

<a id="find-the-centre-by-program"></a>
### 8.14 Finding the centre of the roll by program

*4 December 2026 · worked in part · counted: first look*

**Question.** Can a program place the centre line of a flattened roll?

**What we did.** On the middle part of PHerc 0211, where the centre line is trusted, we tried several ways: normals that meet in a point, swirls in the direction field, a balance of sheet counts, and following the material from plane to plane.

**Result.** Two ways worked in part. The balance of sheet counts accepts the trusted line on 96.1 % of planes and refuses a shift of 300 voxels on 81.6-100 %, but it also refused a clear round core elsewhere. Following the material from both ends stayed within 47 voxels on 6 of 6 stretches; from one end only it drifts by about 125.

**Limits.** The core here is a long closed slit, so there is no single point to hit. The settings were chosen on the same stretches.

**For others.** Tie the line down at both ends; followed from one end it drifts without a sign.

<a id="two-cores-side-by-side"></a>
### 8.15 Two cores side by side, and a jump between them

*4 December 2026 · worked in part · counted: once*

**Question.** Why does the centre line of the roll jump sideways in one stretch of its height?

**What we did.** All our counting on PHerc 0211 goes round a centre line set by hand-placed marks. In the upper part this line zigzags and jumps. We followed the material plane by plane in the scan, from below and from above, through that stretch.

**Result.** The papyrus is not broken there. Two whorl-like cores run side by side through the whole stretch, about 2,000 voxels apart, and the marks change from one to the other. In this upper part we could keep the line only in two short stretches, where it lies on one closed core.

**Limits.** Which core is the true centre in the stretch between was not decided.

**For others.** Look at the centre line in the scan at many heights before you count turns round it.

<a id="fibre-net-on-0211"></a>
### 8.16 Does the public fibre net see fibres in PHerc 0211?

*5 December 2026 · worked in part · counted: first look*

**Question.** Does the Challenge team's fibre net, taught on another scroll, see fibres in the coarse scan of PHerc 0211?

**What we did.** We ran it on one block of the scan and compared its answers with the traced sheets.

**Result.** It seems so. At 52 % of 1.37 million surface points it reports a fibre close by, and 81 % of those directions lie in the plane of the sheet, as fibres must.

**Limits.** One block, read once on the Mac's graphics chip, which sometimes spoils answers. The net also reports fibres in air, and it barely tells a sheet from the gap beside it. The files of this test are gone; the numbers come from our notes of those days.

<a id="made-up-pressed-layers"></a>
### 8.17 Made-up pressed layers did not trouble the tracer

*6 December 2026 · did not work · counted: once*

**Question.** Can we make pressed layers for lessons by pulling clean sheets together?

**What we did.** We pulled sheets of a clean slab of PHerc 0211 together by program, in two ways, and traced the slab again with HerculeX (Adam Betka).

**Result.** Not in a useful way: the tracer gave 2,296 and 2,318 pieces, and 2,338 without the change. In the real pressed band the number of pieces roughly doubles. There the papyrus is crumpled, not only close together.

**Limits.** One slab and two kinds of contact. The two slabs of the real band differ in more than the pressing.

**For others.** Before you teach with made damage, check that your tools fail on it as they fail on the real one.

<a id="why-chains-break-in-one-band"></a>
### 8.18 Why the chains of pieces break in one band

*6 December 2026 · worked in part · counted: once*

**Question.** Why do links between slabs fail in one stretch of the roll?

**What we did.** The same chains were sent through another stretch of PHerc 0211. Then we measured step by step how pure the links are there and compared this with the surface map, the scan and the age of the tracings.

**Result.** Three tries left 3, 0 and 3 chains. The likely cause is the papyrus: a band in which layers are pressed together. Link purity falls from 0.94-0.95 to 0.80-0.87 there and rises again above it.

**Limits.** One band of one scroll. The cause is read from signs that go together, not proved. The numbers come from our notes of those days.

**For others.** When links fail, rule out a seam in the map and an old tracing, and then look at the papyrus.

<a id="is-there-a-gap-between-fused-sheets"></a>
### 8.19 Does the scan show gaps the map does not?

*7 December 2026 · worked in part · counted: first look*

**Question.** Where the public surface map shows one thick layer, does the scan itself show two sheets?

**What we did.** On several slabs of PHerc 0211 we took places where the public surface map (surface-m7) is much thicker than one sheet and read the grey values of the scan straight across them. Two peaks with a dip between them count as two sheets. Places with a thin layer served as the control.

**Result.** Two peaks showed in 0.57 to 0.67 of the thick places, and in 0.10 to 0.14 of the thin ones, so about half can be told apart. After slight smoothing only 0.13 to 0.24 showed them.

**Limits.** No known number tells whether two peaks are really two sheets.

**Later.** Two close peaks can also be the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** Smooth as little as you can where sheets touch: the gap is about one voxel wide.

<a id="is-the-dark-end-cut-off"></a>
### 8.20 Is the dark end of the public volume cut off?

*10 December 2026 · worked in part · counted: once*

**Question.** Does the public volume of PHerc 0211 lose the dark end of its grey values?

**What we did.** We read grey values of air and of papyrus on rays through the roll, and compared the summed brightness of a turn where sheets touch and where they lie free.

**Result.** Nothing is cut off at the dark end: air lies around 50 and papyrus around 139. A turn in a pressed place weighs about as much as a free one, 958 against 934.

**Limits.** One public volume, read on a sample of rays.

<a id="finer-voxels-or-shorter-distance"></a>
### 8.21 Finer voxels or a shorter distance to the detector?

*11 December 2026 · did not work · counted: once*

**Question.** Would a scan with finer voxels separate layers that run together in ours?

**What we did.** We took places where two layers run together in a coarse scan like ours and looked at them in finer public scans of the same objects: PHerc 0500P2 at the same distance to the detector, PHerc 0814 at a much shorter one. The bar was set first.

**Result.** Finer voxels at the same distance separated 7.6 % of the places, against 15 points asked. The scan from a short distance separated 60.0 %, but that part did not count by our own rule, because our stand-in for the coarse scan was already too sharp.

**Limits.** One fragment and one other scroll, not PHerc 0211. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**Later.** Such layers can also be the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** The distance to the detector sets the sharpness, not the voxel.

Told at length on the page *turn-numbers*.

<a id="coarse-scan-or-real-contact"></a>
### 8.22 Is it the coarse scan or real contact?

*11 December 2026 · worked in part · counted: once*

**Question.** Do counts fail in pressed places because the scan is too coarse, or because the sheets really touch?

**What we did.** We made the scan twice as coarse and compared the count at the same layer distance in pixels: truly pressed layers in the real scan, and well separated layers in the coarsened one. The rule was fixed first. The truth here is our own careful numbering.

**Result.** At a distance of 7-8.5 pixels the count skipped a turn in 50 % of the steps between truly pressed layers, but only in 24 % between coarsened ones. So most of the failure comes from contact and not from the pixel size.

**Limits.** One simple counter on one scroll. How a truly finer scan would do was only reckoned from this.

**For others.** Compare at the same distance in pixels: it separates "too coarse" from "really touching".

<a id="undo-the-smoothing-of-the-scan"></a>
### 8.23 Undoing the smoothing of the reconstruction

*11 December 2026 · did not work · counted: once*

**Question.** The published scans are smoothed on purpose to make papyrus visible; does undoing that separate layers that run together?

**What we did.** For PHerc 0139 a sharper scan of the same spot tells where there are two layers. We undid the smoothing by a filter, and also used the public version without smoothing.

**Result.** It split 60.3 % of the places with two layers but also 35.2 % of the places with one, a gain just short of what we had asked for.

**Limits.** The sharper scan is smoothed in the same way, so it misses some places with two layers itself.

**Later.** Such layers can also be the two halves of one sheet (see: close layers were halves of one sheet).

Told at length on the page *turn-numbers*.

<a id="how-loosely-are-thirteen-scrolls-packed"></a>
### 8.24 How loosely are the thirteen prize scrolls packed?

*11 to 12 December 2026 · worked in part · counted: twice*

**Question.** Which of the thirteen Grand Prize scrolls looks loosest in the scan?

**What we did.** A fixed rule set small blocks in every scroll. In each block we measured the share of air, how often neighbouring layers run together, and the contrast.

**Result.** PHerc 0826 came first, with the most air (.49) and the fewest layers that run together (.46). Behind it neighbours can't be told apart.

**Limits.** It is about structure alone. A second measure of ours orders the scrolls differently: the two lists agree by only .33, where 1 is the same order and 0 is guessing.

**For others.** Let two measures order the scrolls before you trust either.

Told at length on the page *which-scroll-looks-looser*.

<a id="layers-that-seem-to-touch"></a>
### 8.25 Layers that seem to touch mostly don't

*11 to 12 December 2026 · test was faulty · counted: twice*

**Question.** Where two layers run together in the usual scan, does a closer scan show a gap between them?

**What we did.** Of PHerc 0814 and PHerc 0139 closer scans of the same papyrus exist. There we looked at pairs of layers that run together in the usual scan.

**Result.** The closer scan shows a gap in .66 of such pairs on PHerc 0814 and in .64 on PHerc 0139. But most of these pairs are the two halves of one sheet, so the shares say nothing about sheets that touch.

**Limits.** What counts as a gap is our own rule.

**Later.** On 22 December we found that the peaks it counted are mostly the two halves of one sheet (see: close layers were halves of one sheet).

**For others.** Measure how far apart whole sheets lie before you count contacts.

Told at length on the page *which-scroll-looks-looser*.

<a id="which-measure-tells-real-touching"></a>
### 8.26 Which simple measure tells how tightly layers lie?

*11 to 12 December 2026 · test was faulty · counted: twice*

**Question.** Which simple measure of the usual scan goes with the touching layers that a closer scan shows?

**What we did.** On PHerc 0814 and PHerc 0139 we held the share of air, the layers that run together and the way along a layer against the contacts in a closer scan.

**Result.** The share of air: rank correlation -.47 [-.77, +.02] on PHerc 0814 and -.81 [-.93, -.56] on PHerc 0139; no connection would be 0. But most of these pairs are the two halves of one sheet, so this is no test of touching sheets.

**Limits.** Two scrolls only. On PHerc 0814 the range just reaches past 0, and there the layers that run together did as well.

**Later.** On 22 December we found that the peaks it counted are mostly the two halves of one sheet (see: close layers were halves of one sheet).

Told at length on the page *which-scroll-looks-looser*.

<a id="distance-between-sheets"></a>
### 8.27 How far apart neighbouring sheets lie

*21 December 2026 · worked in part · counted: once*

**Question.** How much room is there between one traced sheet and the next on PHerc 0211, 0139 and 0814?

**What we did.** For every spot of the traced surfaces we measured the way along the normal to the next traced surface.

**Result.** Middle values: 13 to 18 voxels on PHerc 0211, 10.7 to 13.4 on PHerc 0139, 18.8 to 20.0 on PHerc 0814. One voxel is 9.36 µm.

**Limits.** Only where a next sheet was traced. A sheet in between that nobody traced would make the true gap smaller.

**For others.** On such a scroll a surface that is a few voxels off is already on its way to the next sheet.

<a id="are-layers-clearer-in-the-recalculated-scans"></a>
### 8.28 Are layers clearer in the recalculated scans?

*25 December 2026 · not shown · counted: once*

**Question.** Do sheets stand apart more clearly in the scans that the Challenge team recalculated on 23 December?

**What we did.** At the same random places we asked the old scan, the new one, and the old one sharpened to the new one's strength, how clearly separate layers can be seen.

**Result.** No difference shown. On PHerc 0358 12 of 100 places have no clear layers in the old scan and 12 in the new one, on PHerc 0211 33 and 33 of 88. PHerc 0009B, 0191 and 0813 say the same.

**Limits.** The measure smooths a little itself, so this doesn't say that the new scans are no sharper. It says nothing about ink.

**For others.** Compare a new scan with the old one sharpened, not with the old one alone.

<a id="can-layers-be-seen-at-all"></a>
### 8.29 Can separate layers be seen at all?

*25 December 2026 · worked in part · counted: twice*

**Question.** On which scrolls can separate layers of papyrus be seen in the scan at a place drawn by lot?

**What we did.** At 100 random places a scroll a program asked whether the scan shows separate layers at all.

**Result.** On PHerc 0139, where ink readers do well, they can be seen everywhere. On the other scrolls they are often fused, crumpled, or finer than the scan can part.

**Limits.** It says nothing about ink. A second measure of ours orders the scrolls differently.

**For others.** Look at the papyrus before you choose a scroll.

Told at length on the page *REPORT.md*.

<a id="which-end-is-up-by-the-winding"></a>
### 8.30 Which end of a roll is up, by its winding

*25 December 2026 · did not work · counted: once*

**Question.** Can a program read from the surface map which way a roll winds, and so which end is the top?

**What we did.** Walkers follow their layer once round the middle, with the clock and against it, and the program compares whether they come out further in. We tried drawn rolls first, then PHerc 0813.

**Result.** On drawn rolls with little damage it was right 8 times of 8, with more damage 6 times, and silent the other 2. On PHerc 0813 not one of 1,500 walkers got round.

**Limits.** One real scroll, a few slices.

**For others.** Drawn rolls are too kind; try a tool on a real map before you plan with it.

<a id="which-side-faces-the-middle"></a>
### 8.31 Which side of a sheet faces the middle?

*25 December 2026 · worked in part · counted: once*

**Question.** Can the scan alone tell which side of a sheet looks towards the middle of the roll?

**What we did.** An ink reader has to know this side. Our program carries the direction inward from the rim of the roll, from the scan alone.

**Result.** It was right at 21 of 21 practice places of PHerc 0139 and 0211. On PHerc 1545 the published sheet contradicts it at some 4 of 50 places.

**Limits.** Where the program and the published sheet disagree, nobody knows which is right.

**Later.** In one part of PHerc 0211 the program was then found to be wrong.

**For others.** Ask a second source for the side before you call a place silent.
