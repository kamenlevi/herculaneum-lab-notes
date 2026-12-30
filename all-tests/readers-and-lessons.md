# 2. Ink readers and their lessons

103 tests. [All topics](README.md)

| | Test | What came out | Outcome | Counted |
|---|---|---|---|---|
| 2.1 | [A score for rows of letter-sized blobs](#a-score-for-rows-of-blobs) | No: it put 0.33, 0.00 and 0.20 of the known windows near the top, plain strength 0.67, 0.60 and 0.40. It mostly measured how large a window was. | did not work | once |
| 2.2 | [A small net for the shape of letters](#a-small-net-for-letter-shapes) | No: on PHerc 0343 it reached 0.65, the plain strength of the marks 0.81. On the other scroll it was no better either. | did not work | once |
| 2.3 | [Mixing several public readers](#mixing-public-readers) | No gain that we could measure. Reader V3 alone had a median of 0.933 for telling ink from papyrus. | did not work | once |
| 2.4 | [Can a simple measure see known rows?](#a-simple-measure-for-rows) | With Reader V3 clearly: 3.75 against 0.07 turned back on PHerc 0343, and 3.58 against 0.62 on PHerc 0211. Argus V3 saw them clearly on PHerc 0211 but only faintly on PHerc 0343: 1.64 against 0.57. | worked in part | first look |
| 2.5 | [A reader taught further forgets which side is up](#taught-reader-forgets-which-side-is-up) | After the plain lesson the right order had only 2.3 times as many marks as the turned one; before it, 9.0 times. With the turned pieces in the lesson it stayed at 9.15. That the taught reader sees more ink is not shown. | worked in part | once |
| 2.6 | [An ink reader taught on its own answers](#own-reader-taught-on-its-own-answers) | It became noisier: it marked 9.00 % of the empty pixels, against 0.62 % before, and 9.27 % of the places chosen as empty, where 1 % was the limit. It was dropped. | did not work | once |
| 2.7 | [A loop in which the reader picks its lessons](#a-reader-that-picks-its-own-lessons) | Not one place passed the rules, so there was nothing to train on and the loop never began. | stopped | once |
| 2.8 | [A reader prints its own grid on empty input](#reader-prints-its-own-grid) | The maps repeat every 192 px, the step of the reader's own windows (likeness 0.62 to 0.66 for Argus V3). The first step of our row test took this pattern for rows; only the comparison with turned layers gave it away. | worked in part | once |
| 2.9 | [An ink reader shown what is not ink](#own-reader-shown-what-is-not-ink) | None passed. The last one still marked 1.69 % of the places chosen as empty, where 1 % was the limit. On layers with inverted grey values it marked 11.2 %, against 5.9 % before the training. | did not work | once |
| 2.10 | [An ink reader taught on public ink labels first](#own-reader-public-labels-first) | It failed. On layers with inverted grey values it marked 15.0 %, against 5.9 % for the reader it came from, and on places chosen as empty 4.69 %, where 1 % was the limit. | did not work | once |
| 2.11 | [Further lessons for our reader Atra](#atra-further-lessons) | Nothing shown. Against Argus V3 the front gained 0.130 on the reversed order, and 0.30 had been asked for. Version v7 was best after 750 of 4,000 steps; more lessons did not help. | not shown | once |
| 2.12 | [Reading a sheet a little larger: the gain vanished](#reading-at-another-size) | The gain did not hold: on 3 other strips the ratio rose on two and fell on one. On the first sheet it had fallen from 0.59 to 0.17. | did not work | once |
| 2.13 | [An ink net that keeps the depth to the end](#ink-net-that-keeps-the-depth) | No. One of the two nets called 0.94 of bare papyrus and air ink. The maps of the other agreed less on two tracings of the same place, a correlation of 0.790 against 0.942 for Argus V3 (ruiconte). | did not work | once |
| 2.14 | [Averaging two readers: more agreement, more false rows](#average-of-two-readers) | It missed the bar on both. The traces agreed a little better, but the row test then passed 11 times on maps without ink, against 2 for Argus V3 alone. | did not work | once |
| 2.15 | [Labels that two traces agree on, with fake ink](#labels-from-two-traces) | It missed the bar both ways. On the sheet with the published lines the traces agreed at 0.9082 where Argus V3 alone has 0.9415, rows were found in 53 pieces and before in 67, and maps without ink passed more often. | did not work | once |
| 2.16 | [Taught at one place, asked at another: worse](#taught-at-one-place-asked-at-another) | Worse both times. The agreement fell from 0.9321 to 0.8961 and from 0.9415 to 0.8354. On the sheet with the published lines rows were found in 50 pieces and before in 67. | did not work | once |
| 2.17 | [Argus V3 with extra lessons on PHerc 0211](#argus-v3-with-lessons-on-0211) | Nothing shown: after the lessons the lead over the turned backs was 12 sheets, before them 19. | not shown | once |
| 2.18 | [Argus V3 taught further with a finer teacher](#argus-v3-with-a-finer-teacher) | It found 36.7 % of the ink after the lessons and 37.9 % before: no gain. | did not work | once |
| 2.19 | [Other public readers and mixtures on the same windows](#other-public-readers-on-the-same-windows) | In our hands they found 5.1, 15.9 and 18.0 points less ink than Argus V3 with its 42.1 %, and no mixture found more. So these readers don't show that the limit lies in the choice of the net. | did not work | once |
| 2.20 | [A mixture of readers from a second program](#a-mixture-of-six-readers) | It was not run. | built, never tested | first look |
| 2.21 | [A search for better reader settings, void](#a-series-that-had-seen-answers) | Void. The series had read answers that it should not have seen, so none of its results count. | test was faulty | void |
| 2.22 | [Marks on one sheet don't find another](#one-sheet-does-not-find-another) | All 8 failed. The windows of the other sheet ranked at or below the middle, 0.16 to 0.66 where one half is guessing, and none came into the top 5 %. | did not work | once |
| 2.23 | [The same question with a deep net](#the-same-question-with-a-deep-net) | No. One way round the windows of the other sheet ranked at 0.334, the other way at 0.619, where one half is guessing. The better number was no better than with turned layers. | did not work | once |
| 2.24 | [A learning part in front of the reader](#a-part-in-front-of-the-reader) | On public papyrus the reader then found 8.42 points less ink, and on PHerc 0211 its answers became flat. We dropped it. | did not work | once |
| 2.25 | [A net that reads the volume without sheets](#reader-without-sheets) | Far too weak: .085 of the ink found, Argus V3 .523 on the same windows. | did not work | once |
| 2.26 | [A rule of what strokes look like](#rule-of-what-strokes-look-like) | No gain: the change in ink found lies between -0.5 and +0.2 points. | did not work | twice |
| 2.27 | [A wider view on top of the reader](#a-wider-view-for-the-reader) | It found 2.02 points less [-4.95, +0.29], so nothing was gained. | did not work | once |
| 2.28 | [At which width does a reader's map hold ink?](#width-at-which-the-map-speaks) | By its broad forms. Blurred over 32 px the map still ranks 0.77 of the pairs rightly, against 0.798 untouched. With only the detail finer than 8 px left it is 0.66, where one half is guessing. | worked in part | first look |
| 2.29 | [Can the ink be unmixed from three readers' maps?](#unmixing-three-readers) | On published writing the separated source stood 3.415 above its scrambled copy, the best single reader 3.297, so hardly more. On the new areas the best value was 1.35 and the bar 3.24: not shown. | not shown | once |
| 2.30 | [Does missed ink leave a trace in the map?](#trace-under-missed-ink) | A weak one: along the true strokes it is higher on 27 of 39 missed pieces (0.69 [0.61, 0.84]), where guessing gives half. For missed pieces in faint ink it is 15 of 25, which may be luck. | worked in part | twice |
| 2.31 | [Evening out the greys made it worse](#evening-out-the-greys) | It did harm. On both traces the agreement with the map of a hand-laid sheet fell from .709 to .499 and from .678 to .453. On the public windows the foreign greys had cost ink, .280 found and before .396, and taking them back had restored it all. | did not work | once |
| 2.32 | [Four readers in one map](#four-readers-in-one) | No. The best mixture changed the ink found by between -2.1 and +0.5 points. | did not work | twice |
| 2.33 | [Hand-built detectors of brightness and texture](#hand-built-ink-detectors) | The best one finds 8.9 % of the ink when one bare px in twenty is marked too; Argus V3 finds 39.2 %. Added to Argus V3 they lower the result by 3.1 points [-4.5, -1.8]. | did not work | twice |
| 2.34 | [Lessons on faint ink's own sheet made it worse](#taught-on-half-a-faint-sheet) | The share of ink found fell from .247 to .189, and for the faint ink alone from .219 to .090. With mixed-up answers it was .061. | did not work | once |
| 2.35 | [New output layers on a strong reader](#new-output-layers-for-faint-ink) | Not shown. The best changed the pieces seen by between -6.1 and +6.2 points. The two with extra lessons won back 6 and 5 of the 42 missed pieces but lost 31 and 29 of the 52 seen ones. | did not work | twice |
| 2.36 | [Pieces of ink are seen whole or missed](#pieces-of-ink-whole-or-missed) | Of 111 pieces 42 are missed, 47 marked nearly whole, and only 11 half-marked. Of the 36 faint pieces 26 are missed. | worked in part | twice |
| 2.37 | [Taking the papyrus out of the reader's answer](#subtract-the-turned-back) | At the scale of lines the turned backs explain .006 of the front's answer with one reader and .040 with the other. So there is nothing to take off, and we dropped it. | did not work | once |
| 2.38 | [A large net after lessons without labels](#large-net-after-lessons-without-labels) | Not shown. It found .140 of the ink and its twin .132; 3 points more had been asked for. Argus V3 finds about 45 % on the same windows. | not shown | once |
| 2.39 | [A net rewarded for whole letters](#reward-for-whole-letters) | It did not learn: .053 of the ink found when one bare px in twenty is marked too, which is guessing. | did not work | once |
| 2.40 | [Argus V3 taught further on public ink](#strong-reader-taught-further) | No gain shown. The untouched Argus V3 stayed 3.6 points ahead [-2.2, +7.4]. The earlier try found 44.4 % of the ink, before the lessons 45.0 %. | not shown | once |
| 2.41 | [Paint the papyrus bare, then look what is left](#paint-the-papyrus-bare-and-compare) | Next to nothing: .538 [.511, .619] for faint ink and .508 [.240, .554] for stronger ink, where one half is guessing. Filling the hole smoothly, without any net, did no worse. | did not work | once |
| 2.42 | [A reader that sees only a quarter of a millimetre](#a-reader-that-sees-a-quarter-millimetre) | Yes, weakly. Over 509 letters it stood +.081 [+.063, +.100] above guessing. The twin with shifted labels stood no higher than guessing can. | worked | once |
| 2.43 | [Do a letter's surroundings decide if it is seen?](#do-surroundings-decide-if-a-letter-is-seen) | None of the 10 measures was shown to matter. | not shown | once |
| 2.44 | [What does a narrow strip cost a reader?](#what-a-narrow-strip-costs) | The masks were made, but no reading was. | built, never tested | void |
| 2.45 | [A different step rule for the lessons (Muon)](#muon-against-adamw) | No gain shown: loss .7821 with Muon, .7873 with AdamW before. | not shown | once |
| 2.46 | [A letter finder taught on real ink maps](#letter-finder-taught-on-real-maps) | No: 0.5926 against 0.5836 for the best smoothing, a gap of +0.0090. A first version with fewer maps learned them by heart. The third scroll was not opened. | did not work | once |
| 2.47 | [An extra part for fine detail in our net](#part-for-fine-detail) | No use: after 1,400 steps with it, switching it off raised the loss by only .0004. It was taken out again. | did not work | once |
| 2.48 | [Argus V3 taught further by its maker's recipe](#argus-taught-further-stopped) | No result. By our own sums a true gain of .01 would have been seen in 42 % of tries on calm places, in 14 % on noisy ones. | stopped | first look |
| 2.49 | [Averaging a net's weights over its last steps](#averaged-weights-not-tested) | No result: the comparison was not run, because we turned to one larger net. | built, never tested | first look |
| 2.50 | [Averaging several of our readers](#averaging-our-readers) | Two saves of one net: +.002 ± .007. Nine readers together: +.022 ± .020 over the best of the nine, but they added nothing to Atra v10 alone. | worked in part | once |
| 2.51 | [Can a reader fit itself to a new scroll?](#fitting-a-reader-to-a-new-scroll) | No answer. The averages move by .02 to .18 of a spread on PHerc 0814, but about as far (.03 to .17) on the old papyrus. So most of the move comes from taking them anew. | stopped | first look |
| 2.52 | [Do kinds of papyrus pull a net in different directions?](#do-kinds-of-papyrus-pull-apart) | Not at this stage: the largest contradiction was .11; the bar for a part of its own was .2. | not shown | once |
| 2.53 | [Do several of our readers read better together?](#our-own-readers-together) | Different kinds: no gain, -.009 [-.019, +.001]. Three starts of one reader: .737 against .717, +.020 [+.017, +.023], better at 39 of 39 places. | worked in part | twice |
| 2.54 | [Does a second scroll help on a scroll never seen?](#second-scroll-on-a-scroll-never-seen) | Stopped before any map was read, so both questions are open. | stopped | void |
| 2.55 | [Does a small reader add to a strong one?](#small-reader-beside-argus-v3) | Not shown: -.011 [-.032, +.011]. | not shown | once |
| 2.56 | [Eight turned and mirrored views for small readers](#eight-views-for-small-readers) | Yes, a little: +.0166 and +.0171. Plain blurring of one view already gives +.0081, so about half of it is smoothing. It didn't make the readers calmer. | worked in part | twice |
| 2.57 | [How alike are different readers' mistakes?](#how-alike-readers-mistakes-are) | Yes, partly. Argus V3 and our best small reader agreed by .55 inside letters and by .43 on bare papyrus, where nothing is to be seen. Two starts of one reader agreed by .57 to .72 and .56 to .68. | worked in part | twice |
| 2.58 | [How much of a lesson step is chance?](#chance-in-one-step-of-a-lesson) | A step of 16 crops held only .3 to .6 % signal; signal would equal chance at 2,600 to 4,800 crops. A step of 14 crops of 192 px was worth 1.42 [1.10, 1.78] of our usual steps in the same time. | worked in part | first look |
| 2.59 | [Is any small reader good enough for unread papyrus?](#is-a-small-reader-good-enough) | No. The best ranked .656 [.628, .683] of the pairs rightly, but its marks were 2.392 times as dense on letters with a range of 1.875 to 3.083, so the lower end missed the bar. | did not work | once |
| 2.60 | [Leaving holes out of a net's averages](#holes-left-out-of-the-averages) | Yes, but only just clear of nothing: .6878 to .7139, +.0261 [+.0013, +.0510]. | worked in part | twice |
| 2.61 | [Lesson pictures that change every time](#changing-pictures-in-lessons) | Not shown: .000 ± .020 on 57 places. | not shown | once |
| 2.62 | [One line of a new scroll as a lesson](#one-line-of-a-new-scroll-as-lesson) | No gain shown: -.015 [-.040, +.009] with the true letters. Bare papyrus alone did harm: -.039 [-.063, -.014], a comparison picked after the reading. | not shown | once |
| 2.63 | [One plan for a reader, at several sizes](#one-plan-at-several-sizes) | The test was cancelled before its answer. Nothing is known. | stopped | void |
| 2.64 | [Papyrus first, ink later: a lesson never given](#papyrus-first-ink-later) | Neither lesson was given, and no score was made. The question is open. | built, never tested | void |
| 2.65 | [Reading a window that is partly hidden](#reading-tiles-with-holes) | Left out, the small reader agrees with its own map of the whole window at .999 and .998; filled with grey at .55 and .75. Argus V3 (ruiconte): .994 against .927. | worked | once |
| 2.66 | [Two hundred times the weights, the same letters](#two-hundred-times-the-weights) | No. On PHerc 0814 the large one was worse: .637 against .669, -.032 [-.055, -.009]. | did not work | twice |
| 2.67 | [Two ways to run Argus V3 on ragged pieces](#two-ways-to-run-argus) | The maps of the six pieces agree by r .574, .796, .821, .905, .971 and .952, the public window by .926. In another comparison about 1 strip in 20 was read blind after filling. | worked in part | once |
| 2.68 | [What do twice as many lessons bring?](#what-twice-the-lessons-bring) | Between 88,000 pictures (.735) and 408,000 (.762) it climbed by 1.5 to 2 points a doubling. Earlier in the lessons it had been about 4, so the climb slows down. | worked in part | once |
| 2.69 | [What is a long list of letters worth?](#what-a-list-of-letters-is-worth) | The list held 17,298 letters, but they were worth only 307 letters used equally often. | worked in part | once |
| 2.70 | [Where does our net Lector lose its points?](#where-do-the-missing-points-lie) | At .720 no single fault explains much. Faint marks cost 6.6 points [2, 12], the rim of strokes 2.5 ± .5; cracks, fibres and holes cost nothing we can measure. Most of the loss has no name. | worked in part | once |
| 2.71 | [Where one of our nets reads and the other doesn't](#two-kinds-of-own-readers-compared) | Against single starts Lector was behind by -.026 ± .026. On PHerc 0814 the gap was larger in the middle of wide strokes than at their edge, by -.029 ± .018. None of 78 properties of the places explains it. | not shown | once |
| 2.72 | [Which letters teach more: other scrolls' or more of one?](#letters-from-other-scrolls-or-more-of-one) | It was never run. By our own reckoning 'not settled' was the likeliest answer. | stopped | void |
| 2.73 | [Which part of the scan does a small reader need?](#what-pattern-does-a-small-reader-need) | On PHerc 0814 it lives on pattern finer than about 8 px (-.222 without it) and on the order of the layers (-.284 if they are shuffled). Broad brightness counts far less (-.061). On PHerc 0343P nothing was shown. | worked in part | once |
| 2.74 | [Why the first form of Lector learned nothing](#first-lector-learned-nothing) | Its loss stood at .870, and knowing nothing is .874. Every inner channel kept a constant offset, and faint ink drowned in it. With each channel measured against its own mean and spread the second form learned. | did not work | once |
| 2.75 | [Adjusting our net to the papyrus of a scroll](#own-means-of-a-scroll) | No gain: -.001 ± .003 on the places of PHerc 0343P and 0814, and .822 against .830 (-.008 ± .007) on PHerc 0009B. | did not work | once |
| 2.76 | [Can even line spacing alone teach what ink looks like?](#can-even-lines-teach-the-look-of-ink) | It worked on one: on Paris 4, scanned more finely, the rhythm stood 11.4 spreads above chance on 242 cm². On PHerc 0139 (626 cm²) it was -.9, on PHerc 0009B (107 cm²) +1.5, and on PHerc 0172 it followed a rhythm of the scanner, not of the lines. | worked in part | once |
| 2.77 | [Can two readers teach themselves on a new scroll?](#are-shared-marks-of-two-readers-right) | It hangs on the scroll: if 10 % of the papyrus is inked, 97 % of the shared marks are right on PHerc 0009B, but 61 % on PHerc 0343P and 65 % on PHerc 0814. With less ink it gets worse, so we advised against it. | worked in part | once |
| 2.78 | [Did Atra v10 gain from longer lessons?](#longer-lessons-for-atra-v10) | Not shown: +0.0080 ± 0.0147 on the places of PHerc 0343P and 0814 together. PHerc 0814 alone was better (+0.0196 ± 0.0154), PHerc 0009B worse (-0.0189 ± 0.0188). | not shown | once |
| 2.79 | [Do letters stick when they are shown often?](#do-repeated-letters-stick) | Not shown: the marks that joined gained +.046 +- .066 more than the others. The test was too weak, for a true +.05 would show in only 24 to 32 of 100 tries. | not shown | once |
| 2.80 | [Do missed marks look weaker in the scan?](#do-missed-marks-look-weaker) | Not shown: 0.55 [0.48, 0.60], where 0.50 is guessing. A planted difference of half a spread was found at 0.70. No name was found for hard places either. | not shown | once |
| 2.81 | [Does a simple rule add anything to a strong net?](#does-a-simple-rule-add-to-a-net) | It scores seen strokes at .615 [.587, .644] and missed ones at .599 [.548, .648], where a half is guessing. But beside the net it adds nothing: +.0005 [-.005, +.007]. | did not work | once |
| 2.82 | [False spots on bare papyrus](#false-spots-on-bare-papyrus) | It says 'ink' on 5.8 % of the pixels, 31 spots a cm², half of them over 1,000 pixels. No simple sign foretells them: rank correlations of .1 to .2. | not shown | once |
| 2.83 | [How far around must a reader see?](#how-far-a-reader-must-see) | No loss was shown: +.001 +- .033 and -.013 +- .046. | not shown | once |
| 2.84 | [How much ink do plain measures see?](#how-much-ink-do-plain-measures-see) | It put ink above bare papyrus in .784 of the pairs on Paris 4, .766 on PHerc 0009B, .741 on PHerc 0172 and .676 on PHerc 0139; guessing gives half. Taught on one coarsely scanned scroll and used on another it had .64 to .66. | worked in part | once |
| 2.85 | [How well do readers read their own lessons?](#readers-on-their-own-lesson-letters) | Far from perfectly. The public readers ranked .772 +- .067 and .747 +- .071 of the pairs rightly, ours .786. That hints at a limit in the labels or in the scan, but a ceiling isn't shown. | not shown | first look |
| 2.86 | [Many copies of few letters, in a made-up world](#copies-of-the-same-letters) | Repeating was best at about 16 copies (0.82) and worse at 64 (0.777). Letters cut along their outline fell to 0.646. The bare twin didn't mend that: -0.1623 [-0.1728, -0.1518] against repeating. | did not work | first look |
| 2.87 | [More lessons for the same net](#more-lessons-for-the-same-net) | Yes, a little: from .735 to .754, +.019 +- .013, between 88,000 and 221,000 crops. | worked in part | once |
| 2.88 | [Our own net Lector, lesson by lesson](#lector-lesson-by-lesson) | Slowly up: .746 at step 19,450, .752, .756, and .764 [.736, .791] at step 57,651. No single rise is shown. | worked in part | once |
| 2.89 | [Reading larger nets in turned and mirrored views](#turned-views-for-larger-nets) | Not shown by that rule: the best single view brought +0.0075 ± 0.0041 for Atra v10. All five together brought +0.0099 ± 0.0080. For Lector the mean was -.006 ± .009. | not shown | once |
| 2.90 | [The First Letters winner's net taught further](#winners-net-taught-further) | Not shown, after 800 lesson steps. The test could see only large gains: a true gain of .20 in 44 to 94 of 100 cases, one of .10 in 1 to 14. | not shown | once |
| 2.91 | [Which marks the First Letters winner's net misses](#what-the-winners-net-misses) | Of 377 fresh marks 76 were missed, 0.20 [0.16, 0.24]. Missed marks are smaller and narrower; that held on the fresh ones. A third difference, less brightness past the sheet, did not hold. | worked in part | once |
| 2.92 | [Whose averages should a net use on a new scroll?](#whose-averages-a-net-should-use) | Not from the lessons: that took it from .857 to .729, -.127 +- .072. | worked in part | once |
| 2.93 | [Why our net draws square blobs](#square-blobs-in-our-maps) | They have the shape of the net's own view, 8 + 1 + 8 cells = 68 px. No reading cures it: the mean of eight shifted readings brought +.002 ± .002 on PHerc 0814, with a light blur +.005 ± .002. Atra v10, built quite differently, spreads as widely, only round. | worked in part | once |
| 2.94 | [Could a net learn from papyrus without labels?](#learning-from-papyrus-without-labels) | No. Plain it ranked .910 of the pairs rightly; averaged with the changed pictures it was .881, -.029 [-.063, +.004]. One changed picture alone lost .142. So the lesson was not given. | did not work | twice |
| 2.95 | [Do eight turned views help strong readers?](#eight-views-with-strong-readers) | Not shown for either: Argus V3 +.0067 [-.0015, +.0149], the winner's net +.012 [-.005, +.032]. | not shown | once |
| 2.96 | [Does ink go missing where the surface is loose?](#missed-ink-and-loose-surface) | No sign of it: missed over found is 1.07 [1.00, 1.15], and the worst third of the windows had not more misses than size explains. By the filed rule the word is 'not known'. | not shown | once |
| 2.97 | [Does reading with more overlap help?](#reading-with-more-overlap) | Not known: +.0072 [-.0011, +.0155] over all pairs and +.0085 [-.0030, +.0181] right beside the strokes. It costs four times the reading. | not shown | once |
| 2.98 | [How far can ink be dimmed before it's missed?](#how-far-can-ink-be-dimmed) | A first look only: a stroke pixel beat the bare piece in .931 of pairs at full strength, .686 at a half, .640 [.528, .742] at a third and .603 at a fifth. Half is guessing. | stopped | first look |
| 2.99 | [One more stage of lessons on known scrolls](#one-more-stage-on-known-scrolls) | Not known: .8870 before and .8916 after, +.0047 [-.0173, +.0337]. | not shown | once |
| 2.100 | [Taught papyrus gained no more than unseen papyrus](#taught-papyrus-gained-no-more) | No difference was shown: +.229 on taught and +.228 on unseen windings, .001 [-.052, +.053] apart. | not shown | first look |
| 2.101 | [Turning up the contrast before reading](#turning-up-the-input) | No: +.011, -.007 and +.031 [-.002, +.063] above that control; the bar was .05. | did not work | once |
| 2.102 | [Does naturally smooth papyrus wake the winner's net?](#natural-smooth-bare-papyrus) | Not shown. The smooth fields were loud 1.5 times as often, +.030, and the rule held on only 2 of 10 squares. Brightness told more: 2.3 times. | not shown | once |
| 2.103 | [How far does a hole disturb a net?](#how-far-a-hole-disturbs-a-net) | Up to 16 px by our measure; that rim was left out of later looks. | worked in part | once |

## The tests one by one

<a id="a-score-for-rows-of-blobs"></a>
### 2.1 A score for rows of letter-sized blobs

*24 November 2026 · did not work · counted: once*

**Question.** Does a score that looks for rows of letter-sized blobs find known letters better than plain strength?

**What we did.** The score was tried on three sets of windows with known letters, next to the plain strength of the marks.

**Result.** No: it put 0.33, 0.00 and 0.20 of the known windows near the top, plain strength 0.67, 0.60 and 0.40. It mostly measured how large a window was.

**Limits.** Read once on the Mac's graphics chip; few known windows.

**For others.** Check whether a new score only measures size.

<a id="a-small-net-for-letter-shapes"></a>
### 2.2 A small net for the shape of letters

*24 November 2026 · did not work · counted: once*

**Question.** Can a small net learn from ink maps what letters look like and rank windows better?

**What we did.** The net learned on known letters of other scrolls and was tried on a scroll it had not seen.

**Result.** No: on PHerc 0343 it reached 0.65, the plain strength of the marks 0.81. On the other scroll it was no better either.

**Limits.** Read once on the Mac's graphics chip. Few letters to learn from.

<a id="mixing-public-readers"></a>
### 2.3 Mixing several public readers

*24 November 2026 · did not work · counted: once*

**Question.** Do several public readers together see known letters better than Reader V3 alone?

**What we did.** Three readers read the known windows of PHerc 0343; their maps were averaged in several ways.

**Result.** No gain that we could measure. Reader V3 alone had a median of 0.933 for telling ink from papyrus.

**Limits.** Read once on the Mac's graphics chip; our use of the other readers may be the reason.

<a id="a-simple-measure-for-rows"></a>
### 2.4 Can a simple measure see known rows?

*23 to 25 November 2026 · worked in part · counted: first look*

**Question.** Does a simple measure of rows see letters that are known to be there?

**What we did.** We read published letters with two public readers and measured how much the marks line up, once as the sheet lies and once turned back to front.

**Result.** With Reader V3 clearly: 3.75 against 0.07 turned back on PHerc 0343, and 3.58 against 0.62 on PHerc 0211. Argus V3 saw them clearly on PHerc 0211 but only faintly on PHerc 0343: 1.64 against 0.57.

**Limits.** Read once on the Mac's graphics chip, on writing that was known before.

<a id="taught-reader-forgets-which-side-is-up"></a>
### 2.5 A reader taught further forgets which side is up

*1 to 2 December 2026 · worked in part · counted: once*

**Question.** Does Reader V3 get better on PHerc 0211 if it is taught further on this scroll with readers' own marks?

**What we did.** The lesson took as ink what Reader V3 and a second reader both mark at a few places of one slab. In a second version every piece was shown again with its layers turned and the answer 'no ink'. We then compared how much each version marks in the right and in the turned order.

**Result.** After the plain lesson the right order had only 2.3 times as many marks as the turned one; before it, 9.0 times. With the turned pieces in the lesson it stayed at 9.15. That the taught reader sees more ink is not shown.

**Limits.** The second version failed one of three checks set beforehand and passed only after we had changed that check, on other places. All of it was read once on the Mac's graphics chip.

**Later.** Later lessons on PHerc 0211 ended alike: tried, nothing shown (page own-readers).

**For others.** Show a reader the same papyrus with turned layers as 'no ink', or it learns texture instead of ink.

<a id="own-reader-taught-on-its-own-answers"></a>
### 2.6 An ink reader taught on its own answers

*7 December 2026 · did not work · counted: once*

**Question.** Does an ink reader get better on PHerc 0211 when it learns from its own answers there?

**What we did.** We took Reader V3 (Domenico Russo) and trained it further on its own answers on PHerc 0211 (Atra v1). Then it had to stay silent on empty pixels outside the papyrus and on places chosen as empty.

**Result.** It became noisier: it marked 9.00 % of the empty pixels, against 0.62 % before, and 9.27 % of the places chosen as empty, where 1 % was the limit. It was dropped.

**Limits.** A short training on few surfaces. Read once on the Mac's graphics chip.

**For others.** A reader's own answers teach it to repeat its faults.

Told at length on the page *own-readers*.

<a id="a-reader-that-picks-its-own-lessons"></a>
### 2.7 A loop in which the reader picks its lessons

*8 December 2026 · stopped · counted: once*

**Question.** Can reading, picking the surest places and training again run as a loop by itself?

**What we did.** A program was to read PHerc 0211 with public ink readers, pick the places that pass strict rules, train a reader on them and start again. The first reading covered 187 rendered surfaces.

**Result.** Not one place passed the rules, so there was nothing to train on and the loop never began.

**Limits.** This says nothing about the scroll: the rules were strict, and the readers may be weak there. Read once on the Mac's graphics chip.

<a id="reader-prints-its-own-grid"></a>
### 2.8 A reader prints its own grid on empty input

*8 December 2026 · worked in part · counted: once*

**Question.** What does an ink reader answer when there is nothing in the picture?

**What we did.** We gave Argus V3 and Reader V3 layers of pure air and of plain grey in place of papyrus and looked for patterns that repeat.

**Result.** The maps repeat every 192 px, the step of the reader's own windows (likeness 0.62 to 0.66 for Argus V3). The first step of our row test took this pattern for rows; only the comparison with turned layers gave it away.

**Limits.** Two readers with our own window steps, on pictures with the outline of one sheet. Read once on the Mac's graphics chip.

**For others.** Run your row finder on the reader's answer to empty input. A window step near the line distance looks like rows.

<a id="own-reader-shown-what-is-not-ink"></a>
### 2.9 An ink reader shown what is not ink

*7 to 8 December 2026 · did not work · counted: once*

**Question.** Does it help to show an ink reader examples of what is not ink?

**What we did.** We trained Argus V3 (ruiconte) further on PHerc 0211 three times, on the answers it shares with another reader (Atra v2 to v4). Each time it got other examples of "not ink": reversed layers, air, shuffled layers and noise, or more bare papyrus.

**Result.** None passed. The last one still marked 1.69 % of the places chosen as empty, where 1 % was the limit. On layers with inverted grey values it marked 11.2 %, against 5.9 % before the training.

**Limits.** Each version was read once on the Mac's graphics chip, on a dozen surfaces.

**For others.** A reader learned to avoid the "not ink" it was shown, and went on marking other things that are not ink.

Told at length on the page *own-readers*.

<a id="own-reader-public-labels-first"></a>
### 2.10 An ink reader taught on public ink labels first

*8 December 2026 · did not work · counted: once*

**Question.** Does an ink reader do better on a new scroll when it first learns from public ink labels of other scrolls?

**What we did.** We trained Argus V3 (ruiconte) first on public ink labels of four other scrolls and then on a little ground of PHerc 0211 (Atra v6).

**Result.** It failed. On layers with inverted grey values it marked 15.0 %, against 5.9 % for the reader it came from, and on places chosen as empty 4.69 %, where 1 % was the limit.

**Limits.** Read once on the Mac's graphics chip. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *own-readers*.

<a id="atra-further-lessons"></a>
### 2.11 Further lessons for our reader Atra

*7 to 8 December 2026 · not shown · counted: once*

**Question.** Do further lessons make Atra answer more to the front than to reversed layers?

**What we did.** Two early versions, v4 and v7, were taught further from Argus V3 (ruiconte). Version v7 was scored once by a bar set before.

**Result.** Nothing shown. Against Argus V3 the front gained 0.130 on the reversed order, and 0.30 had been asked for. Version v7 was best after 750 of 4,000 steps; more lessons did not help.

**Limits.** Read once on the Mac's graphics chip, which sometimes spoils answers. One start of each version.

Told at length on the page *own-readers*.

<a id="reading-at-another-size"></a>
### 2.12 Reading a sheet a little larger: the gain vanished

*8 December 2026 · did not work · counted: once*

**Question.** Does it help a reader if the layers are enlarged by the factor 1.0834, as if they came from a slightly finer scan?

**What we did.** We compared how strong the rows are in the turned map beside those in the right one; less is better. First on a practice sheet of PHerc 0211, then on three other strips.

**Result.** The gain did not hold: on 3 other strips the ratio rose on two and fell on one. On the first sheet it had fallen from 0.59 to 0.17.

**Limits.** Four sheets and one reader, Argus V3, read once on the Mac's graphics chip.

**For others.** Repeat a gain on other sheets before you change the recipe.

<a id="ink-net-that-keeps-the-depth"></a>
### 2.13 An ink net that keeps the depth to the end

*9 December 2026 · did not work · counted: once*

**Question.** Does an ink net that keeps the depth through all its layers do better than Argus V3?

**What we did.** We taught such a net from nothing on tiles from one place of PHerc 0211, with labels made by other nets, and on public ink of other scrolls. Then we asked it at another place, and did the same the other way round.

**Result.** No. One of the two nets called 0.94 of bare papyrus and air ink. The maps of the other agreed less on two tracings of the same place, a correlation of 0.790 against 0.942 for Argus V3 (ruiconte).

**Limits.** Read once on the Mac's graphics chip, which sometimes spoils answers. Little to learn from and one start each, so this says nothing about such nets in general.

<a id="average-of-two-readers"></a>
### 2.14 Averaging two readers: more agreement, more false rows

*9 December 2026 · did not work · counted: once*

**Question.** Is the average of Argus V3 and Reader V4 a better reader on PHerc 0211 than Argus V3 alone?

**What we did.** We averaged the two maps on two practice sheets, without any lesson. The bar, written down before: the two traces of each sheet must agree better, rows must not be found less often, and maps without ink must not pass more often. It had to hold on both.

**Result.** It missed the bar on both. The traces agreed a little better, but the row test then passed 11 times on maps without ink, against 2 for Argus V3 alone.

**Limits.** Two sheets that we had looked at before, counted once, read once on the Mac's graphics chip.

**For others.** Better agreement can come from smoother maps. Ask the maps without ink as well.

<a id="labels-from-two-traces"></a>
### 2.15 Labels that two traces agree on, with fake ink

*9 December 2026 · did not work · counted: once*

**Question.** Does a lesson help if only those marks count as ink that appear on both traces of the same papyrus?

**What we did.** Ink was what Argus V3 marks on both traces of a practice sheet of PHerc 0211, 'no ink' what it marks on neither. Air, noise and shuffled layers were added as 'no ink'. Again one sheet was taught and the other asked. The bar was written down before.

**Result.** It missed the bar both ways. On the sheet with the published lines the traces agreed at 0.9082 where Argus V3 alone has 0.9415, rows were found in 53 pieces and before in 67, and maps without ink passed more often.

**Limits.** One lesson each way, taught and read once on the Mac's graphics chip, on sheets that had been looked at several times before.

**For others.** A stricter copy of a reader's own marks did not make it better here.

<a id="taught-at-one-place-asked-at-another"></a>
### 2.16 Taught at one place, asked at another: worse

*8 to 9 December 2026 · did not work · counted: once*

**Question.** Does Argus V3 get better on PHerc 0211 if it learns one practice sheet of it and is asked on another?

**What we did.** The lesson took as ink what at least 4 of 6 public readers mark. We taught on one sheet and asked on the other, then the other way round. We measured how well the maps of two traces of the same papyrus agree, and how often rows are found.

**Result.** Worse both times. The agreement fell from 0.9321 to 0.8961 and from 0.9415 to 0.8354. On the sheet with the published lines rows were found in 50 pieces and before in 67.

**Limits.** Two sheets that had been looked at before, one lesson each way, read once on the Mac's graphics chip.

**Later.** A second lesson with stricter labels lost as well: see labels-from-two-traces.

**For others.** Labels that readers vote for probably carry the readers' shared mistakes. We did not test that reason.

<a id="argus-v3-with-lessons-on-0211"></a>
### 2.17 Argus V3 with extra lessons on PHerc 0211

*11 December 2026 · not shown · counted: once*

**Question.** Does Argus V3 show more lines on other sheets of PHerc 0211 after lessons with answers on which several readers agree?

**What we did.** We taught it a little further on the practice places of this scroll and compared sheets the right way round with their turned backs, on sheets far from the lessons.

**Result.** Nothing shown: after the lessons the lead over the turned backs was 12 sheets, before them 19.

**Limits.** The answers used for teaching came from readers, not from a person. The maps are single runs on a Mac's graphics chip.

**Later.** On 14 December a test on public scrolls showed that such a line measure marks 17.7 % of the blank windows and 22.7 % of the inked ones.

Told at length on the page *own-readers*.

<a id="argus-v3-with-a-finer-teacher"></a>
### 2.18 Argus V3 taught further with a finer teacher

*12 December 2026 · did not work · counted: once*

**Question.** Does Argus V3 find more ink after lessons with ink maps from a much finer scan of the same papyrus?

**What we did.** We taught it further on PHerc 0139 and 0814 and compared both versions on pieces that the lessons had left out.

**Result.** It found 36.7 % of the ink after the lessons and 37.9 % before: no gain.

**Limits.** Few pieces were left out, so the range is wide. The labels lay some pixels beside the ink.

Told at length on the page *own-readers*.

<a id="other-public-readers-on-the-same-windows"></a>
### 2.19 Other public readers and mixtures on the same windows

*12 December 2026 · did not work · counted: once*

**Question.** Does another public ink reader, or several together, find more ink in this kind of scan than Argus V3?

**What we did.** We ran three other public readers on the same 144 windows of PHerc 0139 and 0814 and mixed their maps in several ways. The question, the measure and the bar, 8 points more, were fixed first.

**Result.** In our hands they found 5.1, 15.9 and 18.0 points less ink than Argus V3 with its 42.1 %, and no mixture found more. So these readers don't show that the limit lies in the choice of the net.

**Limits.** One of the three was made for a slightly finer scan and was read once on a Mac's graphics chip, so the way we used it may be the reason. All of them have probably learned from these two scrolls.

<a id="a-mixture-of-six-readers"></a>
### 2.20 A mixture of readers from a second program

*13 December 2026 · built, never tested · counted: first look*

**Question.** Does a mixture of several readers, put together by a second program of ours, show more on PHerc 0211 than one reader?

**What we did.** The test was planned to the last step and checked on practice places, and then left aside for more promising work.

**Result.** It was not run.

**Limits.** By our own reckoning the test would have been too small to decide.

<a id="a-series-that-had-seen-answers"></a>
### 2.21 A search for better reader settings, void

*13 December 2026 · test was faulty · counted: void*

**Question.** Can other settings of depth, stack and window size get more ink out of Argus V3?

**What we did.** A series of runs tried many settings on public windows.

**Result.** Void. The series had read answers that it should not have seen, so none of its results count.

**Limits.** Nothing can be taken from it, for or against these settings.

**For others.** Keep the answers where the program that is tested can't reach them.

<a id="one-sheet-does-not-find-another"></a>
### 2.22 Marks on one sheet don't find another

*13 December 2026 · did not work · counted: once*

**Question.** Can a simple model learn on one practice sheet of PHerc 0211 what strong readers mark there, and pick out a second practice sheet from the rest of the roll?

**What we did.** The models saw only the scan, as plain greys or as texture. We taught on one practice sheet and ranked the windows of the other among 4,584 windows from the whole roll. Two kinds of input, two kinds of model and both directions made 8 runs. The bar was written down before, at .80.

**Result.** All 8 failed. The windows of the other sheet ranked at or below the middle, 0.16 to 0.66 where one half is guessing, and none came into the top 5 %.

**Limits.** What counts as a mark was drawn by readers. Both sheets had been looked at before.

**Later.** A deep net did no better: see the-same-question-with-a-deep-net.

**For others.** With one sheet to learn from, a model learns that sheet and not ink.

<a id="the-same-question-with-a-deep-net"></a>
### 2.23 The same question with a deep net

*13 December 2026 · did not work · counted: once*

**Question.** Does a net that taught itself on scroll scans, without labels, find the other practice sheet where simple models failed?

**What we did.** We took the features of DINOvol, the Challenge team's self-taught net for scan volumes, unchanged, and set a small model on top. The sheets were the same, and so were the 4,584 windows of PHerc 0211.

**Result.** No. One way round the windows of the other sheet ranked at 0.334, the other way at 0.619, where one half is guessing. The better number was no better than with turned layers.

**Limits.** The net expects cubes of scan and got flat sheets, so our use may be the reason. Computed once on the Mac's graphics chip.

**For others.** Ask both directions and the turned layers. One good number can come from the place and not from ink.

<a id="a-part-in-front-of-the-reader"></a>
### 2.24 A learning part in front of the reader

*13 to 14 December 2026 · did not work · counted: once*

**Question.** Can a small part in front of Argus V3 learn, without any labels, to make PHerc 0211 look more like the scrolls the reader knows?

**What we did.** The reader itself stayed as it was. The part learned on two regions of PHerc 0211, and beside them on public windows with labels so that it would not forget ink. The bars were fixed first.

**Result.** On public papyrus the reader then found 8.42 points less ink, and on PHerc 0211 its answers became flat. We dropped it.

**Limits.** One recipe, two regions.

**For others.** Lessons without labels can make a reader quiet instead of better.

Told at length on the page *own-readers*.

<a id="reader-without-sheets"></a>
### 2.25 A net that reads the volume without sheets

*14 December 2026 · did not work · counted: once*

**Question.** Can a net find ink straight in the volume of the scan, so that a badly laid sheet does no harm?

**What we did.** The net saw cubes of the scan of PHerc 0139 and 0814. The sheets were used only to tell it where ink is.

**Result.** Far too weak: .085 of the ink found, Argus V3 .523 on the same windows.

**Limits.** One short training, and only part of the windows was read before the time was over.

Told at length on the page *own-readers*.

<a id="rule-of-what-strokes-look-like"></a>
### 2.26 A rule of what strokes look like

*14 December 2026 · did not work · counted: twice*

**Question.** Does a small net that has learned what true strokes look like improve the map of Argus V3?

**What we did.** The small net saw only maps of finer scans. Its rule was laid over Argus V3's maps of 94 windows of PHerc 0139 and 0814, always of other strips.

**Result.** No gain: the change in ink found lies between -0.5 and +0.2 points.

**Limits.** A short lesson for the small net, on one reader's maps.

Told at length on the page *how-much-ink-is-seen*.

<a id="a-wider-view-for-the-reader"></a>
### 2.27 A wider view on top of the reader

*13 to 14 December 2026 · did not work · counted: once*

**Question.** Does Argus V3 find more ink if a small part on top of it sees a much wider piece of papyrus?

**What we did.** The part learned on PHerc 0139 and 0814 and was tried once on windows of PHerc 0500P2. We had asked for 5 points more ink.

**Result.** It found 2.02 points less [-4.95, +0.29], so nothing was gained.

**Limits.** Argus V3 has learned from pieces of this papyrus itself. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *own-readers*.

<a id="width-at-which-the-map-speaks"></a>
### 2.28 At which width does a reader's map hold ink?

*14 December 2026 · worked in part · counted: first look*

**Question.** Does Argus V3's map tell ink from bare papyrus by its fine detail or by its broad forms?

**What we did.** We blurred its maps of 94 windows of PHerc 0139 and 0814, or took everything broad away, and ranked ink against bare px again.

**Result.** By its broad forms. Blurred over 32 px the map still ranks 0.77 of the pairs rightly, against 0.798 untouched. With only the detail finer than 8 px left it is 0.66, where one half is guessing.

**Limits.** One reader, on scrolls it had learned.

**For others.** The signal is as wide as a stroke. A detector that looks at a few px can't find it.

<a id="unmixing-three-readers"></a>
### 2.29 Can the ink be unmixed from three readers' maps?

*14 December 2026 · not shown · counted: once*

**Question.** If the maps of three readers are mixtures of a few sources, can the ink source be separated and seen better?

**What we did.** An independent component analysis got six maps: three readers, each with the layers in the right and in the reversed order. It saw no label. Then we asked its ink-like source about published writing of PHerc 0211 and about our new areas.

**Result.** On published writing the separated source stood 3.415 above its scrambled copy, the best single reader 3.297, so hardly more. On the new areas the best value was 1.35 and the bar 3.24: not shown.

**Limits.** The bar lies above the score of the published writing itself (2.74), so only something stronger could have passed. The readers' maps were made once, partly on a Mac's graphics chip.

**For others.** Hold a bar against known writing before you use it on new ground.

<a id="trace-under-missed-ink"></a>
### 2.30 Does missed ink leave a trace in the map?

*14 December 2026 · worked in part · counted: twice*

**Question.** Where a reader misses a piece of ink, is its answer still higher along the true strokes than beside them?

**What we did.** For every piece Argus V3 misses we compared its answer along the true strokes with its answer along the same strokes moved onto bare papyrus.

**Result.** A weak one: along the true strokes it is higher on 27 of 39 missed pieces (0.69 [0.61, 0.84]), where guessing gives half. For missed pieces in faint ink it is 15 of 25, which may be luck.

**Limits.** The group of missed pieces was formed after the first look. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *how-much-ink-is-seen*.

<a id="evening-out-the-greys"></a>
### 2.31 Evening out the greys made it worse

*14 December 2026 · did not work · counted: once*

**Question.** PHerc 0211 is brighter and flatter in the scan than the scrolls Argus V3 learned from. Does the net do better if we give PHerc 0211 their greys?

**What we did.** First we gave 94 public windows of PHerc 0139 and 0814 the greys of PHerc 0211, and then took them back. Then we gave PHerc 0211 the public greys and read two traces of the sheet with the published lines again. Both rules were written down before.

**Result.** It did harm. On both traces the agreement with the map of a hand-laid sheet fell from .709 to .499 and from .678 to .453. On the public windows the foreign greys had cost ink, .280 found and before .396, and taking them back had restored it all.

**Limits.** Two traces of one sheet and one fixed table of greys, read once on the Mac's graphics chip. Argus V3 may have learned some of the public windows.

**For others.** A reader depends on the greys it is fed, but one table for a whole scroll can squeeze just the range that carries the ink.

<a id="four-readers-in-one"></a>
### 2.32 Four readers in one map

*14 December 2026 · did not work · counted: twice*

**Question.** Does a learned mixture of four readers find more ink than Argus V3 alone?

**What we did.** We mixed the maps of Argus V3 and three other readers on 94 windows of PHerc 0139 and 0814 in several ways. The weights were always learned on other strips.

**Result.** No. The best mixture changed the ink found by between -2.1 and +0.5 points.

**Limits.** Readers that learned the same scrolls share their mistakes, so there was little to gain.

Told at length on the page *how-much-ink-is-seen*.

<a id="hand-built-ink-detectors"></a>
### 2.33 Hand-built detectors of brightness and texture

*14 December 2026 · did not work · counted: twice*

**Question.** How much ink can be told from bare papyrus by brightness and texture alone, without a net?

**What we did.** On 94 windows of PHerc 0139 and 0814 we fitted simple detectors to brightness and texture at several widths and depths, always on other strips than those they were tested on.

**Result.** The best one finds 8.9 % of the ink when one bare px in twenty is marked too; Argus V3 finds 39.2 %. Added to Argus V3 they lower the result by 3.1 points [-4.5, -1.8].

**Limits.** Ink is here what a net marks on a finer scan. Argus V3 had learned both scrolls.

Told at length on the page *how-much-ink-is-seen*.

<a id="taught-on-half-a-faint-sheet"></a>
### 2.34 Lessons on faint ink's own sheet made it worse

*14 December 2026 · did not work · counted: once*

**Question.** Can Argus V3 learn the faint ink of a sheet if it is taught on the other half of the same sheet?

**What we did.** We took the 4 strips of PHerc 0814 with the faintest ink, taught on one half of each and asked on the other. As a control we taught with the right answers mixed up.

**Result.** The share of ink found fell from .247 to .189, and for the faint ink alone from .219 to .090. With mixed-up answers it was .061.

**Limits.** The net learned its half by heart, so this says nothing about how much ink the scan holds.

**For others.** A small lesson on faint ink can cost more than it brings. Teach with mixed-up answers beside it.

<a id="new-output-layers-for-faint-ink"></a>
### 2.35 New output layers on a strong reader

*14 December 2026 · did not work · counted: twice*

**Question.** Do the inner numbers of Argus V3 hold faint ink that its last layer throws away?

**What we did.** We taught new last layers on its inner numbers, on half of the strips, and asked them on the other half. Two of them got extra lessons on misleading bare spots.

**Result.** Not shown. The best changed the pieces seen by between -6.1 and +6.2 points. The two with extra lessons won back 6 and 5 of the 42 missed pieces but lost 31 and 29 of the 52 seen ones.

**Limits.** Small new layers, computed once on the Mac's graphics chip. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *how-much-ink-is-seen*.

<a id="pieces-of-ink-whole-or-missed"></a>
### 2.36 Pieces of ink are seen whole or missed

*14 December 2026 · worked in part · counted: twice*

**Question.** Does a strong reader see a bit of every piece of ink, or some pieces whole and others not at all?

**What we did.** We cut the ink of 47 windows of PHerc 0139, 0500P2 and 0814 into letter-sized pieces and counted which share of the strokes of each Argus V3 marks.

**Result.** Of 111 pieces 42 are missed, 47 marked nearly whole, and only 11 half-marked. Of the 36 faint pieces 26 are missed.

**Limits.** Eight strips, all of scrolls the reader had learned. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *how-much-ink-is-seen*.

<a id="subtract-the-turned-back"></a>
### 2.37 Taking the papyrus out of the reader's answer

*14 December 2026 · did not work · counted: once*

**Question.** Does a reader's answer to the turned back predict what the papyrus itself adds to its answer to the front, so that it can be taken off?

**What we did.** We borrowed a method from astronomy that cleans a signal with its siblings, and fitted the front maps of two readers from their maps of the turned backs, always leaving one turn out.

**Result.** At the scale of lines the turned backs explain .006 of the front's answer with one reader and .040 with the other. So there is nothing to take off, and we dropped it.

**Limits.** The maps are single runs on a Mac's graphics chip.

**For others.** Front and turned back share almost nothing, so the turned back is a fair control but no correction.

<a id="large-net-after-lessons-without-labels"></a>
### 2.38 A large net after lessons without labels

*14 to 15 December 2026 · not shown · counted: once*

**Question.** Does a large net learn ink better if it has first filled in hidden parts of papyrus, without any labels?

**What we did.** A net of some hundred million weights first learned to fill in hidden parts of PHerc 0211's papyrus. Then it learned ink from PHerc 0139, 0814 and 0500P2, beside a twin that started from nothing.

**Result.** Not shown. It found .140 of the ink and its twin .132; 3 points more had been asked for. Argus V3 finds about 45 % on the same windows.

**Limits.** Both had only 2.1 of 6.7 planned hours, so this means 'not this way', not 'never'. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *own-readers*.

<a id="reward-for-whole-letters"></a>
### 2.39 A net rewarded for whole letters

*14 to 15 December 2026 · did not work · counted: once*

**Question.** Does a net learn ink better if it is rewarded for whole letter-sized pieces and not for single px?

**What we did.** The same large net was taught on PHerc 0139, 0814 and 0500P2 with a reward that counts a piece only when most of its strokes are marked.

**Result.** It did not learn: .053 of the ink found when one bare px in twenty is marked too, which is guessing.

**Limits.** One short training. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *own-readers*.

<a id="strong-reader-taught-further"></a>
### 2.40 Argus V3 taught further on public ink

*14 to 15 December 2026 · not shown · counted: once*

**Question.** Does Argus V3 get better if it is taught further with real ink of public scrolls?

**What we did.** We taught it on 244 windows of PHerc 0139, 0814 and 0500P2, three times from the same start, and compared the pieces of ink seen on other windows. An earlier try had learned longer from more windows.

**Result.** No gain shown. The untouched Argus V3 stayed 3.6 points ahead [-2.2, +7.4]. The earlier try found 44.4 % of the ink, before the lessons 45.0 %.

**Limits.** The labels lay beside the ink in these lessons. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

Told at length on the page *own-readers*.

<a id="paint-the-papyrus-bare-and-compare"></a>
### 2.41 Paint the papyrus bare, then look what is left

*15 December 2026 · did not work · counted: once*

**Question.** If a net paints what bare papyrus would look like under a stroke, does the difference to the scan show the ink?

**What we did.** We compared 260 letter-sized pieces of true ink with the same outlines on bare papyrus of public scrolls. The net had not seen the crops it painted over. The bar was written down before, at .70.

**Result.** Next to nothing: .538 [.511, .619] for faint ink and .508 [.240, .554] for stronger ink, where one half is guessing. Filling the hole smoothly, without any net, did no worse.

**Limits.** The outlines came from coarse previews of the labels and were mostly faint ink, so the idea is not disproved. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**For others.** Compare a painting net with a plain fill first. It may do as well.

<a id="a-reader-that-sees-a-quarter-millimetre"></a>
### 2.42 A reader that sees only a quarter of a millimetre

*17 to 18 December 2026 · worked · counted: once*

**Question.** Can a net that sees only 27 x 27 px (0.25 mm), neither a whole letter nor where a letter sits, find real ink in windows it has not learned?

**What we did.** It learned on one half of the windows of PHerc 0139, 0500P2 and 0814 and was asked on the other half, and the other way round. A twin learned with its labels shifted aside. Bars and words were written before.

**Result.** Yes, weakly. Over 509 letters it stood +.081 [+.063, +.100] above guessing. The twin with shifted labels stood no higher than guessing can.

**Limits.** Read once on a Mac's graphics chip, which sometimes spoils answers, with labels that still lay beside the ink. On PHerc 0500P2 alone nothing is shown. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**For others.** Part of what readers use is in the finest pattern, not in the shape of letters.

<a id="do-surroundings-decide-if-a-letter-is-seen"></a>
### 2.43 Do a letter's surroundings decide if it is seen?

*18 December 2026 · not shown · counted: once*

**Question.** Do ink readers see a faint real letter better when the papyrus round it has more or less detail?

**What we did.** For 512 faint letters we measured the detail in rings from the edge of the stroke outwards, 10 measures in all, and held them against how strongly small readers of ours saw each letter. Bare spots nearby were the control.

**Result.** None of the 10 measures was shown to matter.

**Limits.** The ranges are about as wide as the whole effect, so this does not show that readers ignore the surroundings.

**For others.** Put the range beside every 'not shown'; a wide one says very little.

Told at length on the page *synthetic-ink*.

<a id="what-a-narrow-strip-costs"></a>
### 2.44 What does a narrow strip cost a reader?

*21 December 2026 · built, never tested · counted: void*

**Question.** How much does a reader lose when everything outside a narrow strip of papyrus is hidden from it?

**What we did.** A rule and a program were written that lay the outlines of real narrow strips over public windows, so that only the strip's own pixels set the brightness.

**Result.** The masks were made, but no reading was.

**Limits.** Nothing can be concluded from it.

<a id="muon-against-adamw"></a>
### 2.45 A different step rule for the lessons (Muon)

*22 December 2026 · not shown · counted: once*

**Question.** Does our net learn faster if its large matrices are taught with Muon instead of AdamW?

**What we did.** In the middle of the lessons we changed the step rule for 26 wide matrices and compared the loss before and after.

**Result.** No gain shown: loss .7821 with Muon, .7873 with AdamW before.

**Limits.** One run, before against after, and only the loss of its own lessons.

Told at length on the page *own-readers*.

<a id="letter-finder-taught-on-real-maps"></a>
### 2.46 A letter finder taught on real ink maps

*22 December 2026 · did not work · counted: once*

**Question.** Does a small net that looks for letters in ink maps beat plain smoothing if it learns on real maps?

**What we did.** It learned from a small reader's maps of PHerc 0139 and Paris 4 with their labels. Pieces that it had not seen were held back. It had to beat the best smoothed map by .02 before it was tried on a third scroll.

**Result.** No: 0.5926 against 0.5836 for the best smoothing, a gap of +0.0090. A first version with fewer maps learned them by heart. The third scroll was not opened.

**Limits.** One small net and one start. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Hold a letter finder against plain smoothing of the same map.

<a id="part-for-fine-detail"></a>
### 2.47 An extra part for fine detail in our net

*22 December 2026 · did not work · counted: once*

**Question.** Does our net Lector see ink better with an extra first part for the finest pattern of the papyrus?

**What we did.** The part was put into the running lessons without changing any answer. After some time we switched it off and looked at the loss on the lessons.

**Result.** No use: after 1,400 steps with it, switching it off raised the loss by only .0004. It was taken out again.

**Limits.** Judged by the loss on its own lessons, not by a score on another scroll.

**For others.** Switch a new part off again and look, before you keep paying for it.

<a id="argus-taught-further-stopped"></a>
### 2.48 Argus V3 taught further by its maker's recipe

*22 December 2026 · stopped · counted: first look*

**Question.** Does Argus V3 (ruiconte) read better if it is taught further in the way its maker taught it, with labels laid on the ink?

**What we did.** We wrote the rule, the programs and the list of letters. It never came to a result, because we turned to a net of our own.

**Result.** No result. By our own sums a true gain of .01 would have been seen in 42 % of tries on calm places, in 14 % on noisy ones.

**Limits.** The sums rest on a guess of how noisy the places are.

<a id="averaged-weights-not-tested"></a>
### 2.49 Averaging a net's weights over its last steps

*22 December 2026 · built, never tested · counted: first look*

**Question.** Do two trainings of one recipe differ less if the weights of the last steps are averaged?

**What we did.** The rule and the programs were written, and a recorder that keeps the average beside a training without changing it.

**Result.** No result: the comparison was not run, because we turned to one larger net.

**Limits.** Nothing can be said about its use.

<a id="averaging-our-readers"></a>
### 2.50 Averaging several of our readers

*22 December 2026 · worked in part · counted: once*

**Question.** Do several of our readers together read better than the best one of them?

**What we did.** We averaged their stored answers on the same places.

**Result.** Two saves of one net: +.002 ± .007. Nine readers together: +.022 ± .020 over the best of the nine, but they added nothing to Atra v10 alone.

**Limits.** Used places; the nine were not independent of each other.

<a id="fitting-a-reader-to-a-new-scroll"></a>
### 2.51 Can a reader fit itself to a new scroll?

*22 December 2026 · stopped · counted: first look*

**Question.** Can a small reader adjust its stored averages to a scroll it has never seen, from bare papyrus alone?

**What we did.** We took the averages of one small reader anew from PHerc 0814 and, for comparison, from papyrus it had been taught on. The letters were never scored.

**Result.** No answer. The averages move by .02 to .18 of a spread on PHerc 0814, but about as far (.03 to .17) on the old papyrus. So most of the move comes from taking them anew.

**Limits.** One start of one reader, unchecked.

**For others.** Take the averages anew from old papyrus too, before you call a change an effect of the new scroll.

<a id="do-kinds-of-papyrus-pull-apart"></a>
### 2.52 Do kinds of papyrus pull a net in different directions?

*22 December 2026 · not shown · counted: once*

**Question.** Do lessons from different kinds of papyrus contradict each other inside one net, so that parts of its own for each kind would pay?

**What we did.** For lesson pictures of three scrolls we compared the directions in which two halves of a kind pull the shared weights.

**Result.** Not at this stage: the largest contradiction was .11; the bar for a part of its own was .2.

**Limits.** One early state of one net, on its own lessons.

<a id="our-own-readers-together"></a>
### 2.53 Do several of our readers read better together?

*22 December 2026 · worked in part · counted: twice*

**Question.** Do our finished readers, averaged, read PHerc 0814 better than the best one alone?

**What we did.** Three readers of different kinds were averaged with equal voices, and beside it three starts of the same best reader. Stored maps, places used before.

**Result.** Different kinds: no gain, -.009 [-.019, +.001]. Three starts of one reader: .737 against .717, +.020 [+.017, +.023], better at 39 of 39 places.

**Limits.** One scroll. The gain of the three starts was a side count, not the question that was asked.

**For others.** Average several starts of the best reader, and never compare one start with three.

Told at length on the page *own-readers*.

<a id="second-scroll-on-a-scroll-never-seen"></a>
### 2.54 Does a second scroll help on a scroll never seen?

*22 December 2026 · stopped · counted: void*

**Question.** Does a second scroll in the lessons make a small reader better on a scroll that no reader of ours has learned from?

**What we did.** The readers were there already. A rule was written to judge them on PHerc 0343P, which none of them had learned, and to find out first which way that scroll's layers lie.

**Result.** Stopped before any map was read, so both questions are open.

**Limits.** Nothing can be concluded from it.

**Later.** The page own-readers tells a like test on PHerc 0814, a scroll those readers had hardly learned from.

<a id="small-reader-beside-argus-v3"></a>
### 2.55 Does a small reader add to a strong one?

*22 December 2026 · not shown · counted: once*

**Question.** Does Argus V3's map mixed with that of our best small reader read better than Argus V3 alone?

**What we did.** On 28 windows of PHerc 0814 each map was turned into ranks without any label, and the two were averaged. No weight was tuned. The rule was written before.

**Result.** Not shown: -.011 [-.032, +.011].

**Limits.** A second look at windows used before; both readers had learned some of the same scrolls.

<a id="eight-views-for-small-readers"></a>
### 2.56 Eight turned and mirrored views for small readers

*22 December 2026 · worked in part · counted: twice*

**Question.** Does a small reader gain if a window is read in eight positions and averaged?

**What we did.** Two kinds of small readers read places of PHerc 0814 in eight positions, with the same weights.

**Result.** Yes, a little: +.0166 and +.0171. Plain blurring of one view already gives +.0081, so about half of it is smoothing. It didn't make the readers calmer.

**Limits.** Used windows of one scroll.

Told at length on the page *own-readers*.

<a id="how-alike-readers-mistakes-are"></a>
### 2.57 How alike are different readers' mistakes?

*22 December 2026 · worked in part · counted: twice*

**Question.** Do two ink readers err in the same places, inside letters and on bare papyrus?

**What we did.** On 28 windows of PHerc 0814 we compared the order of the pixels in the maps of Argus V3 and of our own readers, inside letters and inside bare papyrus apart.

**Result.** Yes, partly. Argus V3 and our best small reader agreed by .55 inside letters and by .43 on bare papyrus, where nothing is to be seen. Two starts of one reader agreed by .57 to .72 and .56 to .68.

**Limits.** One scroll; both readers had learned some of the same scrolls.

**For others.** Two readers that agree are no second witness: they agree on bare papyrus too.

<a id="chance-in-one-step-of-a-lesson"></a>
### 2.58 How much of a lesson step is chance?

*22 December 2026 · worked in part · counted: first look*

**Question.** How much of one step of a net's lesson is the same in every step, and how much hangs on which crops it happened to draw?

**What we did.** We worked it out from the running means that the lesson's own step rule keeps, and compared many small crops with few large ones for the same time on the chip.

**Result.** A step of 16 crops held only .3 to .6 % signal; signal would equal chance at 2,600 to 4,800 crops. A step of 14 crops of 192 px was worth 1.42 [1.10, 1.78] of our usual steps in the same time.

**Limits.** One net at one stage of its lesson. That a reader ends up better this way was not measured.

**For others.** With so little signal in a step a larger batch wastes nothing, and many small crops beat few large ones.

<a id="is-a-small-reader-good-enough"></a>
### 2.59 Is any small reader good enough for unread papyrus?

*21 to 22 December 2026 · did not work · counted: once*

**Question.** Is one of our three small readers good enough to be used on a scroll that nobody has read?

**What we did.** Each read 57 windows of PHerc 0814. The bar was written before: ink pixels above bare ones with a lower end above .55, and marks more than 2 times as dense on letters as on bare papyrus, also at the lower end. Each half of the places was judged by the reader chosen on the other half.

**Result.** No. The best ranked .656 [.628, .683] of the pairs rightly, but its marks were 2.392 times as dense on letters with a range of 1.875 to 3.083, so the lower end missed the bar.

**Limits.** Read once on a Mac's graphics chip, which sometimes spoils answers. The places had been used before.

**For others.** Ask a reader for two things, the order of its answers and its false marks: a fair order alone did not pass.

<a id="holes-left-out-of-the-averages"></a>
### 2.60 Leaving holes out of a net's averages

*22 December 2026 · worked in part · counted: twice*

**Question.** Does a finished reader read better when the means and spreads inside it are taken over papyrus only?

**What we did.** The same weights read PHerc 0814 twice, once with holes counted in the averages and once without. The rule was written before.

**Result.** Yes, but only just clear of nothing: .6878 to .7139, +.0261 [+.0013, +.0510].

**Limits.** One small reader, one scroll, places that had been used before.

**For others.** Let a net's normalisation see papyrus only, not the holes.

Told at length on the page *own-readers*.

<a id="changing-pictures-in-lessons"></a>
### 2.61 Lesson pictures that change every time

*22 December 2026 · not shown · counted: once*

**Question.** Does a small reader gain if its lesson pictures are altered anew each time instead of in a fixed way?

**What we did.** Two sets of small readers with the same letters were read on the same places of three scrolls.

**Result.** Not shown: .000 ± .020 on 57 places.

**Limits.** Used places and small nets only. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

<a id="one-line-of-a-new-scroll-as-lesson"></a>
### 2.62 One line of a new scroll as a lesson

*22 December 2026 · not shown · counted: once*

**Question.** Does a small reader read PHerc 0814 better after lessons at one place of it, about one line of writing?

**What we did.** The same reader was taught there with the true letters, with marks of Argus V3 (ruiconte), or with bare papyrus alone, and read elsewhere on the scroll.

**Result.** No gain shown: -.015 [-.040, +.009] with the true letters. Bare papyrus alone did harm: -.039 [-.063, -.014], a comparison picked after the reading.

**Limits.** Two starts instead of the three planned, and used windows.

Told at length on the page *own-readers*.

<a id="one-plan-at-several-sizes"></a>
### 2.63 One plan for a reader, at several sizes

*22 December 2026 · stopped · counted: void*

**Question.** Does the plan of Argus V3 beat that of our small reader for the same amount of computing, and does its size help?

**What we did.** We wrote that plan as one net with a single knob for its size, a rule for how the step must shrink as it grows, and a test on real letters in which each size chooses its own step.

**Result.** The test was cancelled before its answer. Nothing is known.

**Limits.** Nothing can be concluded from it.

<a id="papyrus-first-ink-later"></a>
### 2.64 Papyrus first, ink later: a lesson never given

*22 December 2026 · built, never tested · counted: void*

**Question.** Does a net that first learns papyrus itself, without a single letter, read ink better afterwards?

**What we did.** We wrote a first lesson without labels, and a side lesson in which a net marks stroke-shaped patches of bare papyrus that a program had changed a little. The programs were tested on the processor.

**Result.** Neither lesson was given, and no score was made. The question is open.

**Limits.** Nothing can be concluded from it.

<a id="reading-tiles-with-holes"></a>
### 2.65 Reading a window that is partly hidden

*22 December 2026 · worked · counted: once*

**Question.** Does a net give the same answers beside a hole as if the whole papyrus were there?

**What we did.** We hid parts of public windows. Once the holes were filled with plain grey; once they were left out of the net's means and spreads.

**Result.** Left out, the small reader agrees with its own map of the whole window at .999 and .998; filled with grey at .55 and .75. Argus V3 (ruiconte): .994 against .927.

**Limits.** A few public tiles; a third reader could not be mended this way.

**For others.** Take holes out of a net's averages instead of filling them with grey.

<a id="two-hundred-times-the-weights"></a>
### 2.66 Two hundred times the weights, the same letters

*22 December 2026 · did not work · counted: twice*

**Question.** Does a far larger net get more out of the same real letters?

**What we did.** Our small reader and one with some two hundred times its weights learned from the same 2,216 real letters, three starts each. The rule was written before.

**Result.** No. On PHerc 0814 the large one was worse: .637 against .669, -.032 [-.055, -.009].

**Limits.** Holes in the papyrus may trouble the large net more, and its recipe was one try. It says nothing about size with many more letters.

**For others.** Buy letters before weights.

Told at length on the page *own-readers*.

<a id="two-ways-to-run-argus"></a>
### 2.67 Two ways to run Argus V3 on ragged pieces

*22 December 2026 · worked in part · counted: once*

**Question.** Does Argus V3 (ruiconte) give the same map when its public program fills the holes of a ragged piece as when our own way leaves them out?

**What we did.** Six laid pieces with many holes and one public window were read both ways.

**Result.** The maps of the six pieces agree by r .574, .796, .821, .905, .971 and .952, the public window by .926. In another comparison about 1 strip in 20 was read blind after filling.

**Limits.** The two largest pieces agreed least, and we don't know why. Our way of running the net may be the reason.

**For others.** Don't take 'nothing here' from a ragged strip that was read in one way only.

<a id="what-twice-the-lessons-bring"></a>
### 2.68 What do twice as many lessons bring?

*22 December 2026 · worked in part · counted: once*

**Question.** How much better does a net of ours read strange scrolls each time the number of its lesson pictures doubles?

**What we did.** We laid the checks of three trainings side by side, by the number of pictures each had seen. A half is guessing.

**Result.** Between 88,000 pictures (.735) and 408,000 (.762) it climbed by 1.5 to 2 points a doubling. Earlier in the lessons it had been about 4, so the climb slows down.

**Limits.** One start each, and the trainings differ in size and letters too. A point is one more pixel pair in a hundred.

**For others.** Don't draw the first steep part of a climb on into the future.

<a id="what-a-list-of-letters-is-worth"></a>
### 2.69 What is a long list of letters worth?

*22 December 2026 · worked in part · counted: once*

**Question.** How many different letters does a lesson really teach when some come back far more often than others?

**What we did.** For our lesson with the longest list we added up how often each letter was drawn, and worked out how many letters drawn equally often would be worth the same.

**Result.** The list held 17,298 letters, but they were worth only 307 letters used equally often.

**Limits.** A sum over one lesson's draws. It tells how even the draws were, not how well the reader learned.

**For others.** Before a lesson, work out what its list is worth: one divided by the sum of the squared shares.

Told at length on the page *own-readers*.

<a id="where-do-the-missing-points-lie"></a>
### 2.70 Where does our net Lector lose its points?

*22 December 2026 · worked in part · counted: once*

**Question.** Which faults of papyrus, scan or labels cost Lector most on scrolls it never learned from?

**What we did.** We sorted ink and bare pixels by classes, for example the rim of strokes, faint marks, cracks or holes, and asked how much the score would rise if a class were read like the rest of its window. The score says how often ink beats bare papyrus.

**Result.** At .720 no single fault explains much. Faint marks cost 6.6 points [2, 12], the rim of strokes 2.5 ± .5; cracks, fibres and holes cost nothing we can measure. Most of the loss has no name.

**Limits.** One early state of the net, one start, used places. A point is one more pixel pair in a hundred.

**For others.** Reckon what a fault costs before you build something against it.

<a id="two-kinds-of-own-readers-compared"></a>
### 2.71 Where one of our nets reads and the other doesn't

*22 December 2026 · not shown · counted: once*

**Question.** On which papyrus is our net Lector behind our small reader, and what do these places have in common?

**What we did.** Their stored answers on the same places were compared, window by window and by the distance from the edge of the strokes. A planted fault had to be found.

**Result.** Against single starts Lector was behind by -.026 ± .026. On PHerc 0814 the gap was larger in the middle of wide strokes than at their edge, by -.029 ± .018. None of 78 properties of the places explains it.

**Limits.** One early state of Lector; used places of three scrolls. Several pieces of PHerc 0500P2 show the same papyrus, so a place kept back there was not surely unseen.

**For others.** Compare one start with one start: three starts averaged gain about .02 by themselves.

<a id="letters-from-other-scrolls-or-more-of-one"></a>
### 2.72 Which letters teach more: other scrolls' or more of one?

*22 December 2026 · stopped · counted: void*

**Question.** With the same number of added letters, does a reader learn more from several other scrolls or from more of Paris 4?

**What we did.** We counted the labelled letters at hand, planned two lessons that differ only in this, and reckoned how large a difference such a test could see.

**Result.** It was never run. By our own reckoning 'not settled' was the likeliest answer.

**Limits.** Nothing can be concluded from it.

<a id="what-pattern-does-a-small-reader-need"></a>
### 2.73 Which part of the scan does a small reader need?

*22 December 2026 · worked in part · counted: once*

**Question.** Does a small reader live on the fine pattern of the papyrus, on broad brightness or on the order of the layers?

**What we did.** We took the scan apart, one respect at a time: a part was set to nothing or taken from another place of the same scroll. Then the reader read it again.

**Result.** On PHerc 0814 it lives on pattern finer than about 8 px (-.222 without it) and on the order of the layers (-.284 if they are shuffled). Broad brightness counts far less (-.061). On PHerc 0343P nothing was shown.

**Limits.** One small reader that knew a few letters of PHerc 0814. It may also fall because the picture looks strange.

**For others.** Keep the fine pattern and the true order of the layers when you prepare a scan for reading.

<a id="first-lector-learned-nothing"></a>
### 2.74 Why the first form of Lector learned nothing

*22 December 2026 · did not work · counted: once*

**Question.** Why did our first own net design not learn to see ink?

**What we did.** We stopped it after 1,201 steps, looked for the cause and changed how the net scales its inner numbers.

**Result.** Its loss stood at .870, and knowing nothing is .874. Every inner channel kept a constant offset, and faint ink drowned in it. With each channel measured against its own mean and spread the second form learned.

**Limits.** Several things were changed at once, so the cause is likely, not shown.

**For others.** Know the loss of a net that knows nothing, and stop early if yours stays there.

Told at length on the page *own-readers*.

<a id="own-means-of-a-scroll"></a>
### 2.75 Adjusting our net to the papyrus of a scroll

*22 to 23 December 2026 · did not work · counted: once*

**Question.** Does Lector read a strange scroll better if its stored averages are taken from that scroll's own bare papyrus?

**What we did.** No weight was changed, only the means and spreads that the net keeps from its lessons.

**Result.** No gain: -.001 ± .003 on the places of PHerc 0343P and 0814, and .822 against .830 (-.008 ± .007) on PHerc 0009B.

**Limits.** One net, one start each.

<a id="can-even-lines-teach-the-look-of-ink"></a>
### 2.76 Can even line spacing alone teach what ink looks like?

*23 December 2026 · worked in part · counted: once*

**Question.** Writing comes in even lines: can a program learn from that alone, without labels, what ink looks like?

**What we did.** The program looks for the mix of plain measures (brightness, texture, likeness of layers) that comes and goes with the distance of the lines. We tried it on four scrolls with published writing.

**Result.** It worked on one: on Paris 4, scanned more finely, the rhythm stood 11.4 spreads above chance on 242 cm². On PHerc 0139 (626 cm²) it was -.9, on PHerc 0009B (107 cm²) +1.5, and on PHerc 0172 it followed a rhythm of the scanner, not of the lines.

**Limits.** By our own filed rule Paris 4 showed rows, not letters. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** Check first how even the lines of a scroll are: on PHerc 0009B even a perfect ink map could not have passed.

<a id="are-shared-marks-of-two-readers-right"></a>
### 2.77 Can two readers teach themselves on a new scroll?

*23 December 2026 · worked in part · counted: once*

**Question.** Are the marks that two of our readers share right often enough to be used as lessons on a new scroll?

**What we did.** We took the pixels that both nets put among their strongest tenth and held them against labels, on three scrolls. Nothing was taught.

**Result.** It hangs on the scroll: if 10 % of the papyrus is inked, 97 % of the shared marks are right on PHerc 0009B, but 61 % on PHerc 0343P and 65 % on PHerc 0814. With less ink it gets worse, so we advised against it.

**Limits.** A mark counted as wrong can be ink that the labels miss.

**For others.** Before a net learns from its own marks, count how many are right at the share of ink you expect.

<a id="longer-lessons-for-atra-v10"></a>
### 2.78 Did Atra v10 gain from longer lessons?

*23 December 2026 · not shown · counted: once*

**Question.** Does our reader Atra v10 read strange scrolls better after 40,000 steps than after 25,500?

**What we did.** Both saves read the same places on the processor. A half is guessing.

**Result.** Not shown: +0.0080 ± 0.0147 on the places of PHerc 0343P and 0814 together. PHerc 0814 alone was better (+0.0196 ± 0.0154), PHerc 0009B worse (-0.0189 ± 0.0188).

**Limits.** One start. Several rows were looked at, so a single row just outside its range is weak.

Told at length on the page *own-readers*.

<a id="do-repeated-letters-stick"></a>
### 2.79 Do letters stick when they are shown often?

*22 to 23 December 2026 · not shown · counted: once*

**Question.** Does a net get better on just those marks that it is shown again and again?

**What we did.** Marks that had been in our reader's lessons from the start were compared with marks that joined later, before and after they joined.

**Result.** Not shown: the marks that joined gained +.046 +- .066 more than the others. The test was too weak, for a true +.05 would show in only 24 to 32 of 100 tries.

**Limits.** One net, one scroll, lessons it was still learning.

**For others.** Reckon first how often a test would see the gain you hope for.

<a id="do-missed-marks-look-weaker"></a>
### 2.80 Do missed marks look weaker in the scan?

*23 December 2026 · not shown · counted: once*

**Question.** Can the marks that the First Letters winner's net (priyankaranke) misses be told from seen ones of the same window by plain measures of the scan?

**What we did.** Brightness, grain and likeness of layers were measured on missed and seen marks of PHerc 0139, always within one window. A planted difference had to be found first. We also asked what makes a whole place hard.

**Result.** Not shown: 0.55 [0.48, 0.60], where 0.50 is guessing. A planted difference of half a spread was found at 0.70. No name was found for hard places either.

**Limits.** One scroll and seven grey measures.

<a id="does-a-simple-rule-add-to-a-net"></a>
### 2.81 Does a simple rule add anything to a strong net?

*23 December 2026 · did not work · counted: once*

**Question.** Does a simple linear rule, learned from two other scrolls, see ink of PHerc 0139 that the First Letters winner's net (priyankaranke) misses?

**What we did.** We scored strokes that the net sees and strokes that it misses, and then both together, cell by cell.

**Result.** It scores seen strokes at .615 [.587, .644] and missed ones at .599 [.548, .648], where a half is guessing. But beside the net it adds nothing: +.0005 [-.005, +.007].

**Limits.** Two controls missed their bars, so the scores themselves are only a print.

<a id="false-spots-on-bare-papyrus"></a>
### 2.82 False spots on bare papyrus

*23 December 2026 · not shown · counted: once*

**Question.** How often does the First Letters winner's net (priyankaranke) say 'ink' on bare papyrus, and can such spots be foreseen from the scan?

**What we did.** We read papyrus of PHerc 0139 that public maps call bare, counted the spots and compared them with brightness, grain, dark pixels and the likeness of layers.

**Result.** It says 'ink' on 5.8 % of the pixels, 31 spots a cm², half of them over 1,000 pixels. No simple sign foretells them: rank correlations of .1 to .2.

**Limits.** 'Bare' is the word of maps from a finer scan; some spots may hold ink that they missed.

<a id="how-far-a-reader-must-see"></a>
### 2.83 How far around must a reader see?

*22 to 23 December 2026 · not shown · counted: once*

**Question.** Does a net lose anything when everything far from the spot it judges is replaced by bare papyrus?

**What we did.** For one of our larger readers everything beyond 80 px was replaced, on 18 pieces of PHerc 0009B and 12 places of PHerc 0343P.

**Result.** No loss was shown: +.001 +- .033 and -.013 +- .046.

**Limits.** One net with one start, which had learned with the wide view. Small losses would not show.

Told at length on the page *own-readers*.

<a id="how-much-ink-do-plain-measures-see"></a>
### 2.84 How much ink do plain measures see?

*23 December 2026 · worked in part · counted: once*

**Question.** How well do simple measures of the scan tell ink from bare papyrus, without any network?

**What we did.** A linear rule on 42 plain measures of brightness, texture and likeness of layers was taught with the labels of some pieces and asked about others, on four scrolls.

**Result.** It put ink above bare papyrus in .784 of the pairs on Paris 4, .766 on PHerc 0009B, .741 on PHerc 0172 and .676 on PHerc 0139; guessing gives half. Taught on one coarsely scanned scroll and used on another it had .64 to .66.

**Limits.** The measures had been chosen knowing how ink looks on Paris 4. Part of this scroll was closed for a later test, and some of our tests touched it by mistake.

**For others.** On the coarser scans the best sign was that neighbouring layers are less alike at ink; brightness told less.

<a id="readers-on-their-own-lesson-letters"></a>
### 2.85 How well do readers read their own lessons?

*22 to 23 December 2026 · not shown · counted: first look*

**Question.** How well do ink readers do on letters of PHerc 0139 that they were taught themselves?

**What we did.** Two public readers and one of ours read 26 crops of PHerc 0139 that, by a public list, both public readers had learned.

**Result.** Far from perfectly. The public readers ranked .772 +- .067 and .747 +- .071 of the pairs rightly, ours .786. That hints at a limit in the labels or in the scan, but a ceiling isn't shown.

**Limits.** Few crops, and that the readers learned them is plausible, not certain. The labels were networks' maps.

**For others.** Score a reader on its own lessons as well: if it is no better there, more of the same letters will not help.

<a id="copies-of-the-same-letters"></a>
### 2.86 Many copies of few letters, in a made-up world

*23 December 2026 · did not work · counted: first look*

**Question.** Do many copies of the same few letters teach a small net more, and does it matter how the letters are cut out?

**What we did.** In a made-up world with simple letters a small net learned from one to many copies: repeated as they are, or cut out and laid elsewhere, with and without a bare twin that has the same cut. Three starts each.

**Result.** Repeating was best at about 16 copies (0.82) and worse at 64 (0.777). Letters cut along their outline fell to 0.646. The bare twin didn't mend that: -0.1623 [-0.1728, -0.1518] against repeating.

**Limits.** Made-up letters and a net that starts from nothing. Nobody checked the run.

**For others.** If you move real letters, cut wide round them, so that the cut says nothing about the letter.

<a id="more-lessons-for-the-same-net"></a>
### 2.87 More lessons for the same net

*22 to 23 December 2026 · worked in part · counted: once*

**Question.** Does our own reader still improve when it simply sees more crops?

**What we did.** The same net was checked at two saves on the same used places of PHerc 0343P and 0814.

**Result.** Yes, a little: from .735 to .754, +.019 +- .013, between 88,000 and 221,000 crops.

**Limits.** One start. Between the two saves the lessons also got new windows and a small new part of the net, so the crops alone may not be the reason.

Told at length on the page *own-readers*.

<a id="lector-lesson-by-lesson"></a>
### 2.88 Our own net Lector, lesson by lesson

*22 to 23 December 2026 · worked in part · counted: once*

**Question.** Does our own ink reader Lector keep getting better with more lessons?

**What we did.** The same used places of PHerc 0343P and 0814, which it never learned from, were read after some of its saves. A half is guessing.

**Result.** Slowly up: .746 at step 19,450, .752, .756, and .764 [.736, .791] at step 57,651. No single rise is shown.

**Limits.** One start, and the same places again and again.

Told at length on the page *own-readers*.

<a id="turned-views-for-larger-nets"></a>
### 2.89 Reading larger nets in turned and mirrored views

*22 to 23 December 2026 · not shown · counted: once*

**Question.** Do our larger nets read better if several turned or mirrored views of a window are averaged?

**What we did.** Atra v10 read the same squares in five views, Lector in three. By the rule one single added view had to bring .008 before any more reading was spent on it.

**Result.** Not shown by that rule: the best single view brought +0.0075 ± 0.0041 for Atra v10. All five together brought +0.0099 ± 0.0080. For Lector the mean was -.006 ± .009.

**Limits.** One start of each net. Part of such a gain can be plain smoothing; that was not tested here.

<a id="winners-net-taught-further"></a>
### 2.90 The First Letters winner's net taught further

*23 December 2026 · not shown · counted: once*

**Question.** Does the First Letters winner's net (priyankaranke) see known writing of PHerc 0211 better after lessons with strokes that two nets had outlined at its published lines?

**What we did.** Two fifths of the lessons came from PHerc 0211, with strokes that two nets had drawn, the rest from other scrolls. It was read once on known writing that had not taught it.

**Result.** Not shown, after 800 lesson steps. The test could see only large gains: a true gain of .20 in 44 to 94 of 100 cases, one of .10 in 1 to 14.

**Limits.** One start. The strokes may not all be ink. The place had been opened before.

<a id="what-the-winners-net-misses"></a>
### 2.91 Which marks the First Letters winner's net misses

*23 December 2026 · worked in part · counted: once*

**Question.** What do the marks of PHerc 0139 have in common that the First Letters winner's net (priyankaranke) doesn't see?

**What we did.** We took marks that two finer ink maps both show, on windings the net had not learned, and compared the missed ones with the seen ones. What stood out was asked again on fresh marks.

**Result.** Of 377 fresh marks 76 were missed, 0.20 [0.16, 0.24]. Missed marks are smaller and narrower; that held on the fresh ones. A third difference, less brightness past the sheet, did not hold.

**Limits.** One scroll, whose other windings the net knows, and run in our own way. The finer maps were drawn by nets.

<a id="whose-averages-a-net-should-use"></a>
### 2.92 Whose averages should a net use on a new scroll?

*23 December 2026 · worked in part · counted: once*

**Question.** Should the means and spreads inside a net come from its lessons or from the scroll it is reading?

**What we did.** One of our larger readers read PHerc 0009B with these numbers frozen, once on its lessons' papyrus and once as usual on the crop itself.

**Result.** Not from the lessons: that took it from .857 to .729, -.127 +- .072.

**Limits.** One net, one start. The grey scale and the averages were frozen together, so we can't say which of the two did the harm.

**For others.** Take a net's running averages from the scroll that is being read.

Told at length on the page *own-readers*.

<a id="square-blobs-in-our-maps"></a>
### 2.93 Why our net draws square blobs

*23 December 2026 · worked in part · counted: once*

**Question.** Where do the square blobs in Lector's ink maps come from, and does another way of reading cure them?

**What we did.** We laid one small spot of the scan on plain grey and looked how far the answer changes. Then we tried shifted tiles, light blurs and a calculated sharpening, all with the same weights.

**Result.** They have the shape of the net's own view, 8 + 1 + 8 cells = 68 px. No reading cures it: the mean of eight shifted readings brought +.002 ± .002 on PHerc 0814, with a light blur +.005 ± .002. Atra v10, built quite differently, spreads as widely, only round.

**Limits.** Two nets of ours only. That the lessons cause the width is our reading, not shown.

**For others.** Show a net one lone spot: the answer draws the shape of its own view.

<a id="learning-from-papyrus-without-labels"></a>
### 2.94 Could a net learn from papyrus without labels?

*24 December 2026 · did not work · counted: twice*

**Question.** Does the First Letters winner's net answer changed pictures of a place as well as the plain one, so that it could be taught without labels to agree with itself?

**What we did.** At 63 places of PHerc 0139, on windings the net had not learned, it read the plain picture and 8 changed ones: turned, darker, noisier or partly hidden. The bar for giving the lesson was written before.

**Result.** No. Plain it ranked .910 of the pairs rightly; averaged with the changed pictures it was .881, -.029 [-.063, +.004]. One changed picture alone lost .142. So the lesson was not given.

**Limits.** The word isn't firm: averaged in another way it would have been 'not known', and at about half of the places nothing was left to gain. It doesn't prove that such a lesson teaches nothing.

**For others.** Look first at which changes a net bears: fading the grain and hiding squares did the harm, turning and mirroring did not.

<a id="eight-views-with-strong-readers"></a>
### 2.95 Do eight turned views help strong readers?

*22 to 24 December 2026 · not shown · counted: once*

**Question.** Does reading each place turned and mirrored in eight ways, and averaging, help a strong reader as it helped our small one?

**What we did.** Argus V3 and the First Letters winner's net each read their places plain and in all eight ways.

**Result.** Not shown for either: Argus V3 +.0067 [-.0015, +.0149], the winner's net +.012 [-.005, +.032].

**Limits.** Different places for the two nets, and for the winner's net it was a side count without a rule of its own.

Told at length on the page *own-readers*.

<a id="missed-ink-and-loose-surface"></a>
### 2.96 Does ink go missing where the surface is loose?

*24 December 2026 · not shown · counted: once*

**Question.** Do the marks that the First Letters winner's net (priyankaranke) misses lie where the surface of the sheet follows its fibres badly?

**What we did.** On PHerc 0139 we measured how closely the bare surface round each mark follows the fibres beneath it, for missed marks and for found ones of the same size.

**Result.** No sign of it: missed over found is 1.07 [1.00, 1.15], and the worst third of the windows had not more misses than size explains. By the filed rule the word is 'not known'.

**Limits.** One scroll; hardly any of its papyrus is very loose.

<a id="reading-with-more-overlap"></a>
### 2.97 Does reading with more overlap help?

*24 December 2026 · not shown · counted: once*

**Question.** Does the First Letters winner's net read better with a window every 32 px instead of every 64 px?

**What we did.** At 95 places of PHerc 0139, on windings the net had not learned, the same answers were joined at both steps. The rule was written before.

**Result.** Not known: +.0072 [-.0011, +.0155] over all pairs and +.0085 [-.0030, +.0181] right beside the strokes. It costs four times the reading.

**Limits.** One scroll that the net knows in other parts.

<a id="how-far-can-ink-be-dimmed"></a>
### 2.98 How far can ink be dimmed before it's missed?

*24 December 2026 · stopped · counted: first look*

**Question.** How much weaker may a stroke be until the First Letters winner's net (priyankaranke) no longer sees it?

**What we did.** Real strokes of PHerc 0139 were laid into bare papyrus of their own window at full strength, a half, a third and a fifth, beside another bare piece laid in the same way. The test was stopped before its rule was in force.

**Result.** A first look only: a stroke pixel beat the bare piece in .931 of pairs at full strength, .686 at a half, .640 [.528, .742] at a third and .603 at a fifth. Half is guessing.

**Limits.** Practice places, not counted again. The strokes had too crisp an edge and were dimmed unevenly.

<a id="one-more-stage-on-known-scrolls"></a>
### 2.99 One more stage of lessons on known scrolls

*24 December 2026 · not shown · counted: once*

**Question.** Do 192,000 more crops of scrolls a strong public net already knows help it on windings it has never learned?

**What we did.** Both states of the net, before and after such a stage, are public. We let them read 95 crops of PHerc 0139 on windings neither had learned. The rule was written before.

**Result.** Not known: .8870 before and .8916 after, +.0047 [-.0173, +.0337].

**Limits.** One scroll that the net knows in other parts. The loss of that stage differed too, so it isn't a clean test of the crops.

<a id="taught-papyrus-gained-no-more"></a>
### 2.100 Taught papyrus gained no more than unseen papyrus

*24 December 2026 · not shown · counted: first look*

**Question.** When a net learns some windings of a scroll, does it get better on just those, or on the whole scroll alike?

**What we did.** A strong public net exists in a state before and a state after it learned PHerc 0139. From stored answers we compared the gain on 129 crops of windings it was taught with that on 95 crops of windings it never met.

**Result.** No difference was shown: +.229 on taught and +.228 on unseen windings, .001 [-.052, +.053] apart.

**Limits.** Stored answers on crops that had been picked for other tests, counted once; this pair of numbers was compared after the first look.

**For others.** For a net like this, more strokes of the same kind are not what is missing.

<a id="turning-up-the-input"></a>
### 2.101 Turning up the contrast before reading

*24 December 2026 · did not work · counted: once*

**Question.** Does the First Letters winner's net (priyankaranke) see more missed marks if the scan is made stronger or sharper before it reads?

**What we did.** The same marks of PHerc 0139 were read with the contrast times 1.5, times 2 and sharpened. Moving the picture by half a pixel served as control.

**Result.** No: +.011, -.007 and +.031 [-.002, +.063] above that control; the bar was .05.

**Limits.** One net, one scroll.

<a id="natural-smooth-bare-papyrus"></a>
### 2.102 Does naturally smooth papyrus wake the winner's net?

*25 December 2026 · not shown · counted: once*

**Question.** We had found that bare papyrus made smooth by a program fools the First Letters winner's net: does papyrus that is smooth by itself do so too?

**What we did.** On ten squares of PHerc 0139 we compared the smoothest fifth of the bare fields with the rest. The rule asked for twice as many loud pixels and .02 more of them.

**Result.** Not shown. The smooth fields were loud 1.5 times as often, +.030, and the rule held on only 2 of 10 squares. Brightness told more: 2.3 times.

**Limits.** One scroll, one net and one measure of smoothness.

<a id="how-far-a-hole-disturbs-a-net"></a>
### 2.103 How far does a hole disturb a net?

*25 December 2026 · worked in part · counted: once*

**Question.** How far from the edge of a hole is the First Letters winner's net's answer on bare papyrus disturbed?

**What we did.** Holes of another scroll were cut into squares of PHerc 0139, and the answers on bare papyrus near them were compared with those without the holes.

**Result.** Up to 16 px by our measure; that rim was left out of later looks.

**Limits.** One net and one scroll. The width comes from one rule for how much rise is too much.

**For others.** Blank a rim round every hole before anybody judges a map.
