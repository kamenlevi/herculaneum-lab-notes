# Unrolling studies: every test, good and bad

**The best thing that came out of them is a tool with its own page: [sheet-step](https://github.com/kamenlevi/sheet-step) lays the next sheets beside a traced one.** A page of its own here: [which scroll looks looser in the scan?](which-scroll-looks-looser)

598 tests from 21 November to 30 December 2026, each with its question, what came out and what it can't show. 11 worked, 206 worked in part, 43 showed nothing sure, 297 did not work, 21 were faulty tests, 6 were built and never tested, 14 were stopped.

We put them here so that nobody has to try the same thing blindly again.

## The topics

| | Topic | Tests | worked | in part | did not work or not shown |
|---|---|---|---|---|---|
| 1 | [Tracing sheets](tracing-sheets.md) | 64 | 1 | 34 | 27 |
| 2 | [Counting turns](counting-turns.md) | 186 | 4 | 43 | 134 |
| 3 | [Folds and touching sheets](folds-and-touching-sheets.md) | 79 | 0 | 14 | 62 |
| 4 | [Links between pieces](links-between-pieces.md) | 59 | 0 | 21 | 37 |
| 5 | [Surface maps and nets](surface-maps-and-nets.md) | 30 | 2 | 7 | 18 |
| 6 | [Laying and joining](laying-and-joining.md) | 44 | 3 | 22 | 15 |
| 7 | [Checks: how do you know that a number is right?](judges-and-checks.md) | 77 | 1 | 27 | 32 |
| 8 | [The scan itself](the-scan-itself.md) | 31 | 0 | 18 | 9 |
| 9 | [Depth and surfaces](depth-and-surfaces.md) | 6 | 0 | 4 | 2 |
| 10 | [Labels](labels.md) | 2 | 0 | 0 | 1 |
| 11 | [Ink readers on joined strips](readers-and-lessons.md) | 1 | 0 | 0 | 1 |
| 12 | [Data and surveys](data-and-surveys.md) | 19 | 0 | 16 | 2 |

## Where to start

The ones that may save you the most time:

- [A dark valley in the scan means the next turn](counting-turns.md#a-dark-valley-means-the-next-turn)
- [Two separate starts give two different counts](counting-turns.md#two-starts-two-answers)
- [One surface in the middle of a wide band](surface-maps-and-nets.md#one-surface-for-a-wide-band)
- [Follow only pieces that lie on each other](links-between-pieces.md#follow-contacts-only)
- [Do two surface maps give the same numbers?](counting-turns.md#do-two-maps-give-the-same-numbers)
- [A numbering that agrees with itself and is worse](counting-turns.md#numbers-that-agree-and-are-worse)
- [No flag is not the same as a pass](judges-and-checks.md#no-flag-is-not-a-pass)
- [A test inside known ground flatters the numbers outside](judges-and-checks.md#a-test-inside-known-ground)
- [Copying numbers along rays](counting-turns.md#copying-numbers-along-rays)
- [Missing pieces of a scan that read as air](the-scan-itself.md#missing-pieces-that-read-as-air)
- [Is it the coarse scan or real contact?](the-scan-itself.md#coarse-scan-or-real-contact)
- [Teaching the link checker again for each region](readers-and-lessons.md#teach-the-checker-region-by-region)
- [Teaching a net to say "neither"](surface-maps-and-nets.md#teaching-a-net-to-say-neither)
- [Can a program notice that its sheet has slipped?](judges-and-checks.md#can-a-program-notice-a-slip)
- [How often do our surfaces hop to the next sheet?](judges-and-checks.md#how-often-do-our-surfaces-hop)

## How to read it

- **Outcome** is about the question that was asked. "Worked" needs a bar that was written down before and met on places kept back, or a tool that runs. "Worked in part" is less than that. "Not shown" means that the test could not tell; it does not mean no.
- **Counted** says how far to trust it: *twice* means that a second count came out the same; a *first look* had no question and bar written before; *withdrawn* and *void* mean: don't use the number, read why.
- Square brackets are ranges, 95 % unless a record says otherwise. .5 is guessing where a score is meant.
- Ink labels used before 22 December lay up to 9 px beside the ink.
- Areas from before 28 December are by an older measure.
- **Practice places** are ground on which a rule was built; test places were kept back until the rule was fixed.
- **◊ Right means: the same number as our own careful numbering; no outside key exists.** On 15 December 742,086 of its 6,600,951 points were taken back; tests from before that day were not scored again unless their record says so.
- **PHerc 0211:** since 27 December there is a public strip of it with one count of turns ([community upload](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc0211/segments/max-unroll-20261227-vctomo/), made with version 3 of the Challenge team's Winding Surface Model). These tests were made without it, and we have not compared our numbers with it.

**Left out:** tests on papyrus that we keep aside for later, readings by a person, signs that nobody has tested again, one lane whose program had seen hidden answers, and a few early tries whose notes are too short to be sure of. The list goes on: work on these scrolls has not ended.

The same records for programs: [tests.json](tests.json).
