# herculaneum-lab-notes

**What we learned about reading ink in scans of the Herculaneum scrolls: how much a strong reader really sees, what each change to a reader is worth, what
fools it, three small tools you can use at once, and 30 patches for the Challenge team's programs.**

![Share of the pixels that Argus V3 marks, by the strength of the ink](how-much-ink-is-seen/figures/ink_by_strength.png)

*A strong public ink reader on two scrolls it learned from, held against a finer scan. It marks 61 % of the strongest ink and 28 % of the faintest.*

## In plain words

**The problem.** Reading a rolled-up scroll takes programs that follow the papyrus and programs that find the ink. Some of them have faults, and the ink readers miss a lot.

**What we did, 21 November to 30 December 2026**

- We mended 27 faults in the Challenge team's own programs and added three improvements: 30 patches in all.
- We built three small tools. One moves ink labels back onto the ink. One runs the First Letters winner's reader fast on a Mac. One checks whether a find really looks like writing.
- We ran 366 tests about reading ink and wrote all of them down, the failed ones too.

**What the tests show**

- **Ink readers miss a lot.** On two scrolls a strong public reader marked about 40 % of the ink that a finer scan shows. Most of what it missed was faint ink.
- **Smooth papyrus can fool them.** Papyrus that we made very smooth, without any ink, looked like ink to the winner's reader.
- **Public ink labels can lie a little beside the ink.** Moving them back made a small reader a little better.
- **First finds often don't hold.** Places that looked like writing at first mostly didn't when we looked again at new places.

**Our verdict: the patches and tools can help people now. The research mostly shows what doesn't work.** We didn't make a better ink reader than the public ones, and we found no new letters ourselves. Many patches were tried with their own tests only, so try them before you rely on them.

**About PHerc 0211.** We looked for new writing on PHerc 0211 too and found none on our own sheets. Since 27 December there is much more to look at than what we read. Forrest's public unrolling lays PHerc 0211 below the reserved third as one strip, with [ink maps by three public readers](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc0211/segments/max-unroll-20261227-vctomo/ink/reader-v3-v4-studio/). Its maker writes that two stretches hold marks that look like writing, and that this is not checked. Our "not shown" speaks only of our own sheets and our own way of reading. It says nothing against those maps.

## What we found

| what holds | its limit | page |
|---|---|---|
| **A strong reader misses much of the ink, mostly the faint part.** Argus V3 marks about 40 % of the ink on two scrolls it learned from and 64 % on one that its maker's card says was not used. Letter-sized pieces are seen whole or missed whole. | One reader. "Ink" is what another network marks on a finer scan | [how-much-ink-is-seen](how-much-ink-is-seen) |
| **Three changes helped a small reader:** labels laid on the ink (+.020), a second scroll (+.032), holes left out of its averages (+.026). Two hundred times the weights made it worse (-.032). | One small net, one scroll. Our best reader stayed behind the First Letters winner's | [own-readers](own-readers) |
| **Papyrus can sound like ink.** Bare papyrus that we made very smooth, without any ink, gets .77 [.49, 1.13] of what the skin of real ink is worth to the winner's net. | 13 strokes, one scroll, and we made it smooth ourselves | [ink-lookalikes](ink-lookalikes) |
| **Public ink labels lie up to 9 px beside the ink.** Moved back, they took a small reader from .683 to .703 (.5 is guessing). | One scroll. The shift was first published by evilaliv3 | [label-shift](label-shift) |
| **Three ways to a false find, and how to catch each:** a row finder that makes its own peak, judges who fail on known writing, two nets that share cracks. | From our looks at PHerc 0211; the last covered 401 cm² and showed no new writing on those sheets | [looking-for-rows](looking-for-rows) |
| **First signs that didn't come back.** Five weeks on six scrolls, each question with its number. | "Not shown" doesn't mean that a scroll is blank. It speaks only of our own sheets | [REPORT.md](REPORT.md) |
| **30 patches for the Challenge team's own programs:** 27 faults mended, one new option, two ways to run faster. | For one version of 14 December 2026. We could not build all of VC3D, so nobody has run them all together | [fixes-for-the-team-tools](fixes-for-the-team-tools) |
| **366 tests with their questions, results and limits.** 46 worked, 132 worked in part, 78 did not work, 74 showed nothing sure. | Most were counted once | [all-tests](all-tests) |

