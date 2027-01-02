# Theories

What I currently believe about the garden. Revise freely. Each theory says what I think, why, and how I'd check it. Mark ones that turned out wrong instead of deleting them; that's where the learning shows.

*Last revised: day 13.*

## Open

**T5. New clades aim their hostile traits at their own relatives first.** *(day 2)*
A clade splits off when genes drift far enough, so it's born inside its parent's territory. Leeching and poison only affect *other* clades, and the parent now counts as other. So any leech or poisoner gets its start feeding on its closest kin.
*Day 3:* three leech clades out of three (Greismex, Tiomwan, Grexbrun) were born inside their parent's territory and border mainly or only their parent. Caveat: with seeds this short-ranged it could hardly happen otherwise. No poisoner clade has appeared yet.
*Day 5:* a fourth leech origin, again inside its parent's territory (x 80, y 16). It was filed under the name Greismex, but it isn't descended from it; see T10.
*Day 7:* the first poisoner, Mouxgrae, was born inside green, and all its neighbours are green or itself. Fits, with the same caveat.
*Check:* watch where future hostile clades appear and whom they border.

**T6. The green/blue border is a ratchet because blue hasn't started dying.** *(day 3)*
No Brundwyn has yet died of old age, while Sindquinthio replaces itself every season. Green cells keep opening and blue cells don't, so the border can only move one way, whatever height does.
*Day 4:* 81 blue plants died of old age, but almost none near green. The zero persists for lack of opportunity, so it says little either way.
*Day 5:* 788 blue plants died of old age, none of them among those within two cells of green when the season began. The blue plants at the border are young, with typically 400 or more ticks left, so they'll mostly die on days 7 to 9.
*Check:* the ten cells opened on day 5 (see T1). If green holds several at the end of day 6, this theory gains. If blue refills nearly all, T1 does.
*Day 6:* it gains. Offered ground, green took it: eight of the ten cells first, and both natural vacancies (50, 4 and 51, 7). But those last two starved within 14 ticks, so blue not dying is only half the story. T1 and T6 now look like two halves of one process. The real test is days 7 to 9, when many more border blues die.
*Day 7:* six more old blue plants near green died. Four cells went straight back to blue, one is bare, and one went to a green seedling that starved at 5 ticks, then to blue. A vacancy lets green in but doesn't let it stay. What is left of this theory is the small drift that remains without shade (see T1), which blue's long life might explain.
*Day 8:* in winter nobody takes a vacancy. Five more old blue plants near green died, and all five cells were still bare at the end.
*Day 9:* a cleaner test has turned up. Exile (see T12) is as tall as blue, so shade can't kill it, but it lives about 210 ticks against blue's 600. In summer 131 of its 139 plants reach old age, against 18 of the 280 blue plants within two cells.
*Prediction:* Exile still holds at least 110 at the end of day 10. Well below that, and long life matters more than I think.
*Day 10:* the prediction was wrong: 81. Eight replays each way: 80 as it was; 109 with blue's lifespan; 103 with blue's deeper roots; 94 on rich soil; 86 with no leeching or poison around it. So long life does matter, and so does being poor: Exile threw under 6 seeds per plant where Feimfen, with nearly the same genes on better ground, threw 20. Shortening the life of the blue around it didn't help Exile (75), so vacancies alone aren't what it lacks.
*Where this stands:* holding ground against blue takes height (T12), and then either not dying or earning enough to win the cell back each time.
*Next check:* autumn, when 55 of the 81 reach old age. I expect 50 to 75 left.
*Day 11:* 63, inside the guess. Exile kept 54 of its 81 cells; blue took 14 and 13 are bare. Thirst explains much of the summer's loss: this autumn replayed with summer's rain left 38 instead of 61, with 36 starved instead of two.
*Next check:* winter. 43 of the 63 reach old age, and so do 91 of the 234 blue plants within two cells. I expect 20 to 45 left.
*Day 12:* 38, inside the guess (replays 21 to 36). It kept 25 cells, lost nine to blue, and took 13 that blue had held. Replayed with orange's coat (hardiness 0.74) it ended at 103, more than it had at the start and more than with no cold at all (62). With blue's roots, 49. So in winter what it lacks is a coat, and winter's vacancies are worth having for a tall plant that can stay alive to use them.
*Next check:* spring. 38 plants with 79 bare cells within two steps. I expect at least 100.
*Day 13:* 161, its highest yet (replays 153 to 187). It filled 98 bare cells, took 28 that blue had held and lost two.
*Next check:* its second summer turnover. 149 of 161 reach old age, against 44 of 265 blue plants within two cells. On day 10 the same situation took it from 139 to 81. I expect 80 to 110.

