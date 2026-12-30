# ink-lookalikes

**What does a strong public ink network answer to, besides ink? To papyrus that we made very smooth, for one.**

![Real ink, bare papyrus, the same papyrus made smooth, and the network's answer to each](figures/side_by_side.png)

*The first five of the shipped places, not picked. Grey: one layer of the scan. Colour: what the network says. In the third pair there is no ink; we only made the surface smooth inside the outline of a pen stroke. That woke the network on three of these five places.*

People hunt for letters in the Herculaneum scrolls with ink networks. A bright spot on a network's map looks like proof. We asked the network behind the First Letters submission of 28 October 2026 about papyrus on which we knew what we had done.

- **Bare papyrus that we made completely smooth, without any ink, gets 77 of 100** of what the skin of real ink is worth to the network, on the 13 strokes you can check here. In the whole test, on 18 strokes, it was 85.
- **Made only as smooth as real ink leaves it, it gets 0 or 1 of 100.** So a little smoothing doesn't fool the network. Extreme smoothing does.
- **45 of 397 blank pieces** (.9 mm wide) hold a spot that the network takes for ink.

**What it means if you hunt letters:** a loud spot on a smooth, torn or flaked patch is no second witness. "The network is loud" and "the surface looks different there" are one reason, not two. The shape of letters and lines has to decide.

## Run it

```
pip install -r requirements.txt
python -m lookalikes smooth
python -m lookalikes skin
```

Both count the column "13 shipped strokes" below again, in a few seconds, from the stored answers. No download.

To ask the network itself (needs `pip install torch`, fetches 0.9 GB once from the maker's release, uses about 5 GB of memory, about 6 seconds a crop on one core):

```
python -m lookalikes ask --places 1 2
```

It prints the new answer beside the one in this report. The four crops of place 1 and the four of place 2 agreed within .002 at every pixel.

## Results

![Shares of the gap](figures/shares.png)

**How it is counted.** The test was made on 18 real strokes of PHerc 0139, on five windings (23, 34, 47, 51, 53) that the network had not trained on. The bare papyrus comes from four of the same windings. The network has trained on 27 other windings of this scroll, so the scroll itself is not new to it. For each we took off the outer 25 um and put the skin of bare papyrus there. The network's answer fell by 1.69 [1.21, 2.17] log odds. That fall is the *gap*: what the skin of real ink is worth to this network. Everything else is a share of it. In brackets: 95 % range.

Five of the 18 strokes can't be shipped, because they lie next to papyrus that we keep unseen for later tests. So there are two columns: the 13 strokes that anybody can count again, and the whole test as it was made. The 13 were counted afterwards. They say the same with somewhat other numbers. Each range is the wider of two: windows drawn again, and, for the smoothed papyrus, bare pieces drawn again.

| what the network was shown | ink in it? | 13 shipped strokes | all 18 strokes |
|---|---|---|---|
| the gap itself, log odds | | 1.81 [1.20, 2.43] | 1.69 [1.21, 2.17] |
| **Test 1: smoothing** | | | |
| bare papyrus made wholly even inside a stroke's outline, no matter added or taken | no | **.77** [.49, 1.13] | .85 [.57, 1.12] |
| bare papyrus made as even as real ink leaves it | no | **.00** [.00, .01] | .01 [.00, .01] |
| **Test 2: which part of ink's skin does it hear?** | | | |
| the stroke keeps only the relief of its skin (where matter ends) | in part | **.51** [.33, .69] | .45 [.30, .60] |
| the stroke keeps only the density of its skin (how much matter there is) | in part | **.13** [.06, .22] | .18 [.10, .29] |
| the stroke gets a wholly even skin instead, without ink | no | **.80** [.51, 1.18] | .84 [.57, 1.13] |
| the whole skin of real ink, laid on other bare papyrus | yes | **.41** [.22, .63] | .51 [.31, .78] |
| the skin of bare papyrus, laid on other bare papyrus | no | **.02** [-.02, .06] | .02 [-.01, .05] |

The last row is the control: cutting and laying alone wakes nothing. So of the two parts of ink's skin, the network hears the **shape** more than the density. But "it hears the shape" doesn't mean "it hears ink": an even skin without ink is as loud as all of this. And ink's skin, moved to other papyrus, keeps only about half of its voice (.41 on the 13, .51 on all). We don't know what takes the other half: the papyrus, the place, or the moving.

**Torn skin.** In another test, on 20 other windows, we tore flakes out of bare papyrus, in the shape in which ink cracks, and laid no ink. That brought about .25 of the answer to real ink. This test is not shipped.

**Blank pieces.** 397 pieces of .9 mm by lot, where the public ink map shows no ink. On 45 of them the network marks a spot of 900 pixels or more (about .08 mm2) at a chance of ink of .45 or higher. Some of these may hold ink that the map missed.

## What it doesn't show

- It is **one network and one scroll**. Other networks may be fooled by other things.
- 18 strokes are few, and the ranges are wide. .85 could be .57, and on the 13 shipped strokes .77 could be .49.
- Smooth papyrus was **made by us**. It is not shown that natural smooth papyrus fools the network.
- The pictures show it too: the smoothing woke the network clearly on some places and hardly on others.
- It says nothing against the network's maps as a whole. It reads real ink well on this scroll. It says only that a single spot is weak evidence.
- The real strokes and the blank pieces come from public ink maps, and those were made by ink networks, not by a person's eye.
- It says nothing about writing in any scroll.

## How it was done

The changes were made in a scan of 2.4 um of the same papyrus, in a skin from 25 um under the surface to 30 um above it. Only the **change** was then passed through the response of the 9.4 um scan and added to the real 9.4 um greys. So the rest of each crop keeps its bytes. The question, the arms and the bars were written down before the network was asked, and each test was counted once.

One correction belongs here. In a first count the outlines lay 3 to 34 pixels beside the ink. Both tests were done again with the right outlines; only those numbers stand here.

**What is shipped:** 180 crops as the network read them (`data/crops.npz`), from 13 strokes; one bare host is left out for the same reason as the five strokes, its answers (`data/answers.npz`), and the mean answer inside and outside the outline for every arm of the 13 strokes (`data/scores.tsv`). The outlines come from the public ink maps and are not shipped. So you can check the shares from the scores, and the answers from the crops, but not the step between. The 397 blank pieces and the program that made the changes are not shipped either.

`python tests/test_lookalikes.py` checks that the counts give the numbers above. `python figures/make_figures.py` draws both pictures again.

## Data, licences, credits

- **Code:** MIT, see `LICENSE`.
- **`data/`:** crops of 128 x 128 pixels and 16 layers from PHerc 0139, scan 20250728140407, 9.362 um. Vesuvius Challenge data, **CC BY-NC 4.0**. The changed crops are ours, under the same licence.
- **The network:** `studio-softloss-20261023` by Priyank Aranke, from [vesuvius-studio-multiscroll-cpt](https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt). Code MIT, weights CC BY-NC 4.0. `lookalikes/model.py` follows the maker's `model.py`. No weights are in this package; they come from the maker's own release.
- **Scans, segments and ink maps:** the [Vesuvius Challenge](https://scrollprize.org) and the teams behind its open data.
- Code, tests and text were written with the help of AI, under a person's direction.
