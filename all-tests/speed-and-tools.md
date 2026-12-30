# 8. Speed and tools

67 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 8.1 | [A documented option that did not exist](#documented-but-missing) | With the change both loaded objects carry their tag, and 2 new and 19 older tests pass. | worked | once |
| 8.2 | [Faster spiral fits on Macs (pull request 2646)](#pull-request-2646) | Yes. The fit ran 17.6 instead of 3.8 steps a second (4.6x), and the gap step took 11.8 instead of 360 ms. The losses stayed within 2.0 % of the ordinary version. | worked | once |
| 8.3 | [The spiral tutorial for Macs (pull request 2633)](#pull-request-2633) | The tutorial now covers Apple-silicon Macs and names the libraries. | worked | once |
| 8.4 | [Trying an open speed-up for tracks](#test-of-faster-track-extraction) | Yes: 28.4 instead of 170.0 s, with the same tracks. | worked | once |
| 8.5 | [An error that names the way out (pull request 2631)](#pull-request-2631) | It worked in our tests: 1125 instead of 1119 passed on the processor and 1142 instead of 1136 on the graphics chip, the difference being the new tests. | worked | once |
| 8.6 | [Why a fit eats memory on Apple chips](#memory-growth-on-apple-chips) | Arrays whose length changes at every step cause it: +10.0 MB and 250 ms a step. With a fixed length nothing grew, at 8 ms. | worked in part | once |
| 8.7 | [A memory fix at the wrong place](#memory-fix-at-the-wrong-place) | No. The peak went from 4,786.5 to 4,824.6 MB, because it is reached while the surface is written out, not where we freed. | did not work | once |
| 8.8 | [Drawing track points faster on a Mac](#faster-track-sampling) | Yes: from 42.8 to 14.4 ms a draw in the first round and from 40.3 to 16.2 ms in the second. | worked | once |
| 8.9 | [Loading pieces of a scan in parallel](#loading-a-scan-in-parallel) | 32 connections brought 6.8 MB/s, 8 brought 0.8. | worked | once |
| 8.10 | [Rounded array lengths against memory growth](#rounded-lengths-against-growth) | Nearly: the growth fell from 18.43 to 2.08 MB a step, just above the 2 we had set. | worked in part | once |
| 8.11 | [A job limit that always counted zero](#a-job-limit-that-counted-zero) | In zsh that count is always 0 inside a command substitution, so all 104 to 120 programs started together. | test was faulty | once |
| 8.12 | [Snapping a sheet tile by tile](#snapping-in-tiles) | Yes: 20 instead of 64 seconds, 1.4 GB of memory and no 43 GB copy. | worked | once |
| 8.13 | [A fast reader engine on Apple chips](#fast-reader-on-apple-chips) | Yes: r 1.000, with a mean difference of 0.02 to 0.03 of 255 grey steps. We used it from then on. | worked | once |
| 8.14 | [Fewer layers in the first read](#fewer-layers-in-the-first-read) | Yes: the maps were bit-identical, and the drawing took 11 to 37 % less computing. | worked | once |
| 8.15 | [One reader kept alive](#one-reader-process-kept-alive) | Yes: 281 instead of 485 s, and 603 of 603 scores were bit-identical. | worked | once |
| 8.16 | [Stores that open on Macs (pull request 2632)](#pull-request-2632) | Fixed: the store tests went from 37 to 51 of 51 passed, and a copied store opens. | worked | once |
| 8.17 | [The public surface net on Apple chips](#surface-map-net-on-apple-chips) | Yes: 1.77x faster from end to end, and at least 99.9495 % of the voxels in every block are the same. | worked | once |
| 8.18 | [Does our layer cutter match the Challenge's tool?](#own-cutter-matches-challenge-tool) | It does. The middle layers agree at r = 0.981 and the reader's answers at 0.973, where 1 is the same. With the layers counted from the other side the agreement is gone (-0.012). | worked | once |
| 8.19 | [Run atlas-mini-h faster on a Mac](#a-faster-port-of-a-surface-net) | 2.61 times as fast, and equal on all twenty blocks by the bars fixed before. In the check of the whole program 41 of 44 blocks passed, so we did not use it. | worked in part | once |
| 8.20 | [The Lasagna 3D fit on Macs (pull request 2731)](#pull-request-2731) | Yes. At the largest size one step took 33 ms on the Apple chip and 157 ms on the processor. The two Apple versions give bit-identical surfaces. | worked | once |
| 8.21 | [Which blocks of scan can a net skip?](#skip-empty-blocks) | In the lowest slab 4,994 of 5,703 planned blocks could go. Faint surfaces inside the scroll were real in 98 to 100 % of the blocks, faint ones at the blacked-out rim in 0 to 15 %. | worked | once |
| 8.22 | [How long does one square centimetre take?](#time-for-one-square-centimetre) | Reading took 18.1 seconds a cm² on the graphics chip, cutting about 60 seconds a cm² with 3 threads. So the cutting holds things up, not the net. | worked | once |
| 8.23 | [Read only one order of the layers](#read-only-one-order-of-layers) | Yes. The map was the same to the last bit, in half the time: 4.5 instead of 9.0 seconds for 1.87 cm². | worked | once |
| 8.24 | [The whole chain from numbers to one flat picture](#the-whole-chain-end-to-end) | It ran through for 223 surfaces, 195.4 cm². Per cm² the flattening took 41.6 seconds, the cutting 29.6 and the readers 16.9. | worked | once |
| 8.25 | [Which tracing tool sets the pace?](#which-tracing-tool-sets-the-pace) | No. The tracer needed 14.9 minutes, the grower about 48. So nothing was moved. | stopped | first look |
| 8.26 | [A cut in one place changes traces far away](#cut-one-part-out-and-trace-again) | The sheet tracer gave the same files bit for bit (20/20). GrowPatch gave the same trace in 3 cases and another one in 17. The rebuilt helper grids alone cause this: with them a trace had 1148 points instead of 1150, with the blanked map and the old grids nothing changed. | worked in part | once |
| 8.27 | [A driver that runs each round of counting by itself](#a-driver-that-checks-its-orders) | The run over 225 starts came out byte for byte like the run by hand. A real round over 162 starts took 16.6 seconds. The planned failures had uncovered 2 faults in the driver before that. | worked | once |
| 8.28 | [How much disk do old tracing files really free?](#how-much-room-do-old-files-free) | The usual count (du) said 215 GB, but 40 GB of it was shared with copies still in use, so deleting it frees nothing. The move was stopped after 4 folders and 16.8 GB. | stopped | once |
| 8.29 | [Making the growing tools work in other parts](#the-tools-in-other-parts-of-the-scroll) | Old runs came out the same: 42/42 surface files byte for byte. All 44/44 tests of the limits passed, and small trial runs at the upper end gave traces that stayed inside the range. | worked | once |
| 8.30 | [One program runs a whole round of link decisions](#one-program-runs-a-round) | Every file we compared was equal to the recorded one, byte for byte. Before, each round took 4 to 6 programs written by hand. | worked | once |
| 8.31 | [Teaching the touch net on a Mac](#teaching-on-the-mac) | 2.31 seconds a step on the Mac, 0.296 on the T4: about 7.8 times slower. One building block of the net does not run on the chip. | worked in part | once |
| 8.32 | [The lesson rewritten for Apple's own library](#lesson-rewritten-for-apple) | It was stopped before any speed was measured and before any comparison with the first version. | stopped | void |
| 8.33 | [The same tracing on two computers](#same-tracing-on-two-computers) | Nearly, not exactly: 4,878,127 and 4,878,088 surface points, 3,769 and 3,784 pieces. It took 524 seconds on the Linux machine and 399 on the Mac. | worked in part | once |
| 8.34 | [Time and disk needed to render surfaces](#time-and-disk-for-laying) | For 1,000 cm² it needs about 1.4 hours on one core or 27 minutes on three, and about 28 GB of disk. | worked in part | first look |
| 8.35 | [A fast path that gave other answers](#fast-path-with-other-answers) | Not on our machine in full precision. Fast and plain path differed by up to 0.978, and at 58 % of the points the yes or no changed. The processor agreed with the plain path. | did not work | once |
| 8.36 | [A speed-up for Macs that changed the result](#a-speed-up-that-changed-the-map) | The fast way in full precision was the odd one out. Its map differed from the plain one by 0.279239 on average, and a share of 0.581734 of the points changed sides at the threshold. The fast way in half precision agreed with the plain one, and so did the processor. | did not work | once |
| 8.37 | [Do our programs give the same files twice?](#same-input-same-files) | The first gave 412 of 453 equal files; the others were small notes that hold a random name. The two numbering programs gave 19 of 20 equal files, where the odd one holds the running time, and 14 of 14. In the full run 267 surfaces with 227.73 cm² came out exactly as before. | worked | once |
| 8.38 | [One net in two programs gives the same map](#one-net-in-two-programs) | Before that step the maps are the same (1.0 in the middle and at the lowest). After it the likeness falls to 0.836 in the middle. The blanking made the difference, not the net. | worked | once |
| 8.39 | [The same training twice on a Mac's graphics chip](#the-same-training-twice-on-a-mac) | The two nets were not equal, byte for byte. | did not work | once |
| 8.40 | [Memory the public winding-surface net needs on a Mac](#memory-for-the-winding-surface-net) | As it is, it asked for 50.5 GB and had to be stopped. With both changes it needed 11.70 GB in all, and still smaller parts did not lower that further. With a limit of 14 GB it then ran block by block over two larger boxes, 237 and 243 seconds, with a peak of 11.73 GB. | worked in part | once |
| 8.41 | [A download that can't finish on slow lines](#catalogue-on-a-slow-line) | Loading the list from scratch took 5 min 36 s on our line and succeeded; the main version gives up at 60 s. | worked | once |
| 8.42 | [A search for faults in the team's programs](#a-search-for-faults-in-the-tools) | Yes: 9 in the fitting programs, 4 in the data layer and 2 in the renderer had such a test at that point. Examples: a page past the end of an image stack reads as zeros without an error, and a failed render ends as if all were well. | worked in part | once |
| 8.43 | [Counting close points between surfaces faster](#count-close-points-faster) | It took 81 s instead of 1505 s, and the counts were the same to the last byte. | worked | once |
| 8.44 | [Cutting a public sheet anew gives the published layers](#published-layers-cut-anew) | Yes: r 0.996 to 1.000. A mesh point is (px + 0.5) x 0.05, and layer k lies at k - 13.5 voxels along the normal of the coarse mesh. | worked | once |
| 8.45 | [Loading patches faster for ink reading](#faster-patches-for-ink-reading) | Yes: the time fell to 0.61 to 0.65 of the old one, with bit-identical patches in all 24 pairs. | worked | once |
| 8.46 | [Trying an open pull request for winding nets](#test-of-the-winding-net-on-macs) | Yes: all 152 rays with crossings were identical, and a slab took 1.34 to 1.45 s on the chip. | worked | once |
| 8.47 | [Does one training end alike on two kinds of cards?](#same-training-on-another-card) | Nearly: one of four tests missed, a gap in the loss of .0050 against a limit of .0047. | worked in part | once |
| 8.48 | [A faster teaching step in PyTorch on a Mac](#faster-step-for-the-small-reader) | Yes. The setting took a step from .634 to .534 s and gave the same weights bit for bit. The rewritten step took .378 s and followed the old lesson as closely as the old one follows itself after a nudge of one part in ten million. | worked | once |
| 8.49 | [Apple's MLX instead of PyTorch](#another-framework-on-the-mac) | Not in our hands. The numbers were equal, but a step took 1.68 s at best against .95 s, and memory went up to 27.5 GB. | did not work | once |
| 8.50 | [Argus V3 through its own engine](#argus-v3-through-its-own-engine) | On whole windows yes, and far faster: .8 s a map against about 44 s on the processor, with a difference of -.0005. On cut windows it passed only by a hair: other usual ranges reach -.034 to -.048, where -.03 was allowed. | worked in part | once |
| 8.51 | [Do a Mac chip's matrix units speed up filters?](#matrix-units-of-a-mac-chip) | It helped, and no rewriting was needed. Filters took 4.2 ms in 16 bit against 10.3 ms in 32 bit at a width of 224, and 9.6 against 28.9 ms at 448. Plain matrix products in 16 bit were slower, 5.9 and 11.3 ms. | worked in part | once |
| 8.52 | [How fast nets learn on free graphics cards](#how-fast-nets-learn-on-free-cards) | A net of 34.5 million weights needs 10.3 minutes for 1,000 steps, in half precision 3.8. A small one of .52 million needs 4.7 and 2.0. The first quarter of an hour is 2 to 5 times slower. | worked in part | once |
| 8.53 | [Reading every map twice, but faster](#scoring-twice-but-faster) | Yes. Two readings of 88 windows took 75 and 79 s instead of 215 and 223 s, with a largest gap of 1.2e-5, and the spoiled window was found. A whole scoring gains about 1.4 times. | worked in part | once |
| 8.54 | [Reading with a net on the processor, faster](#faster-reading-on-the-processor) | Yes, about twice as fast, with the same numbers. | worked | once |
| 8.55 | [A faster teaching step on a Mac's graphics chip](#faster-teaching-step-on-a-mac) | In a recount from the log the changes were worth 1.10, 1.12 and 1.10 times. Together a step ran about 1.35 times as fast, about .80 s with the chip to itself. The .60 s we aimed at was not reached. | worked in part | twice |
| 8.56 | [From numbered points to flat pictures, one command](#from-points-to-pictures-in-one-command) | Yes. It wrote 23 files in about 15 minutes, the same bytes as a day before. | worked | once |
| 8.57 | [Making a trained net larger without changing its answers](#widening-a-trained-net) | The self-tests passed, 11 of 11: a net made twice as wide gave the same answers within 1.3e-06. It was never used in the real lessons, so what size brings is open. | built, never tested | once |
| 8.58 | [Our own net Lector did not pass on the engine](#own-net-lector-on-engine) | One of 43 public places was off by .0023; the bar was .001. The roundings we tried explain 14 % of the miss, the rest has no known cause. Beside blank scan the numbers inside the net reach 52,885, and half precision ends at 65,504. | did not work | once |
| 8.59 | [Reading a whole scroll without storing its layers](#reading-without-storing) | The ink map takes 2.6 MB a cm², the layers 26 MB. Our net Lector read 60 to 120 cm² an hour in three programs side by side, Atra v10 65 cm² an hour. | worked | once |
| 8.60 | [Teaching a very large net on a Mac](#teaching-a-very-large-net-on-a-laptop) | Yes: 223,355,921 weights, 15.5 to 15.9 s a step in half precision with 13.6 GB of memory. A lesson that is stopped and taken up again ends the same bit for bit on the processor. | worked | once |
| 8.61 | [The First Letters winner's net on a Mac's Neural Engine](#winner-net-on-neural-engine) | The largest difference was .0032 of a chance of ink on 153 public windows. A window takes .17 to .19 s when nothing else uses the engine. | worked | once |
| 8.62 | [Two builds of one net watch each other](#two-builds-watch-each-other) | 101 of 137 public tiles were kept from the engine. The largest gap was .025 of a tile's spread (bar .05), and no score moved by more than .0007 (bar .001). With only two answers a tile, both builds had erred the same way on one tile of 60. | worked | twice |
| 8.63 | [A lesson on TPU chips that never began](#a-lesson-on-tpu-chips-that-never-began) | The lesson never began. The program had its machine for 73 to 79 minutes and stood still while loading its data, which took 104 to 141 s elsewhere. The cause isn't known, so nothing is known about the speed either. | stopped | once |
| 8.64 | [Two machines read one list, nothing read twice](#two-machines-one-list) | All 16 tests passed, and all 25 planted faults were seen. | worked | once |
| 8.65 | [A net's inner numbers, by engine and by card](#inner-numbers-by-engine) | All 1,360 numbers held on 150 crops. The largest gap was 0.0071 of a number's own spread, and the answers differed by 0.014 log odds at most. | worked | once |
| 8.66 | [Why cutting a small sheet is slow](#why-cutting-a-small-sheet-is-slow) | The middle square took 438 s by the clock but only 59 s of computing; the rest was waiting, mostly for many small requests in a row. Asking for more pieces at once took one square from 338 to 216 s. | worked in part | once |
| 8.67 | [One setting that more than halves a program's memory](#one-setting-that-saves-memory) | The peak fell from 6.46 to 2.66 GB in one job and from 5.1 to 1.9 GB in another, and the results were the same. | worked | once |

## The tests one by one

<a id="documented-but-missing"></a>
### 8.1 A documented option that did not exist

*21 November 2026 · worked · counted: once*

**Question.** Does the documented example for loading tracks with tags work?

**What we did.** It stopped with an error, because the Python side never passed the tags on. We added them.

**Result.** With the change both loaded objects carry their tag, and 2 new and 19 older tests pass.

**Limits.** The fixes and their tests are in this repository, in the folder fixes-for-the-team-tools.

<a id="pull-request-2646"></a>
### 8.2 Faster spiral fits on Macs (pull request 2646)

*21 November to 21 December 2026 · worked · counted: once*

**Question.** Can the slowest steps of the spiral fit be written for Apple's graphics chip?

**What we did.** Two steps, the gaps between turns and the flow field, were rewritten as Metal programs. We compared speed, memory and the losses step by step with the ordinary version.

**Result.** Yes. The fit ran 17.6 instead of 3.8 steps a second (4.6x), and the gap step took 11.8 instead of 360 ms. The losses stayed within 2.0 % of the ordinary version.

**Limits.** Measured on one Mac. The losses were always a little higher, never lower.

**Later.** Closed in December without being merged; the code stays public in the pull request.

<a id="pull-request-2633"></a>
### 8.3 The spiral tutorial for Macs (pull request 2633)

*21 November to 17 December 2026 · worked · counted: once*

**Question.** Does the spiral tutorial tell Mac users what they need?

**What we did.** It asked for an NVIDIA card and did not name the libraries that the install needs. We followed it on a Mac, ran a fit without such a card and rewrote those sentences.

**Result.** The tutorial now covers Apple-silicon Macs and names the libraries.

**Limits.** Text only.

**Later.** Merged by the Challenge team in December.

<a id="test-of-faster-track-extraction"></a>
### 8.4 Trying an open speed-up for tracks

*21 November 2026 · worked · counted: once*

**Question.** Does an open pull request for faster track extraction (villa 2548) also help on a Mac?

**What we did.** We ran it on real slabs, once with its default and once with four workers, and compared the tracks.

**Result.** Yes: 28.4 instead of 170.0 s, with the same tracks.

**Limits.** One Mac and one set of slabs. The speed-up itself is the work of its author.

<a id="pull-request-2631"></a>
### 8.5 An error that names the way out (pull request 2631)

*22 November to 14 December 2026 · worked · counted: once*

**Question.** Can a fit that stops with "no volume declared" tell the user what to do?

**What we did.** The error text now gives the command that creates the missing store. A first version changed much more and was cut down after review.

**Result.** It worked in our tests: 1125 instead of 1119 passed on the processor and 1142 instead of 1136 on the graphics chip, the difference being the new tests.

**Limits.** It changes a message, not the fit.

**Later.** Closed in December without being merged.

<a id="memory-growth-on-apple-chips"></a>
### 8.6 Why a fit eats memory on Apple chips

*21 and 22 November 2026 · worked in part · counted: once*

**Question.** Why does the spiral fit need more and more memory on a Mac's graphics chip?

**What we did.** We ran small loops with one change each until the growth came back.

**Result.** Arrays whose length changes at every step cause it: +10.0 MB and 250 ms a step. With a fixed length nothing grew, at 8 ms.

**Limits.** One PyTorch version, one machine.

**For others.** On Apple chips round array lengths up to a few fixed sizes.

<a id="memory-fix-at-the-wrong-place"></a>
### 8.7 A memory fix at the wrong place

*22 and 23 November 2026 · did not work · counted: once*

**Question.** Does freeing memory at the end of a fit lower its peak?

**What we did.** We freed memory in the last stage and compared the peaks before and after.

**Result.** No. The peak went from 4,786.5 to 4,824.6 MB, because it is reached while the surface is written out, not where we freed.

**Limits.** One machine.

**For others.** Find the peak first, then write the fix.

<a id="faster-track-sampling"></a>
### 8.8 Drawing track points faster on a Mac

*22 and 23 November 2026 · worked · counted: once*

**Question.** Can the step that draws points from the tracks be made faster on Apple chips?

**What we did.** Two changes to the sampling step of the spiral fit, timed in two rounds against the main version.

**Result.** Yes: from 42.8 to 14.4 ms a draw in the first round and from 40.3 to 16.2 ms in the second.

**Limits.** The fixes and their tests are in this repository, in the folder fixes-for-the-team-tools.

<a id="loading-a-scan-in-parallel"></a>
### 8.9 Loading pieces of a scan in parallel

*22 and 23 November 2026 · worked · counted: once*

**Question.** How many connections make loading a scan fast?

**What we did.** The same kind of pieces, loaded with few and with many connections at once.

**Result.** 32 connections brought 6.8 MB/s, 8 brought 0.8.

**Limits.** One line on one day.

<a id="rounded-lengths-against-growth"></a>
### 8.10 Rounded array lengths against memory growth

*22 and 23 November 2026 · worked in part · counted: once*

**Question.** Does rounding the array lengths stop the growth in a real fit?

**What we did.** The same fit with and without rounded lengths, footprint measured over the run.

**Result.** Nearly: the growth fell from 18.43 to 2.08 MB a step, just above the 2 we had set.

**Limits.** One fit on one machine.

<a id="a-job-limit-that-counted-zero"></a>
### 8.11 A job limit that always counted zero

*24 November 2026 · test was faulty · counted: once*

**Question.** Why did over a hundred programs start at once although a limit was set?

**What we did.** A shell script was meant to run a few jobs at a time by counting its running jobs.

**Result.** In zsh that count is always 0 inside a command substitution, so all 104 to 120 programs started together.

**Limits.** zsh on macOS.

**For others.** Test a job limit with sleeping dummies before real programs.

<a id="snapping-in-tiles"></a>
### 8.12 Snapping a sheet tile by tile

*24 November 2026 · worked · counted: once*

**Question.** Can the snap to the surface map run without copying a large piece of it first?

**What we did.** One outer turn was moved to the map in tiles and in the old way.

**Result.** Yes: 20 instead of 64 seconds, 1.4 GB of memory and no 43 GB copy.

**Limits.** One turn.

<a id="fast-reader-on-apple-chips"></a>
### 8.13 A fast reader engine on Apple chips

*23 to 25 November 2026 · worked · counted: once*

**Question.** Does the inkrs engine (praveenperera, villa pull request 2525) give the same maps as PyTorch on a Mac?

**What we did.** The same net and the same sheet, read with both.

**Result.** Yes: r 1.000, with a mean difference of 0.02 to 0.03 of 255 grey steps. We used it from then on.

**Limits.** One machine; the engine is the work of its author.

<a id="fewer-layers-in-the-first-read"></a>
### 8.14 Fewer layers in the first read

*25 November 2026 · worked · counted: once*

**Question.** Can the first quick read take fewer layers of the scan without changing its answer?

**What we did.** 64 windows were read with 23 layers and with 17.

**Result.** Yes: the maps were bit-identical, and the drawing took 11 to 37 % less computing.

**Limits.** Only for the first read; the reader never looks at the other layers there.

<a id="one-reader-process-kept-alive"></a>
### 8.15 One reader kept alive

*25 November 2026 · worked · counted: once*

**Question.** Does a reader get faster if it stays loaded between batches?

**What we did.** One slab was read twice, once starting the reader anew for each batch and once keeping it.

**Result.** Yes: 281 instead of 485 s, and 603 of 603 scores were bit-identical.

**Limits.** One slab on one Mac.

<a id="pull-request-2632"></a>
### 8.16 Stores that open on Macs (pull request 2632)

*21 to 25 November 2026 · worked · counted: once*

**Question.** Why does a copied data store of the fit not open on a Mac?

**What we did.** Apple's own SQLite refuses to open such files read-only. The build now takes Homebrew's version.

**Result.** Fixed: the store tests went from 37 to 51 of 51 passed, and a copied store opens.

**Limits.** macOS only.

**Later.** Merged by the Challenge team in November.

<a id="surface-map-net-on-apple-chips"></a>
### 8.17 The public surface net on Apple chips

*28 November 2026 · worked · counted: once*

**Question.** Can the net behind the public surface map run faster on a Mac and still give the same map?

**What we did.** We rewrote it for Apple's MLX library with half-precision arithmetic, and compared 20 blocks voxel by voxel. A first version had failed the same bars; one fast shortcut was the cause.

**Result.** Yes: 1.77x faster from end to end, and at least 99.9495 % of the voxels in every block are the same.

**Limits.** One net on one Mac.

**For others.** The Winograd shortcut for convolutions is not exact enough in half precision.

<a id="own-cutter-matches-challenge-tool"></a>
### 8.18 Does our layer cutter match the Challenge's tool?

*29 November 2026 · worked · counted: once*

**Question.** Does our own program cut the layers of a sheet out of the scan just as the Challenge team's VC3D does?

**What we did.** We cut one strip of PHerc 0211 into 31 layers with both programs and compared them layer by layer. Then Reader V3 (Domenico Russo) read both cuts. The bar for its two answers was written down before, at 0.80.

**Result.** It does. The middle layers agree at r = 0.981 and the reader's answers at 0.973, where 1 is the same. With the layers counted from the other side the agreement is gone (-0.012).

**Limits.** One strip and one reader, read once on the Mac's graphics chip. It shows that both programs cut alike, not that the sheet lies right.

**For others.** VC3D's flipped normals count the layers from outside in. Check the order before a reader sees them.

<a id="a-faster-port-of-a-surface-net"></a>
### 8.19 Run atlas-mini-h faster on a Mac

*29 November 2026 · worked in part · counted: once*

**Question.** Can the public net atlas-mini-h run faster on a Mac and still give the same map?

**What we did.** We wrote the net anew for Apple's MLX library, in half precision, and compared it with the usual version: first the net alone on twenty blocks kept back, then the whole program in use.

**Result.** 2.61 times as fast, and equal on all twenty blocks by the bars fixed before. In the check of the whole program 41 of 44 blocks passed, so we did not use it.

**Limits.** Run once on the Mac's graphics chip. The usual version itself gave the same bytes on two Macs on only 38 of 40 blocks.

**For others.** Check the whole program, not only the net. Half precision flips points that lie at the threshold.

<a id="pull-request-2731"></a>
### 8.20 The Lasagna 3D fit on Macs (pull request 2731)

*26 to 30 November 2026 · worked · counted: once*

**Question.** Can the Challenge team's Lasagna 3D fit run without an NVIDIA card?

**What we did.** We wrote a cache for the scan and samplers for Apple's graphics chip and for plain processors. The fit was then run from the same start on each, and the surfaces were compared. The team's review program found one fault of ours, a missing step on Apple chips, and mended it.

**Result.** Yes. At the largest size one step took 33 ms on the Apple chip and 157 ms on the processor. The two Apple versions give bit-identical surfaces.

**Limits.** At the smallest size the processor alone was faster.

**Later.** Merged by the Challenge team at the end of November.

<a id="skip-empty-blocks"></a>
### 8.21 Which blocks of scan can a net skip?

*30 November 2026 · worked · counted: once*

**Question.** Which blocks can be left out before a surface net runs, without losing papyrus?

**What we did.** The net draws surfaces even in flat, empty blocks. We sorted all planned blocks by their brightest point into empty, flat, faint and papyrus, and tested the faint ones by the contrast between drawn surface and surroundings.

**Result.** In the lowest slab 4,994 of 5,703 planned blocks could go. Faint surfaces inside the scroll were real in 98 to 100 % of the blocks, faint ones at the blacked-out rim in 0 to 15 %.

**Limits.** The limits were set on PHerc 0211. Faint blocks at the rim were still run, to be safe.

**For others.** A surface net can invent sheets in empty scan. Look at the brightest point of a block first.

<a id="time-for-one-square-centimetre"></a>
### 8.22 How long does one square centimetre take?

*1 December 2026 · worked · counted: once*

**Question.** How long does a Mac need to cut one square centimetre of a sheet out of the scan and to read it?

**What we did.** We timed 43 sheets of one slab of PHerc 0211, 93.4 cm² together, with two readers at three depths and in both layer orders.

**Result.** Reading took 18.1 seconds a cm² on the graphics chip, cutting about 60 seconds a cm² with 3 threads. So the cutting holds things up, not the net.

**Limits.** One machine and one slab, with the scan on the local disk.

**For others.** Keep the scan on the machine that cuts; over a network the same step was several times slower.

<a id="read-only-one-order-of-layers"></a>
### 8.23 Read only one order of the layers

*2 December 2026 · worked · counted: once*

**Question.** Can an ink reader skip the second order of the layers when only the first is used?

**What we did.** Our chain read each surface in both depth orders and threw one away. We asked the program for the used order only and compared the maps.

**Result.** Yes. The map was the same to the last bit, in half the time: 4.5 instead of 9.0 seconds for 1.87 cm².

**Limits.** Measured once on the Mac's graphics chip. Without the second order there is no turned-back control.

**For others.** Keep the second order for tests, drop it for production.

<a id="the-whole-chain-end-to-end"></a>
### 8.24 The whole chain from numbers to one flat picture

*1 to 2 December 2026 · worked · counted: once*

**Question.** Does the chain from traces and turn numbers to one flat picture run through without a hand, and how long does it take?

**What we did.** Numbered pieces became one surface a turn, were flattened, cut out of the scan in thin layers, read by public ink readers and laid side by side in one frame.

**Result.** It ran through for 223 surfaces, 195.4 cm². Per cm² the flattening took 41.6 seconds, the cutting 29.6 and the readers 16.9.

**Limits.** Inner turns only, on one busy Mac. A mix-up of piece numbers was found in it the same night.

**For others.** Flattening and cutting cost more time than reading. Plan them first.

<a id="which-tracing-tool-sets-the-pace"></a>
### 8.25 Which tracing tool sets the pace?

*2 December 2026 · stopped · counted: first look*

**Question.** Would a second computer for the neural sheet tracer make a round of tracing faster?

**What we did.** In each round the sheet tracer and VC3D's grower ran side by side on one Mac. We measured both before moving anything.

**Result.** No. The tracer needed 14.9 minutes, the grower about 48. So nothing was moved.

**Limits.** One round. The time of the grower is reckoned from its first third.

**For others.** Measure what the round waits for before you speed anything up.

<a id="cut-one-part-out-and-trace-again"></a>
### 8.26 A cut in one place changes traces far away

*3 December 2026 · worked in part · counted: once*

**Question.** If one part of the surface map is blanked before tracing, do traces elsewhere stay the same?

**What we did.** We blanked one part of the public surface map of PHerc 0211 and repeated old traces that don't touch it, with two public tools of the Challenge team: the sheet tracer and GrowPatch in VC3D. GrowPatch also reads helper grids of surface directions, which had to be built again.

**Result.** The sheet tracer gave the same files bit for bit (20/20). GrowPatch gave the same trace in 3 cases and another one in 17. The rebuilt helper grids alone cause this: with them a trace had 1148 points instead of 1150, with the blanked map and the old grids nothing changed.

**Limits.** The cause was taken apart for one trace only. Whether the changed traces are better or worse was not asked.

**For others.** Keep the old helper grids when you compare GrowPatch runs; building them again after a small cut changes traces far away.

<a id="a-driver-that-checks-its-orders"></a>
### 8.27 A driver that runs each round of counting by itself

*3 December 2026 · worked · counted: once*

**Question.** Can the rounds of counting outward run without a person and without a silent mistake?

**What we did.** We wrote a small driver for the step-by-step counting on PHerc 0211. It starts a round only if the program and its input are exactly the agreed ones, limits processes and memory, tries a failed part once more and stops on demand. We tested it on planned failures before the first real round.

**Result.** The run over 225 starts came out byte for byte like the run by hand. A real round over 162 starts took 16.6 seconds. The planned failures had uncovered 2 faults in the driver before that.

**Limits.** It checks that the agreed program ran, not that the turn numbers are right.

**For others.** Give a driver planned failures first: a missing order, a changed file, a crash, too much memory, a stop in the middle.

<a id="how-much-room-do-old-files-free"></a>
### 8.28 How much disk do old tracing files really free?

*3 to 4 December 2026 · stopped · counted: once*

**Question.** How much room does a Mac win back when old working files are moved away?

**What we did.** We sorted our folders of traced pieces into used and unused and asked the file system how much of each is shared with copies elsewhere. Then we began to pack, check and move the unused ones.

**Result.** The usual count (du) said 215 GB, but 40 GB of it was shared with copies still in use, so deleting it frees nothing. The move was stopped after 4 folders and 16.8 GB.

**Limits.** One Mac, one evening.

**For others.** On a Mac copied folders can share their blocks, so trust the free space before and after, not du.

<a id="the-tools-in-other-parts-of-the-scroll"></a>
### 8.29 Making the growing tools work in other parts

*4 December 2026 · worked · counted: once*

**Question.** Can the tools that grow sheets round by round run in other parts of the scroll without changing old results?

**What we did.** Our growing tools for PHerc 0211 had the heights and angles of the middle part written into them. We made new versions that get the allowed range, the crop, the slabs and the turn of the shape as arguments, and that refuse everything outside.

**Result.** Old runs came out the same: 42/42 surface files byte for byte. All 44/44 tests of the limits passed, and small trial runs at the upper end gave traces that stayed inside the range.

**Limits.** This shows that the tools run, not that their sheets there are right.

**For others.** Pass the allowed range as an argument and repeat old runs byte for byte before a changed tool is used.

<a id="one-program-runs-a-round"></a>
### 8.30 One program runs a whole round of link decisions

*6 December 2026 · worked · counted: once*

**Question.** Can one program run a whole round of sheet-link decisions and give the same files as the steps started by hand?

**What we did.** In a round our net judges, for many pairs of traced pieces of PHerc 0211, whether they are the same sheet, and turn numbers then grow along the accepted links. Each round needed several small programs started by hand. We put the steps into one program and replayed recorded rounds with it.

**Result.** Every file we compared was equal to the recorded one, byte for byte. Before, each round took 4 to 6 programs written by hand.

**Limits.** The heavy steps were replayed on one slab and one chunk only.

**For others.** Replay recorded work with a new program before it replaces the old steps.

<a id="teaching-on-the-mac"></a>
### 8.31 Teaching the touch net on a Mac

*6 December 2026 · worked in part · counted: once*

**Question.** How fast does the net for touching sheets learn on the Mac's graphics chip?

**What we did.** We timed 150 steps of its lesson on the Mac and compared with the same step on a T4 graphics card.

**Result.** 2.31 seconds a step on the Mac, 0.296 on the T4: about 7.8 times slower. One building block of the net does not run on the chip.

**Limits.** One small net, one Mac, one version of torch. The numbers come from our notes of those days.

**For others.** Time a hundred steps before you plan a night of lessons.

<a id="lesson-rewritten-for-apple"></a>
### 8.32 The lesson rewritten for Apple's own library

*6 December 2026 · stopped · counted: void*

**Question.** Does the touch net learn faster on a Mac if its lesson is written in Apple's library MLX?

**What we did.** We began to rewrite the net, the preparation of its lessons and the step rule, so that every random draw would be the same as in the first version.

**Result.** It was stopped before any speed was measured and before any comparison with the first version.

**Limits.** Nothing was shown, for or against MLX.

**For others.** In max pooling MLX splits the gradient between equal values, torch gives it to the first; a rewrite has to take care of that.

<a id="same-tracing-on-two-computers"></a>
### 8.33 The same tracing on two computers

*6 December 2026 · worked in part · counted: once*

**Question.** Does HerculeX give the same pieces on a Linux machine as on a Mac?

**What we did.** One slab, the same input and the same settings of the public tracer HerculeX (Adam Betka), traced on both.

**Result.** Nearly, not exactly: 4,878,127 and 4,878,088 surface points, 3,769 and 3,784 pieces. It took 524 seconds on the Linux machine and 399 on the Mac.

**Limits.** One slab. The two computers have different processors and compilers.

**For others.** Do not mix tracings of one slab from two machines: the pieces have other numbers.

<a id="time-and-disk-for-laying"></a>
### 8.34 Time and disk needed to render surfaces

*7 December 2026 · worked in part · counted: first look*

**Question.** How much time and disk does it take to render traced surfaces as flat layers?

**What we did.** We timed our own render program on one Mac and scaled the numbers to a fixed area.

**Result.** For 1,000 cm² it needs about 1.4 hours on one core or 27 minutes on three, and about 28 GB of disk.

**Limits.** One Mac, one program, our own settings; scaled up from a smaller area.

<a id="fast-path-with-other-answers"></a>
### 8.35 A fast path that gave other answers

*8 December 2026 · did not work · counted: once*

**Question.** Does the fast path for Macs in the villa code give the same answers as the plain one?

**What we did.** The same net saw the same block of scan three times: by the fast path and by the plain one on the Mac's graphics chip, and on the processor.

**Result.** Not on our machine in full precision. Fast and plain path differed by up to 0.978, and at 58 % of the points the yes or no changed. The processor agreed with the plain path.

**Limits.** One machine, one net and one version of torch. In half precision the fast path agreed with the processor, and we did not find the cause.

**For others.** Compare one block with the processor before a long run on a graphics chip.

<a id="a-speed-up-that-changed-the-map"></a>
### 8.36 A speed-up for Macs that changed the result

*8 December 2026 · did not work · counted: once*

**Question.** Does a speed-up for a Mac's graphics chip give the same result as the plain calculation?

**What we did.** The code of the Challenge team (villa) holds a faster way to compute the convolutions of its nets on a Mac's graphics chip, meant to give the same result. We ran one net on the same data of PHerc 0211 with the fast way in full precision, with the fast way in half precision and with the plain way, and later on the processor.

**Result.** The fast way in full precision was the odd one out. Its map differed from the plain one by 0.279239 on average, and a share of 0.581734 of the points changed sides at the threshold. The fast way in half precision agreed with the plain one, and so did the processor.

**Limits.** One net, one Mac, torch 2.11. We read the code and found no error in it, so the cause is open; our use may be the reason.

**For others.** Before you trust a fast path, compare one block with the plain calculation on the processor.

<a id="same-input-same-files"></a>
### 8.37 Do our programs give the same files twice?

*7 to 8 December 2026 · worked · counted: once*

**Question.** Do our programs give the same files when they run twice on the same input?

**What we did.** We ran three programs for PHerc 0211 a second time and compared every file byte by byte: the one that lays surfaces, the one that gives the outer layer its best-guess numbers and the one that builds an inner layer. Later the laying program ran once more in full.

**Result.** The first gave 412 of 453 equal files; the others were small notes that hold a random name. The two numbering programs gave 19 of 20 equal files, where the odd one holds the running time, and 14 of 14. In the full run 267 surfaces with 227.73 cm² came out exactly as before.

**Limits.** In the full run the inner surfaces differ, because their numbers had been updated in between. Programs that train a net are not covered: ours did not repeat exactly.

**For others.** Leave times and random names out of result files, then a second run can be compared byte by byte.

<a id="one-net-in-two-programs"></a>
### 8.38 One net in two programs gives the same map

*9 December 2026 · worked · counted: once*

**Question.** Does Argus V3 give the same map in two different programs that run it?

**What we did.** 467 sheets were read with both. At first the maps seemed to differ, so we compared them before and after a later step that blanks all px outside the sheet.

**Result.** Before that step the maps are the same (1.0 in the middle and at the lowest). After it the likeness falls to 0.836 in the middle. The blanking made the difference, not the net.

**Limits.** Both ran on the same Mac's graphics chip. Single answers of that chip can still go wrong now and then (see the lab notes).

**For others.** Compare raw maps, before any step that blanks or scales them.

<a id="the-same-training-twice-on-a-mac"></a>
### 8.39 The same training twice on a Mac's graphics chip

*9 December 2026 · did not work · counted: once*

**Question.** Does the same training give the same net twice on a Mac's graphics chip?

**What we did.** We trained our small net for links twice with the same program on the same data and compared the two files.

**Result.** The two nets were not equal, byte for byte.

**Limits.** One pair of trainings. How far the two nets differ in use was not measured.

**Later.** Later we found that reading is not always repeatable there either: 12 of 1,872 answers differed.

**For others.** Keep the trained file itself: on such a chip it cannot be made again exactly.

<a id="memory-for-the-winding-surface-net"></a>
### 8.40 Memory the public winding-surface net needs on a Mac

*9 to 10 December 2026 · worked in part · counted: once*

**Question.** Can the public winding-surface net run on a Mac?

**What we did.** The net (WSM, villa) splits a small block of the scan into 13,824 patches and compares all of them with each other at once. We ran it on a Mac's graphics chip as it is, and then with smaller blocks and this comparison done in parts.

**Result.** As it is, it asked for 50.5 GB and had to be stopped. With both changes it needed 11.70 GB in all, and still smaller parts did not lower that further. With a limit of 14 GB it then ran block by block over two larger boxes, 237 and 243 seconds, with a peak of 11.73 GB.

**Limits.** One Mac, one version of the net.

**For others.** Try the largest block on made-up data first and stop the run at a fixed memory limit.

<a id="catalogue-on-a-slow-line"></a>
### 8.41 A download that can't finish on slow lines

*14 December 2026 · worked · counted: once*

**Question.** Why does the list of scrolls never load on a slow line?

**What we did.** The reader stops a download after a fixed total time and then starts again from zero. We let the clock run only while nothing arrives.

**Result.** Loading the list from scratch took 5 min 36 s on our line and succeeded; the main version gives up at 60 s.

**Limits.** The fixes and their tests are in this repository, in the folder fixes-for-the-team-tools.

<a id="a-search-for-faults-in-the-tools"></a>
### 8.42 A search for faults in the team's programs

*14 December 2026 · worked in part · counted: once*

**Question.** Are there faults in the Challenge team's programs that a careful read and small tests bring to light?

**What we did.** We read the code for fitting, rendering and data access. A fault counted only with a test that fails on the main version and passes with our fix.

**Result.** Yes: 9 in the fitting programs, 4 in the data layer and 2 in the renderer had such a test at that point. Examples: a page past the end of an image stack reads as zeros without an error, and a failed render ends as if all were well.

**Limits.** Small made-up inputs only, no run on a scroll. The fixes and their tests are in this repository, in the folder fixes-for-the-team-tools.

<a id="count-close-points-faster"></a>
### 8.43 Counting close points between surfaces faster

*14 December 2026 · worked · counted: once*

**Question.** Can we count faster how many points of one surface lie near points of another?

**What we did.** The new program first throws out blocks that are surely too far or surely near, and measures distances only for the rest. We ran both programs on the same surfaces.

**Result.** It took 81 s instead of 1505 s, and the counts were the same to the last byte.

**Limits.** Two sets of surfaces on one busy computer.

**For others.** Settle the sure cases with rough boxes and keep the exact measure for the edge.

<a id="published-layers-cut-anew"></a>
### 8.44 Cutting a public sheet anew gives the published layers

*14 December 2026 · worked · counted: once*

**Question.** Can we cut the layers of a public sheet out of the scan so that they equal the published ones?

**What we did.** Our program takes a public mesh and the scan. We compared its layers with the published layers of the same sheet and corrected the place of the first point and of the first layer until they fitted.

**Result.** Yes: r 0.996 to 1.000. A mesh point is (px + 0.5) x 0.05, and layer k lies at k - 13.5 voxels along the normal of the coarse mesh.

**Limits.** Checked on public sheets of one kind of scan; other sheets may count otherwise.

**For others.** Half a px and half a layer matter: check your own cut against a published one first.

<a id="faster-patches-for-ink-reading"></a>
### 8.45 Loading patches faster for ink reading

*14 December 2026 · worked · counted: once*

**Question.** Can the loading of patches for the Challenge team's ink readers be made faster without changing them?

**What we did.** Each patch was copied three times. We copy it once, and compared times and contents pair by pair in four settings.

**Result.** Yes: the time fell to 0.61 to 0.65 of the old one, with bit-identical patches in all 24 pairs.

**Limits.** Only the loading was timed, on a busy Mac; a whole reading was not. The fixes and their tests are in this repository, in the folder fixes-for-the-team-tools.

<a id="test-of-the-winding-net-on-macs"></a>
### 8.46 Trying an open pull request for winding nets

*14 December 2026 · worked · counted: once*

**Question.** Does the Challenge team's winding net give the same answer on Apple chips with an open pull request (villa 2672)?

**What we did.** We ran the net on real slabs of PHerc 0826 on the processor and on the graphics chip.

**Result.** Yes: all 152 rays with crossings were identical, and a slab took 1.34 to 1.45 s on the chip.

**Limits.** One short fit gave the rays. The pull request is the work of its author.

<a id="same-training-on-another-card"></a>
### 8.47 Does one training end alike on two kinds of cards?

*21 December 2026 · worked in part · counted: once*

**Question.** Does the same training of a small reader end with the same loss on a free online graphics card as on another one?

**What we did.** Two starts were taught on both kinds of cards. The limit was the largest difference between starts on one kind of card.

**Result.** Nearly: one of four tests missed, a gap in the loss of .0050 against a limit of .0047.

**Limits.** Two starts. Whether the two readers mark the same ink was not asked.

<a id="faster-step-for-the-small-reader"></a>
### 8.48 A faster teaching step in PyTorch on a Mac

*22 December 2026 · worked · counted: once*

**Question.** Can our small reader learn faster on a Mac's graphics chip without another result?

**What we did.** Two ways were timed beside the old one: one setting that stops PyTorch's deterministic mode from filling new memory, and a rewritten step with the same sums in another order.

**Result.** Yes. The setting took a step from .634 to .534 s and gave the same weights bit for bit. The rewritten step took .378 s and followed the old lesson as closely as the old one follows itself after a nudge of one part in ten million.

**Limits.** One run each, one net, one Mac. The rewritten step was never used for a whole lesson.

**For others.** In PyTorch's deterministic mode switch off the filling of new memory, and never write with a mask on the chip: that cost 5.4 s a step instead of .03.

<a id="another-framework-on-the-mac"></a>
### 8.49 Apple's MLX instead of PyTorch

*22 December 2026 · did not work · counted: once*

**Question.** Does our reader learn faster on a Mac when its step is written in MLX, Apple's own framework?

**What we did.** We tried MLX: the same step was rewritten in it and held against the PyTorch one.

**Result.** Not in our hands. The numbers were equal, but a step took 1.68 s at best against .95 s, and memory went up to 27.5 GB.

**Limits.** One net, one Mac, a few hours of work. Our way of writing it may be the reason.

**For others.** Watch the memory from outside: the framework's own limit was no hard stop.

<a id="argus-v3-through-its-own-engine"></a>
### 8.50 Argus V3 through its own engine

*22 December 2026 · worked in part · counted: once*

**Question.** Does the engine that comes with Argus V3 give the same readings as our own slower way of running it?

**What we did.** Both ways read the same windows, whole ones and ones cut to the outlines of small pieces.

**Result.** On whole windows yes, and far faster: .8 s a map against about 44 s on the processor, with a difference of -.0005. On cut windows it passed only by a hair: other usual ranges reach -.034 to -.048, where -.03 was allowed.

**Limits.** One Mac, windows that had been used before.

**For others.** Look for a reader's own engine before you write one.

<a id="matrix-units-of-a-mac-chip"></a>
### 8.51 Do a Mac chip's matrix units speed up filters?

*22 December 2026 · worked in part · counted: once*

**Question.** Does half precision make a net's wide filters faster on a recent Mac, and must they be rewritten as matrix products for that?

**What we did.** We timed the two products of one block, forward and backward, on 4 crops, written as filters and as plain matrix products, in 32 and in 16 bit.

**Result.** It helped, and no rewriting was needed. Filters took 4.2 ms in 16 bit against 10.3 ms in 32 bit at a width of 224, and 9.6 against 28.9 ms at 448. Plain matrix products in 16 bit were slower, 5.9 and 11.3 ms.

**Limits.** One short run on one Mac, with one net's sizes. Which part of the chip did the work can't be seen.

**For others.** On this chip keep the filters and switch them to 16 bit; turning them into matrix products gains nothing.

<a id="how-fast-nets-learn-on-free-cards"></a>
### 8.52 How fast nets learn on free graphics cards

*22 December 2026 · worked in part · counted: once*

**Question.** How long do 1,000 steps take on a free online graphics card (T4), for small and large nets?

**What we did.** Four nets learned on made-up crops, in full and in half precision, on two such cards.

**Result.** A net of 34.5 million weights needs 10.3 minutes for 1,000 steps, in half precision 3.8. A small one of .52 million needs 4.7 and 2.0. The first quarter of an hour is 2 to 5 times slower.

**Limits.** Without loading and saving. In full precision a run doesn't repeat bit for bit on another of these T4 cards.

**For others.** Judge the speed of a training only after its first few hundred steps.

<a id="scoring-twice-but-faster"></a>
### 8.53 Reading every map twice, but faster

*22 December 2026 · worked in part · counted: once*

**Question.** If every map must be read twice because the graphics chip sometimes errs, can the two readings be made cheaper?

**What we did.** Part of the net was written in another form, tiles were read together, and cutting and saving ran beside the chip's work. One window was spoiled on purpose.

**Result.** Yes. Two readings of 88 windows took 75 and 79 s instead of 215 and 223 s, with a largest gap of 1.2e-5, and the spoiled window was found. A whole scoring gains about 1.4 times.

**Limits.** The old and the new way were not timed side by side. It finds spoiled maps; it doesn't cure the cause.

<a id="faster-reading-on-the-processor"></a>
### 8.54 Reading with a net on the processor, faster

*22 December 2026 · worked · counted: once*

**Question.** Can a net's reading on a Mac's processor be made faster with the same numbers?

**What we did.** The slow parts of the reading code were replaced by our own compiled ones and held against the old ones on two nets.

**Result.** Yes, about twice as fast, with the same numbers.

**Limits.** Only for the two nets it was tested with, on one Mac.

<a id="faster-teaching-step-on-a-mac"></a>
### 8.55 A faster teaching step on a Mac's graphics chip

*22 to 23 December 2026 · worked in part · counted: twice*

**Question.** How much faster can the same net learn on one Mac if only its arithmetic is arranged differently?

**What we did.** Three changes were timed with the old and the new form taking turns on the chip: numbers in half precision, neighbouring layers fused into one pass, and faster first filters. The net, its lessons and its saved states stayed the same.

**Result.** In a recount from the log the changes were worth 1.10, 1.12 and 1.10 times. Together a step ran about 1.35 times as fast, about .80 s with the chip to itself. The .60 s we aimed at was not reached.

**Limits.** One net on one Mac. Plain matrix products, more crops at once and leaving out waits brought nothing.

**For others.** Time two forms in turns on the same chip: by the clock one change once looked like 1.27 times, and it did not last.

<a id="from-points-to-pictures-in-one-command"></a>
### 8.56 From numbered points to flat pictures, one command

*22 to 23 December 2026 · worked · counted: once*

**Question.** Can one command turn numbered points of a scroll into flat sheets, pictures and meshes, and give the same bytes each time?

**What we did.** The whole way was put into one program and started from an empty folder, on PHerc 0211 and without any ink.

**Result.** Yes. It wrote 23 files in about 15 minutes, the same bytes as a day before.

**Limits.** Tried on one Mac only. We did not open its meshes in VC3D then, and the same bytes don't mean that the sheets are right.

**For others.** Let the whole way run from an empty folder early; that is how a broken step was found.

<a id="widening-a-trained-net"></a>
### 8.57 Making a trained net larger without changing its answers

*22 to 23 December 2026 · built, never tested · counted: once*

**Question.** Can a net that has begun to learn be made wider or deeper without starting again?

**What we did.** A program copies the weights into a larger net so that every answer stays the same, with or without the memory of the step rule.

**Result.** The self-tests passed, 11 of 11: a net made twice as wide gave the same answers within 1.3e-06. It was never used in the real lessons, so what size brings is open.

**Limits.** Tried on small made-up nets and on stored states only.

<a id="own-net-lector-on-engine"></a>
### 8.58 Our own net Lector did not pass on the engine

*22 to 23 December 2026 · did not work · counted: once*

**Question.** Does our own net Lector give right scores on the Neural Engine?

**What we did.** We built Lector in half precision and compared its scores with the ordinary run, place by place. Then we put the engine's roundings into the ordinary program one at a time, to find the cause of the one miss.

**Result.** One of 43 public places was off by .0023; the bar was .001. The roundings we tried explain 14 % of the miss, the rest has no known cause. Beside blank scan the numbers inside the net reach 52,885, and half precision ends at 65,504.

**Limits.** One version of the net; later ones were not tried.

**For others.** Look at the largest number inside a net before you turn it into half precision.

<a id="reading-without-storing"></a>
### 8.59 Reading a whole scroll without storing its layers

*23 December 2026 · worked · counted: once*

**Question.** Can a scroll be read on one Mac whose disks can't hold all its layers?

**What we did.** A chain of programs makes the layers of one sheet, reads them both ways round, keeps the ink map and deletes the layers. Any sheet can be made again.

**Result.** The ink map takes 2.6 MB a cm², the layers 26 MB. Our net Lector read 60 to 120 cm² an hour in three programs side by side, Atra v10 65 cm² an hour.

**Limits.** One Mac that had other work to do.

<a id="teaching-a-very-large-net-on-a-laptop"></a>
### 8.60 Teaching a very large net on a Mac

*23 December 2026 · worked · counted: once*

**Question.** Can a net of the size of the First Letters winner's be taught further on one Mac?

**What we did.** We wrote a trainer that starts from its public weights and tested it against slow, simple versions of every part, with planted faults.

**Result.** Yes: 223,355,921 weights, 15.5 to 15.9 s a step in half precision with 13.6 GB of memory. A lesson that is stopped and taken up again ends the same bit for bit on the processor.

**Limits.** The speed of one Mac. That such lessons make the net better is not shown.

<a id="winner-net-on-neural-engine"></a>
### 8.61 The First Letters winner's net on a Mac's Neural Engine

*23 December 2026 · worked · counted: once*

**Question.** Can the First Letters winner's public net (priyankaranke) run on the Neural Engine of a Mac and still give the same answers?

**What we did.** We rebuilt the net in half precision for the Neural Engine and compared its answers with the ordinary run on public windows of six scrolls. The program is public.

**Result.** The largest difference was .0032 of a chance of ink on 153 public windows. A window takes .17 to .19 s when nothing else uses the engine.

**Limits.** One Mac. One of the 72 windows with ink missed our own bar by .0001, so by that rule the first test was not passed.

Told at length on the page *neural-engine*.

<a id="two-builds-watch-each-other"></a>
### 8.62 Two builds of one net watch each other

*23 December 2026 · worked · counted: twice*

**Question.** Can we trust the Neural Engine of a Mac with our own ink reader Atra v10?

**What we did.** Two differently made half precision builds read every tile twice. Where the four answers lie too far apart, the ordinary program reads the tile on the processor. The bars were written down before the test.

**Result.** 101 of 137 public tiles were kept from the engine. The largest gap was .025 of a tile's spread (bar .05), and no score moved by more than .0007 (bar .001). With only two answers a tile, both builds had erred the same way on one tile of 60.

**Limits.** Errors that all four answers share can't be seen this way. One net and one Mac.

**For others.** A second build with other rounding shows errors that repeating the same build can't show.

<a id="a-lesson-on-tpu-chips-that-never-began"></a>
### 8.63 A lesson on TPU chips that never began

*23 to 24 December 2026 · stopped · counted: once*

**Question.** Can our reader's lesson go on, number for number, on the TPU chips of a free cloud service?

**What we did.** Net, step and picture changes were written anew for these chips and held against the PyTorch ones at home. In 32 bit a reading was off by at most 5e-6 log-odds.

**Result.** The lesson never began. The program had its machine for 73 to 79 minutes and stood still while loading its data, which took 104 to 141 s elsewhere. The cause isn't known, so nothing is known about the speed either.

**Limits.** One try. Our own loading program may be the reason.

**For others.** Let a program print a line and a clock before its data are in: ours printed nothing, and nobody saw it stand still.

<a id="two-machines-one-list"></a>
### 8.64 Two machines read one list, nothing read twice

*24 December 2026 · worked · counted: once*

**Question.** Can the Neural Engine and the graphics card work through one list of sheets without reading a sheet twice or losing one?

**What we did.** Our reading programs claim each sheet before they read it. We tested them on copies of the list and planted faults, one at a time, to see whether the tests notice.

**Result.** All 16 tests passed, and all 25 planted faults were seen.

**Limits.** Tested on copies; the reading itself has controls of its own.

**For others.** Plant a fault for every rule your program is meant to keep, and see that a test turns red.

<a id="inner-numbers-by-engine"></a>
### 8.65 A net's inner numbers, by engine and by card

*25 December 2026 · worked · counted: once*

**Question.** Do the numbers inside the First Letters winner's net (priyankaranke) come out the same on the Neural Engine as on the graphics card?

**What we did.** For crops of PHerc 0139 drawn by lot the engine gave the net's answer and its inner numbers. We held them against stored answers of the graphics card. The bars were filed before the engine had given a number.

**Result.** All 1,360 numbers held on 150 crops. The largest gap was 0.0071 of a number's own spread, and the answers differed by 0.014 log odds at most.

**Limits.** One scroll. For an earlier state of the same net the answer of a few crops moved much more, on both machines.

<a id="why-cutting-a-small-sheet-is-slow"></a>
### 8.66 Why cutting a small sheet is slow

*25 December 2026 · worked in part · counted: once*

**Question.** Why does it take minutes to lay and cut one small sheet from a public scan?

**What we did.** We timed 26 squares step by step and then changed how the pieces of the scan are asked for.

**Result.** The middle square took 438 s by the clock but only 59 s of computing; the rest was waiting, mostly for many small requests in a row. Asking for more pieces at once took one square from 338 to 216 s.

**Limits.** The change was timed on two squares only.

**For others.** Work out all pieces of the scan that a job needs and ask for them together.

<a id="one-setting-that-saves-memory"></a>
### 8.67 One setting that more than halves a program's memory

*25 to 26 December 2026 · worked · counted: once*

**Question.** Why did laying one small sheet need so much memory on a Mac?

**What we did.** We switched off the system's cache for large blocks (MallocLargeCache=0) and ran the same jobs again.

**Result.** The peak fell from 6.46 to 2.66 GB in one job and from 5.1 to 1.9 GB in another, and the results were the same.

**Limits.** macOS only, a few jobs of our own.

**For others.** Try this setting before you split a job.