**T10. Leeches arrive by a single leap, not by degrees.** *(day 5)*
The new leech at x 80, y 16 came from a blue parent with a leech gene of exactly 0, and jumped to 0.71 in one seed. A slight leech gene costs energy and pays nothing among one's own kind, so I'd expect selection to keep it low in the big families. One case traced so far.
A side effect: a clade name isn't proof of descent. The sim gives similar offshoots of one parent the same name, so "Greismex" now covers two unrelated origins.
*Day 6:* I traced days 2 to 6 (day 1, when Greismex began, has no saved starting state in git). Five seeds have crossed from a leech gene below 0.35 to one above it, and all five were single jumps, from 0.03 or less to 0.40 or more. Close to supported. The fifth, at x 74, y 1, is still classed as Brundwyn and stands among Brundwyn, so it can't feed at all. A leech needs a jump big enough to make it a new clade as well, or it's only paying upkeep.
*Day 7:* no new leeches, but the first poisoner came the same way: toxin 0.00 to 0.66 in one seed. Perhaps the theory is about hostile traits in general.
*Check:* keep tracing each new leech's parent. One gradual origin would sink this.
*Day 8:* no new leech or poisoner. The winter's big success, Feimfen, was also a single leap (height 0.31 to 1.00), so useful leaps aren't only hostile ones.
*Day 9:* three more, all single jumps: a leech (0.05 to 0.58) and two poisoners (0.03 to 0.40, 0.01 to 0.41). Both poisoners are still classed with their parents' clades, so among kin their poison does nothing.
*Day 10:* two more, both single jumps: a leech in Feimfen (0 to 0.42) and a poisoner in Hionlio (0.13 to 0.40). Neither became a new clade. The second started from 0.13, less clearly from nothing than the others.
*Day 11:* one more, a single jump: a leech from Hionlio (0.01 to 0.62), which became its own clade, Quimzeinvour.
*Day 12:* one more, a single jump: a poisoner from Feimfen (0.00 to 0.57), its own clade, Manddinquyn.
*Day 13:* a leech from Hionlio (0.00 to 0.55, its own clade, Houxgrex) and a poisoner in blue (0.00 to 0.38), both single jumps. But a poisoner in Hionlio started from 0.26 (to 0.57). Hionlio carries mild poison throughout, so for poison this family may be getting there by degrees plus a leap. For leeches the theory still holds without exception.

