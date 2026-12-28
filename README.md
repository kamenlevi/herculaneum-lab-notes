# herculaneum-lab-notes

**An honest record of five weeks of looking for ink in PHerc 0211 and five other Herculaneum scrolls, with three small programs you can use at once.**
We found no new letters. What we can offer is what we tried, what failed when we repeated it, and the tools that told us so.

![A first sign that did not come back](figures/first_sign.png)

*Near the published lines of PHerc 0211, blind judges first marked 7 of 22 places as writing-like. On 43 new places they marked no more than on
papyrus taken as bare. Without the repeat we would have believed the left picture.*

- **[REPORT.md](REPORT.md)**: the report, about four pages. Start here.
- **[blind-check](blind-check)**: does your ink map look like writing to somebody who doesn't know what they are looking at?
- **[neural-engine](neural-engine)**: the First Letters winner's public net on a Mac's Neural Engine.
- **[label-shift](label-shift)**: moves public ink labels, which lie up to 9 px beside the ink, back onto it.

## Try it in five minutes

```
python3 -m venv venv && . venv/bin/activate
pip install -r requirements.txt
sh examples/run_all.sh
python -m unittest discover tests
```

This needs no scan and no weights, and takes under two minutes once the packages are installed. All its pictures are made up by the program.
The Neural Engine part needs a Mac and `pip install torch coremltools`; without them it is left out.

## Side by side

| | without | with |
|---|---|---|
| **blind-check**: marks near the published lines | "7 of 22 look like writing" | 4 of 43 on new places, 4 of 35 on bare papyrus: not shown |
| **label-shift**: small reader on PHerc 0814, .5 is guessing | .683 | .703, +.020 [+.006, +.034]; for faint letters alone not settled |
| **neural-engine**: one window of 128 px | 7 to 17 s, PyTorch on one processor thread | .17 to .35 s, chances within .0034 on 93 windows |

What a pile of `blind-check` looks like (made-up strokes and made-up papyrus):

![A sheet of twelve squares](figures/blind_sheet_made_up.png)

## What it doesn't do

- It shows no writing and does not say that any scroll is blank.
- `blind-check` measures judges, not ink. It needs bare papyrus and known letters that you supply.
- `label-shift` was checked on pictures for PHerc 0139 only; for the other scrolls it rests on the public meshes.
- The gain of .020 comes from one small reader with three starts, on letters that had been scored before.
- `neural-engine` was timed on one Mac, and not against its graphics chip.

## How it was tested

The numbers of the report were counted at least twice by separate programs, most of them after question and bar had been fixed. The programs have
tests (`tests/`); `label-shift` and the net in PyTorch are checked against the plain definition, and the statistics against a full count of all cases.

## Data, licences, credits

- Code and text: MIT, see [LICENSE](LICENSE). No scan, label or weight is in this repository.
- Scans, surfaces and public ink labels: [Vesuvius Challenge open data](https://scrollprize.org/data); EduceLab, University of Kentucky, and partners. They have their own licences.
- The First Letters winner's net: priyankaranke, [vesuvius-studio-multiscroll-cpt](https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt), loaded from there.
- The label shift and its cause: evilaliv3, [villa issue 2243](https://github.com/ScrollPrize/villa/issues/2243).
- AI models (Claude) wrote the programs, judged the pictures and drafted the texts, under a person's direction.