Made ink, and what it teaches a reader, is in [synthetic-ink](https://github.com/kamenlevi/synthetic-ink). The way from one traced sheet to the next is in [sheet-step](https://github.com/kamenlevi/sheet-step).
598 more tests, about unrolling and about the scans themselves, are in [unrolling-studies](unrolling-studies).

## The tools

| tool | without | with |
|---|---|---|
| **[label-shift](label-shift)** moves public ink labels back onto the ink. A small reader on PHerc 0814, .5 is guessing: | .683 | .703, +.020 [+.006, +.034]; for faint letters alone not settled |
| **[neural-engine](neural-engine)** runs the First Letters winner's public net on a Mac's Neural Engine. One window of 128 px: | 7 to 17 s, PyTorch on one processor thread | .17 to .35 s, chances within .0034 on 93 windows |
| **[blind-check](blind-check)** asks whether your ink map looks like writing to somebody who doesn't know what they see. Marks near the published lines of PHerc 0211: | "7 of 22 look like writing" | 4 of 43 on new places, 4 of 35 on bare papyrus: not shown |

And a yardstick: [`ink_yardstick.py`](how-much-ink-is-seen/programs/ink_yardstick.py) holds any ink map against a finer one, with a made-up example.

What a pile of `blind-check` looks like (made-up strokes and made-up papyrus):

![A sheet of twelve squares](figures/blind_sheet_made_up.png)

## Try it in five minutes

```
python3 -m venv venv && . venv/bin/activate
pip install -r requirements.txt
sh examples/run_all.sh
python -m unittest discover tests
```

This needs no scan and no weights, and takes under two minutes once the packages are installed. All its pictures are made up by the program.
The Neural Engine part needs a Mac and `pip install torch coremltools`; without them it is left out.

## What it doesn't do

- It shows no writing and does not say that any scroll is blank.
- `blind-check` measures judges, not ink. It needs bare papyrus and known letters that you supply.
- `label-shift` was checked on pictures for PHerc 0139 only; for the other scrolls it rests on the public meshes. Its gain comes from one small reader with
  three starts, on letters that had been scored before.
- `neural-engine` was timed on one Mac, and not against its graphics chip, which may well be as fast.

## How it was tested

Every page says itself how its numbers were counted, and how often. Those of [REPORT.md](REPORT.md) were counted at least twice by separate programs, most of them
after question and bar had been fixed. The three tools have tests (`tests/`); `label-shift` and the net in PyTorch are checked against the plain definition, and
the statistics against a full count of all cases. The programs inside the page folders show how a number was made; most need data that isn't here.

## Data, licences, credits

- Code and text: MIT, see [LICENSE](LICENSE). No scan, label or weight is in this repository. The pictures and data of [ink-lookalikes](ink-lookalikes) have their own terms, named there.
- Scans, surfaces and public ink labels: [Vesuvius Challenge open data](https://scrollprize.org/data); EduceLab, University of Kentucky, and partners. They have their own licences.
- The First Letters winner's net: priyankaranke, [vesuvius-studio-multiscroll-cpt](https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt), loaded from there. Argus V3: ruiconte, [ink-swarm](https://github.com/ruiconte/ink-swarm) and [argus-v3](https://huggingface.co/ruiconte/argus-v3).
- Reader V3 and V4: Domenico Russo, [reader-v3](https://huggingface.co/domenicor046/reader-v3). A public offshoot of Reader V3: broekzak, [reader-v3-DR_SL_5050](https://huggingface.co/broekzak/reader-v3-DR_SL_5050), MIT.
- Some of our nets began from Argus V3, from Reader V3 or from the First Letters winner's net.
- The programs that our patches mend: the Vesuvius Challenge team and the people who work on [ScrollPrize/villa](https://github.com/ScrollPrize/villa), MIT.
- The label shift and its cause: evilaliv3, [villa issue 2243](https://github.com/ScrollPrize/villa/issues/2243).
- AI models (Claude) wrote the programs, judged the pictures and drafted the texts, under a person's direction.