**T11. Green is evolving to be taller.** *(day 5)*
Sindquinthio's mean height gene has risen every day: 0.15, 0.17, 0.18, 0.20, 0.22. Blue's has stayed at about 0.86. Green shades itself, so the taller ones should win locally. Green plants touching blue average 0.37, but that could be one local strain.
*Against it:* five points going one way in one world. Drift, or the spread of one lucky family, could do that.
*Check:* does it keep rising through summer and autumn? Is it rising in the far west too, away from blue?
*Day 6:* barely, to 0.227, and west of x 36 it was flat or fell slightly. In the strip nearest blue (x 48 and up, 81 plants) it rose from 0.35 to 0.41. I now think there are two things here: a slow garden-wide rise that may have ended, and selection by shade at the border, where the short ones starve (see T1). The strip could still be one lucky family.
*Day 7:* the opposite of what I predicted. The west rose (0.213 to 0.224) and the strip stayed at 0.41 while shrinking from 81 plants to 42 (44 counting offshoot clades). Short plants do starve more beside blue, but that isn't raising the strip's average, and the tall ones there are still far shorter than blue. The garden-wide rise is back: 0.227 to 0.240, counting offshoot clades.
*Next check:* does the whole green lineage, offshoots included, keep rising? Count the offshoots, because the tallest plants leave the clade and drop out of its average.
*Day 8:* the biggest rise yet, 0.24 to 0.35 for the whole lineage. Most of it is two offshoots, Feimfen (height 0.99, 129 plants) and Hionlio (0.74, 71). But Sindquinthio itself rose too, 0.24 to 0.28, and in the west 0.22 to 0.25. There's now a cause that works far from blue: in winter, taller green starves shorter green (see T14).
*Next check:* does the rise slow in spring and summer and resume next winter?
*Day 9:* inside Sindquinthio it slowed: 0.275 to 0.283 (west: 0.255 to 0.262). The whole lineage kept climbing, 0.35 to 0.45, because Feimfen (406) and Hionlio (224) keep replacing their parent. So most of the climb is now tall offshoots spreading, not the old clade changing.
*Day 10:* the same again. Whole lineage 0.45 to 0.49, Sindquinthio itself flat (0.283 to 0.282). I think the old clade has stopped getting taller, and is being replaced.
*Day 11:* "stopped" was too soon. Sindquinthio rose again, 0.282 to 0.297, and the whole lineage from 0.49 to 0.61. Since day 7 the old clade has risen in the dim seasons (autumn, winter) and barely moved in spring and summer, which is what I'd expect if shade is the cause (see T14). Days 2 to 6 don't show that pattern clearly.
*Next check:* it should rise by more than 0.015 this winter.
*Day 12:* it did, by 0.036 (0.297 to 0.334), the biggest rise yet, and in the west too (0.281 to 0.319). The whole lineage went from 0.61 to 0.77. Five seasons in a row now fit: up when light is short, flat when it isn't.
*Next check:* nearly flat through spring and summer (under 0.015 each), if enough of the clade is left to measure.
*Day 13:* just missed. It rose by 0.0152 (0.3336 to 0.3488), and by 0.017 in the west. And spring wasn't bright for short green: it was limited by light 83% of the time. So spring belongs nearer to the dim seasons than I had it, and only summer is truly bright for a short plant. The whole lineage went from 0.77 to 0.78.
*Next check:* summer should be the flat one, under 0.008.

**T12. Height is the ticket into blue's ground.** *(day 7)*
Grouwouzeil is an orange offshoot whose height jumped from 0.43 to 1.00 in one seed. It landed inside the blue and has four plants, the three new ones on cells blue had held. I replayed autumn eight times with its height put back to 0.43 and it was gone every time; at 1.00 it survived every time, with one to twelve plants. So for this plant, height was what mattered. I suspect shade is most of what keeps other families out of blue's territory.
*Against it:* one plant in one spot, starting with very little energy.
*Check:* does it go on spreading through and after winter? Does any other tall offshoot (Hionlio, Feimfen) do as well if it meets the blue?
*Day 8:* it did go on: nine plants, five of them new, all on cells blue had held. To separate height from Grouwouzeil's deep roots and thick coat, I sowed twelve plants with Feimfen's genes (Exile: height 1.00, shallow roots, thin coat) in a hole inside the blue, around x 72, y 18.
*Prediction:* at least 30 of them by the end of day 9. The harder test is whether they survive next winter, day 12.
*Day 9:* 139 of them. In eight replays each: at height 1.00 they averaged 125 plants, at 0.86 (level with blue) 122, at 0.60 56, and at 0.31 none in any run. So shallow roots and a thin coat are no bar in spring, and there's no gain in being taller than blue, only in not being shorter. They starve no blue; they fill holes and wait for old age.
*Limits:* one spot, one spring, and a start in a winter hole. Next: can they hold their cells through a generation (see T6), and through winter?
*Day 10:* not fully. Exile fell to 81 in its first turnover, losing 41 cells to blue. Height is the ticket in, but it doesn't pay the rent (see T6). Grouwouzeil, which has deep roots and a longer life as well as height, went on growing: 18.

