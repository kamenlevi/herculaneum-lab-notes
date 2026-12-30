# 11. Ink readers on joined strips

1 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 11.1 | [Teaching the link checker again for each region](#teach-the-checker-region-by-region) ◊ | In the harder test 1,729 wrong answers became 1,720, so nothing was gained. In the one region where errors fell sharply, from 590 to 51, the lesson with shuffled labels brought them down just as far, to 49. | did not work | once |

◊ "Right" means here: the same number as our own careful numbering. See the note on the [first page](README.md#how-to-read-it).

## The tests one by one

<a id="teach-the-checker-region-by-region"></a>
### 11.1 Teaching the link checker again for each region

*9 to 10 December 2026 · did not work · counted: once*

**Question.** Does the trained link checker get better if it is taught a little further on each region's own known ground?

**What we did.** We first tried it where the net hardly errs. Then we made a harder test in which it does err, by leaving out the near ground, and taught only its last layer. Beside each lesson ran one with shuffled labels, which cannot teach anything. The truth here is our own careful numbering.

**Result.** In the harder test 1,729 wrong answers became 1,720, so nothing was gained. In the one region where errors fell sharply, from 590 to 51, the lesson with shuffled labels brought them down just as far, to 49.

**Limits.** A small net, and errors planted by us.

**For others.** Always teach a twin with shuffled labels: without it we would have called this a success.
