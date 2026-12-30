# 9. Depth and surfaces

6 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 9.1 | [Focusing a surface by sharpness](#focusing-by-sharpness) | No: 51.0 % within three voxels, shuffled values gave 53.5 %, and the unmoved surface had 77.8 %. | did not work | once |
| 9.2 | [Are silent areas laid as cleanly as known writing?](#are-new-areas-laid-as-cleanly) | Only 24 of 53 new areas are laid like the known ones; we had expected about 75 %. In 20 areas the next turn is too near, in 19 the surface jumps too often. After cutting the surfaces where they jump it was 32 of 53. | worked in part | once |
| 9.3 | [Do our pieces of PHerc 0211 need moving?](#do-our-pieces-need-moving) | Hardly any does: of 906 pieces only 2 moved by over 4 voxels on more than a quarter of their area. On the thin strips 7.8 % of the area moved that far, on longer pieces 0.7 %. | worked in part | once |
| 9.4 | [Do failed sheets just lie too high or too low?](#do-failed-sheets-lie-too-high) | No. None passed the bar of .667 that had not passed before; the best rose from .29 to .62. The fields fit their near neighbours, but not the square as a whole, as in a sheet that wanders through the layers. | did not work | once |
| 9.5 | [Does a faint scan fool our depth measure?](#faint-layers-and-the-depth-measure) | No. 16 of 16 good sheets still passed. With only a share of 0.2 of the true layers left, 13 of 16 did. | worked in part | once |
| 9.6 | [Is ink lost where our depth measure says no?](#when-the-depth-measure-says-no) | Not worse. It ranked .9452 of the pairs rightly on refused squares and .9175 on accepted ones. So a no of this measure is no sign that ink is lost. | worked in part | once |

## The tests one by one

<a id="focusing-by-sharpness"></a>
### 9.1 Focusing a surface by sharpness

*25 November 2026 · did not work · counted: once*

**Question.** Can a surface find its sheet as a camera does, by moving to where the picture is crispest?

**What we did.** Each part of our surface on PHerc 0343 was moved to the sharpest depth. The control used shuffled values.

**Result.** No: 51.0 % within three voxels, shuffled values gave 53.5 %, and the unmoved surface had 77.8 %.

**Limits.** Measured against one published sheet of PHerc 0343.

<a id="are-new-areas-laid-as-cleanly"></a>
### 9.2 Are silent areas laid as cleanly as known writing?

*14 December 2026 · worked in part · counted: once*

**Question.** Where the readers saw nothing, does our surface at least lie as cleanly as on the published writing?

**What we did.** Without any ink map we measured in every area how near the next turn is, how often the surface jumps, and how well it follows the surface map. The areas with published writing gave the limits.

**Result.** Only 24 of 53 new areas are laid like the known ones; we had expected about 75 %. In 20 areas the next turn is too near, in 19 the surface jumps too often. After cutting the surfaces where they jump it was 32 of 53.

**Limits.** Only a handful of known areas set the limits, so 'not like them' is said too often.

**For others.** Before you call papyrus silent, check that the surface there is as good as where you can read.

<a id="do-our-pieces-need-moving"></a>
### 9.3 Do our pieces of PHerc 0211 need moving?

*22 December 2026 · worked in part · counted: once*

**Question.** How far do our traced pieces of PHerc 0211 lie beside the ridge of the surface map?

**What we did.** We moved the pieces that we use for reading onto the ridge and measured how much of each moved.

**Result.** Hardly any does: of 906 pieces only 2 moved by over 4 voxels on more than a quarter of their area. On the thin strips 7.8 % of the area moved that far, on longer pieces 0.7 %.

**Limits.** The pieces were traced on the same map that judges them here, so a wrong layer in the map stays unseen.

**For others.** Pieces traced on a surface map need no second placing on the same map.

<a id="do-failed-sheets-lie-too-high"></a>
### 9.4 Do failed sheets just lie too high or too low?

*25 December 2026 · did not work · counted: once*

**Question.** Can a smooth shift put sheets that our program laid badly back onto the papyrus?

**What we did.** For twelve squares on PHerc 0358, 0826 and 0813 we looked for the best smooth shift on one half of the fields and tested it on the other half.

**Result.** No. None passed the bar of .667 that had not passed before; the best rose from .29 to .62. The fields fit their near neighbours, but not the square as a whole, as in a sheet that wanders through the layers.

**Limits.** A shift of more than 12 voxels would not have been found.

**Later.** The measure behind this was then found to say no to good sheets as well.

**For others.** Look for an error that changes from field to field, not for one wrong depth.

<a id="faint-layers-and-the-depth-measure"></a>
### 9.5 Does a faint scan fool our depth measure?

*25 December 2026 · worked in part · counted: once*

**Question.** Does our measure of a well laid sheet fail on other scrolls only because their layers are fainter?

**What we did.** Good sheets of PHerc 0139 were mixed with papyrus emptied of its layers until they were as faint as those of the other scrolls, and measured again. The rule was written before.

**Result.** No. 16 of 16 good sheets still passed. With only a share of 0.2 of the true layers left, 13 of 16 did.

**Limits.** It speaks of faintness alone, not of layers that are crumpled, fused or closer together.

<a id="when-the-depth-measure-says-no"></a>
### 9.6 Is ink lost where our depth measure says no?

*25 December 2026 · worked in part · counted: once*

**Question.** Our measure calls some sheets badly laid: does a net really read known ink worse there?

**What we did.** On squares of PHerc 0009B and 0841 with known ink we compared how well the First Letters winner's net reads those that the measure accepts and those that it refuses.

**Result.** Not worse. It ranked .9452 of the pairs rightly on refused squares and .9175 on accepted ones. So a no of this measure is no sign that ink is lost.

**Limits.** Few squares, and the net had learned both scrolls.

**For others.** Hold a measure of good sheets against known ink before you throw sheets away by it.