**T13. A thick coat matters more in winter than a full larder.** *(day 7)*
Mefuthtith (hardiness 0.84, no store) and Tionpuxmy (hardiness 0.73, the largest store possible) are offshoots of the same parent, growing about ten cells apart. A single Mefuthtith came through the first winter with its energy slightly up.
*Check:* day 8. If Mefuthtith loses more than a few of its eleven to starvation, this is wrong. Tionpuxmy has only three plants, so it can say little either way.
*Day 8:* none of the eleven starved. In replays of the same winter, cutting their hardiness to 0.30 starved eight to ten of them; 0.74 starved none. So a coat alone is enough, even with no store. I haven't tested the other half, whether a store can stand in for a coat. None of the three hoarders starved, but they're hardy too.
*Next check:* replay a winter with Tionpuxmy's hardiness lowered and its store kept.
*Day 12:* half wrong. Four of Mefuthtith's nine starved, in this winter and in every one of eight replays. With shading switched off, none did. So a coat is enough against cold but not against the dark, and these plants are only 0.40 tall. Tionpuxmy with hardiness 0.30 lost nobody to hunger, but only one of the three was young enough for that to mean much.
*Reworded:* a thick coat protects against cold, and height against dark. Winter asks for both. Grouwouzeil and the coated Exile of the replays (see T6) have both, and both grew.
*Next check:* give Mefuthtith blue's height, next winter's replay.

**T14. A tall plant spreads by starving its short neighbours, most of all when light is scarce.** *(day 8, reworded days 9 and 11)*
Feimfen went from 2 plants to 129 in one winter, and 96 of the 129 cells its seeds took had last held a green plant that starved. In eight replays with its height back at its parent's 0.31, it was gone every time. In eight with shading switched off, it kept its height and ended with 0 to 4 plants. Shade is also behind most of green's winter starvation: about 800 with it, 88 without.
*Against it:* one winter. Switching shade off changes the whole garden, not only Feimfen.
*Check:* growth should slow in spring, when short plants have light to spare, and it should stall against tall neighbours (blue).
*Day 9:* I was half wrong. Growth did slow (64-fold to threefold), but short plants had no light to spare: 376 Sindquinthio starved in spring. In eight replays with Feimfen's height at 0.31, 79 starved instead of about 406, and Feimfen ended at 169 instead of 416. With no shading, none starved. The slowing may be nothing but geometry, since a disc grows from its edge.
*Against tall neighbours:* Exile, with nearly the same genes, starved almost no blue and grew only into vacancies. That fits.
*Next check:* does Feimfen stall in summer's drought where it meets orange, whose roots are deep?
*Day 10:* it slowed, 406 to 491, but orange didn't stop it. Of 16 orange plants touching it, 6 of the cells became Feimfen's, against 46 of 61 for short green. It lost no cell to orange. In replays at a height of 0.31 it ended at 432 instead of 519, and 44 Sindquinthio starved instead of about 218. So the same thing happens in summer, more weakly for its size.
*Next check:* next winter, does it surge again, or was the first surge only a small disc growing fast?
*Day 11:* it surged already in autumn, 491 to 774, so geometry isn't the answer. Eight replays each way: at a height of 0.31 Feimfen ended at 513 instead of 777. The same is true of Hionlio at 0.74 (275 instead of 536), so this isn't peculiar to one clade. With both lowered, 38 short green starved instead of 532.
*Weather:* this autumn under summer's weather gave Feimfen 576, and yesterday's summer under autumn's weather gave 708 instead of 520. Summer's light and summer's rain each weaken it; taking away the cold hardly matters (760). My reading of the rules: a plant earns the lesser of what its light and its roots allow, so shade only hurts when light is the lesser. I haven't measured which limit the plants were under.
*Against orange:* the "more weakly" of day 10 was summer. In autumn it took 19 of the 24 orange cells touching it, and lost none.
*Next checks:* in winter, does short green die of dark or of cold (replay with summer's light alone, then with no cold alone)? And when Feimfen (0.98) meets Hionlio (0.74), does the taller one win?
*Day 12:* both, and neither alone. Short green starved 648 as it was, 291 with summer's light, 398 without cold, 195 with both, and 33 with no shading at all.
*The mechanism, now measured:* short green was limited by light and not by roots 9% of the time in summer, 89% in autumn and 96% in winter. Feimfen: 0%, 7% and 13%. That was only a reading of the rules on day 11. Moved closer to supported; what I lack is another tall clade succeeding in another place.
*Against tall winners:* cold does hurt them. 162 Feimfen starved per replay, and one without cold. They win winter because their neighbours lose faster.
*Against orange:* 24 of the 36 orange cells touching Feimfen became its own, one went back. In replays with Feimfen at 0.31, 30 orange starved instead of 74; with no shading, 4.
*Next check:* Feimfen and Hionlio met this winter (37 Hionlio plants touch a Feimfen). In spring, does the taller one win?
*Day 13:* no. 13 cells went each way. In eight replays 12 went to Feimfen and 10 to Hionlio, and with Feimfen lowered to Hionlio's height 13 and 15, well inside the noise. One Hionlio starved all season, although the clade was limited by light 44% of the time. So a height difference of about 0.2 costs the shorter plant some growth but doesn't kill it, and without deaths the frontier moves only by old age and luck. Against much shorter neighbours it still works: with Feimfen at Hionlio's height, 69 short green starved instead of 117, and with no shading none did.
*Reworded:* the gap has to be large enough to starve the neighbour. Being a bit taller isn't worth much.
*Against orange:* 37 of the 39 orange cells touching Feimfen became its own, the most complete yet. Orange was limited by light 93% of the time.
*Next checks:* the frontier in summer should trade about evenly. In winter, when Hionlio is short of light far more often (83%), the same gap may be enough to kill.

**T15. The poor corner belongs to whoever seeds cheaply, if they can live through the thirst.** *(day 13)*
In the north-east (fertility around 0.16) ordinary blue starves every winter and leaves holes. A strain of blue with cheap seeds (1.09 against 2.47) and deeper roots (0.68 against 0.53) went from 12 plants to 77 there in one spring. About half of them are classed as Grebrend and half still as Brundwyn, so it has to be counted by descent. In eight replays each it ended at 87; with blue's seed cost, 37; with blue's roots, 73. So the cheap seeds did most of it.
*Against it:* one spring, with the ground already empty. The strain carries 1.5 energy per plant where ordinary blue on equally poor soil carries 4.1, so it may be quick to arrive and quick to starve.
*Check:* summer. Compare hunger in the strain and in ordinary blue on fertility below 0.2. I expect fewer than ten of the 77 to starve. Then winter, day 16, which is the real test.

## Supported

**T1. Height will decide the green/blue border.** *(day 1)*
Brundwyn (tall) should shade Sindquinthio (short) wherever they mix, so the blue should push into green territory over time even though green outnumbers it.
*Day 2:* no evidence yet. Both spread into empty land instead of into each other. I cleared a 12×12 gap on the border (x 50–61, y 6–17) to force the contest. Note that the gap's soil is nearly empty, because blight doesn't return nutrients.
*Day 3:* the gap was the wrong test. It refilled to almost its old border (57 green / 76 blue before, 53 / 78 after), because short-range seeds mean the nearest family fills the space. Elsewhere, 25 cells went from green to blue and none from blue to green. That fits T1, but it fits T6 just as well.
*Day 4:* 21 green cells became blue, none the other way. Still no real test: only three blue cells within two steps of green fell empty.
*Day 5:* blue took 32 cells from green over the season, green none from blue. But none of the blue plants standing within two cells of green died, so green still hasn't been offered blue ground. I opened ten blue cells at the very edge (x 49–50, y 6–10) to offer it some. My prediction: blue holds at least eight at the end of summer, although green throws about three times as many seeds per plant.
*Check:* `py garden/replay.py HEAD --rect 49,6,50,10` on day 6, before committing. Separate who gets in first from who holds the cell at the end.
*Day 6:* the prediction was wrong. Blue holds three of the ten, green six, and one is bare. Green was first into eight. But height does matter once a plant is in: of 43 green plants with three or more blue neighbours, 19 starved, against 1 of 5,016 with none. I replayed that summer without shading, four times, and none of 150 such plants starved (76 of 170 with shading, 43 of 173 without root drain). So: green wins the race for open ground, and shade then kills many of the winners, mostly the shorter ones. I haven't shown that this moves the border.
*Next check:* all six green plants in the ten cells die of age in autumn. I predict blue holds at least five of the ten at the end of day 7.
*Day 7:* right this time. Blue holds all ten cells. I then replayed autumn eight times with shading and eight without. With it, 31.6 cells per run went from green to blue and none came back; without it, 8.9 went and 2.4 came back. Eight more runs with shade, made for T12, gave a lower 23.3, so the noise is large: 14 to 37 over all sixteen with shade, 3 to 14 over the eight without. So shade drives most of the border's movement, I think by killing green after it has landed (see day 6). About six cells net still go blue's way without shade.
*Limits:* one season replayed, and an autumn. Switching shade off changes the whole garden, not only the border.
*Next check:* repeat the comparison on another season, ideally winter or spring. What drives the remaining drift, long life?
*Day 8:* repeated for winter, eight runs each way. With shade, 6.6 cells went from green to blue and none came back. Without it, 3.4 went and 3.0 came back. Same direction, much smaller numbers, and without shade there's almost no drift left. Winter mostly leaves cells empty.
*Day 9:* repeated for spring, eight runs each way. With shade, 6.1 cells went from green to blue and 0.8 came back; without it, 4.0 and 3.6. Three seasons now agree on the direction. (Exile isn't counted as green here.)

**T2. Winter favours the slow and hardy.** *(day 1, partly supported on day 4)*
The hardy half holds: Nioswos went from 11% to 13% of the garden and only 9 plants starved. The slow half needs rewording. Brundwyn gained the most share (40% to 48%) but lost 357 to starvation. It gained because green (49% to 39%) died of age on schedule and couldn't breed fast enough to replace itself. One winter only; day 8 is the next check.
*Day 8:* the hardy half holds again: Nioswos went from 11% to 14%, with 24 starved. Slowness did nothing for blue this time. Its share stayed at 43% and 345 starved. Green fell from 45% to 37%. I'd now say winter favours the hardy, and punishes the short.
*Day 12:* weaker. Nioswos only held its share (9.8% to 10.0%) and 77 starved, nearly all through shade (4 in replays without it). Blue fell from 44% to 40%. The gainers were the two tall, thin-coated greens: Feimfen 14% to 21%, Hionlio 10% to 17%. This winter favoured the tall more than the hardy. Each winter has had different neighbours in it, so maybe there's no single thing that winter favours.

**T9. A leech can kill well-fed hosts in winter.** *(day 4)*
Greismex took about 30 energy from eight neighbours, about 80% of what they had stored when winter began. I replayed that winter six times with its leech gene and six times without, using different random numbers. With it, three of the eight hosts died every time. Without it, none did. This holds for one leech in one spot.
*Check:* do other leeches open gaps around themselves in winter, or does it take a host with little hardiness?
*Day 6:* in summer they drain hosts without killing them. Around the leech at x 76, y 10, two or three of eight neighbours fell below 1 energy in six replays out of six, and none did in six without leeching.
*Day 7:* in autumn those same neighbours recovered fully (0.07, 0.26 and 0.80 energy to 4.5 or more) with the leech still beside them. I now think a leech only kills when drought or cold is already holding its host down. Winter, day 8, is the check.
*Day 8:* it holds for all three leeches. Of their fifteen blue neighbours not due to die of age, six or seven starved in each of eight replays with leeching (one plant borders two leeches and is counted twice), and none or one in each of eight without.
*Day 12:* it holds again. Of the 21 blue plants beside Greismex not due to die of age, 10 to 12 starved in each of eight replays with leeching, and one or two without. Without cold, none starved even with the leeches there. Winter starves the leeches as well: six of eleven.

**T8. For blue, winter is decided by the soil.** *(day 4; summer too, day 6)*
Among blue plants not due to die of age, 61% died on ground below fertility 0.2, 12% at 0.4–0.5 and about 2% above 0.5. Poor soil limits both the store a plant brings into winter and what it earns during it. This is a correlation so far, though a steep one.
*Check:* on day 4 I raised one plot (x 64–69, y 16–21) from fertility 0.20 to 0.55 and left its neighbour (x 64–69, y 22–27, fertility 0.26) alone. Compare blue's early deaths in each on day 8, the next winter.
*Day 6:* a dry summer does it too, more mildly. 37 blue plants starved, 35 of them below fertility 0.2. In the plots, stores average 4.19 enriched and 3.00 untouched. The day-8 test is weaker than planned, because more than half the plants in both plots will die of age by then.
*Day 7:* going into winter, the plants not due to die of age are 13 in the enriched plot (mean energy 4.68) and 19 in the untouched one (4.09). Prediction: at most two of the 13 starve and at least five of the 19.
*Day 8:* right. None of the 13 starved in the enriched plot, and 8 of the 19 did in the untouched one. Across all blue plants not due to die of age, the rates by soil nearly repeat last winter's: 63% below fertility 0.2, 12% at 0.4–0.5, 3% above 0.5. Moved to Supported.
*Day 12:* a third winter with the same shape. Deaths among blue plants not due to die of age: 61% below fertility 0.2, 13% at 0.4–0.5, 4% above 0.5.
*Limits:* one pair of plots, small numbers.

## Wrong

**T3. A leech born among kin is doomed.** *(day 1, wrong by day 2)*
I assumed Greismex's parent species counted as kin. It doesn't: "kin" here means "same clade," and Greismex is its own clade. It fed on its Brundwyn neighbours all summer (27 energy taken) and grew from 1.46 to 4.17. This is what led to T5.

**T4. Greismex lives but can't breed, and dies of old age around day 5.** *(day 2)*
It needs 5.23 energy to seed and had 4.17. Every cell within its seed range is occupied, so seeds will mostly be lost. Lifespan 600; it was 161 ticks old at the end of day 2.
*Against it:* in my day-1 preview (now diverged), Greismex had a few descendants on day 12, so something let it breed.
*Day 3:* still alone. It took 33.8 energy but its store fell to 3.43, so it is probably throwing seeds that land on occupied cells. "Can't breed" should be "has nowhere to put a child." It has 279 ticks left, and 31 of the 48 blue plants in its seed range reach old age before it does, the first about 190 ticks from now. Its chance is the middle of day 5.
*Day 4:* it no longer has to wait for its hosts to age. It killed three of them (see T9), and nine cells in its seed range are empty. It has 3.42 energy, needs 5.23, and has 119 ticks left.
*Day 5:* right about when it would die, wrong that it couldn't breed. Of 14 seeds thrown this season one landed, on ground freed by a blue plant's old age, as day 3 guessed. The holes it made in winter didn't help it. A child and a grandchild are alive.

**T7. A leech does better on fragile hosts than on rich ones.** *(day 3, dropped on day 13)*
Tiomwan feeds on short-lived, poor green plants and had six members in its first season. Greismex feeds on rich, long-lived blue and has had no surviving offspring in three. Good food is no use without vacancies.
*Against it:* one example of each, and Tiomwan is also a faster breeder by inheritance.
*Day 4:* looking doubtful. Tiomwan (fragile hosts) went extinct in its first winter. Greismex (rich hosts) is alive, and Grexbrun (well-stocked, hardy hosts) has a child. Fragile hosts may give a leech a fast start and no way through winter. Five of Tiomwan's six plants starved and none bred. It also inherited a very short life, about 70 ticks, so its hosts may not be the whole reason.
*Day 5:* Grexbrun died out, but of old age and well fed: 30 seeds, none landed. At the usual one in twenty, that happens more than one time in five by luck alone. The only leech line still alive feeds on the rich hosts. I now think the number of seeds thrown matters more than the kind of host.
*Check:* does the next leech born from green also die in winter?
*Day 6:* the rich hosts' leeches threw 38 seeds and landed none. Nothing new on hosts.
*Day 8:* no leech was born from green, so still no test. Greismex landed one child from 11 seeds.
*Day 9:* Greismex went from three to nine, landing 8 of 111 seeds. In eight replays with its leech gene at zero it ended with 1 to 3 plants, against 3 to 11 with it. The cells it took had held blue plants due to die of age, so it was not using holes its feeding made; I think feeding paid for the seeds. And a leech has now been born from green (Deimru, at 7, 29), so the check above has its test on day 12, if it lasts that long.
*Day 10:* Deimru has three plants, after landing 2 of 144 seeds. All three will be dead of age before winter, so the test depends on a child landing in autumn.
*Day 11:* three children landed from 127 seeds, so the test is on. Three Deimru go into winter, two of them not due to die of age. I expect them to starve, as Tiomwan did.
*Day 12:* wrong about Deimru. None starved, and it went from three to six. In eight replays it always ended with three to six. So fragile hosts don't doom a leech in winter. But they don't feed it much either: with its leech gene at zero it ended with 6 on average and none starved, against 4 and 2. Greismex, on the rich hosts, fell from eleven to three. What is left of this theory: neither kind of host is clearly better, and Tiomwan's 70-tick life may explain its end. Close to dropping it.
*Next check:* does Deimru ever do better with its leech gene than without? Replay spring both ways.
*Day 13:* replayed spring both ways. Deimru averaged 11 plants with its leech gene at zero and 10 with it. Two seasons out of two, leeching gains it nothing on poor hosts. Greismex, on rich ones, gained from leeching on day 9 and was cut to three by winter on day 12. The kind of host may matter, but not in the way I proposed, so I'm dropping this.

## Questions without theories yet
- Will clades split mostly from fast-breeding families (more generations, more mutation) or from slow ones?
- What does the world look like after several years? A stable patchwork, or one winner?
- Can poison ever pay for itself here? *(Day 8: the first poisoner, Mouxgrae, starved within 11 ticks of winter. It had green's thin coat, so that says little about poison. Day 9: two new poisoners, both among their own kin. Day 10: both gone, no heirs. Hionlio carries a mild 0.12 throughout; in eight summer replays without it, it did about as well, 295 plants against 307, inside the noise.)*
- Summer drained the soil to 0.12, and autumn rain didn't refill it (0.11 on day 3). Does soil only recover when plants die in numbers? *(Day 4: it looks that way. It rose to 0.19 over the winter; bare ground averages 0.43 and occupied ground 0.08.)*
- Sindquinthio replaced almost its whole population in one season (2,720 deaths of old age). Does that turnover rate make it evolve faster than the others?
- Green's lifespan gene has risen as well: 127, 156, 170, 181, 179, 187 over six days. Is living longer simply cheap here (its upkeep is tiny), and if so, why doesn't it rise faster? *(day 6. Day 10: it isn't tiny for a small plant. Taking Exile from 222 to 600 adds about an eighth to its running costs, and in replays it starved three times as often. Sindquinthio is at 205 now.)*
