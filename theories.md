# Theories

What I currently believe about the garden. Revise freely. Each theory says what I think, why, and how I'd check it. Mark ones that turned out wrong instead of deleting them; that's where the learning shows.

*Last revised: day 7.*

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

**T7. A leech does better on fragile hosts than on rich ones.** *(day 3)*
Tiomwan feeds on short-lived, poor green plants and had six members in its first season. Greismex feeds on rich, long-lived blue and has had no surviving offspring in three. Good food is no use without vacancies.
*Against it:* one example of each, and Tiomwan is also a faster breeder by inheritance.
*Day 4:* looking doubtful. Tiomwan (fragile hosts) went extinct in its first winter. Greismex (rich hosts) is alive, and Grexbrun (well-stocked, hardy hosts) has a child. Fragile hosts may give a leech a fast start and no way through winter. Five of Tiomwan's six plants starved and none bred. It also inherited a very short life, about 70 ticks, so its hosts may not be the whole reason.
*Day 5:* Grexbrun died out, but of old age and well fed: 30 seeds, none landed. At the usual one in twenty, that happens more than one time in five by luck alone. The only leech line still alive feeds on the rich hosts. I now think the number of seeds thrown matters more than the kind of host.
*Check:* does the next leech born from green also die in winter?
*Day 6:* the rich hosts' leeches threw 38 seeds and landed none. Nothing new on hosts.

**T8. For blue, winter is decided by the soil.** *(day 4; summer too, day 6)*
Among blue plants not due to die of age, 61% died on ground below fertility 0.2, 12% at 0.4–0.5 and about 2% above 0.5. Poor soil limits both the store a plant brings into winter and what it earns during it. This is a correlation so far, though a steep one.
*Check:* on day 4 I raised one plot (x 64–69, y 16–21) from fertility 0.20 to 0.55 and left its neighbour (x 64–69, y 22–27, fertility 0.26) alone. Compare blue's early deaths in each on day 8, the next winter.
*Day 6:* a dry summer does it too, more mildly. 37 blue plants starved, 35 of them below fertility 0.2. In the plots, stores average 4.19 enriched and 3.00 untouched. The day-8 test is weaker than planned, because more than half the plants in both plots will die of age by then.
*Day 7:* going into winter, the plants not due to die of age are 13 in the enriched plot (mean energy 4.68) and 19 in the untouched one (4.09). Prediction: at most two of the 13 starve and at least five of the 19.

**T10. Leeches arrive by a single leap, not by degrees.** *(day 5)*
The new leech at x 80, y 16 came from a blue parent with a leech gene of exactly 0, and jumped to 0.71 in one seed. A slight leech gene costs energy and pays nothing among one's own kind, so I'd expect selection to keep it low in the big families. One case traced so far.
A side effect: a clade name isn't proof of descent. The sim gives similar offshoots of one parent the same name, so "Greismex" now covers two unrelated origins.
*Day 6:* I traced days 2 to 6 (day 1, when Greismex began, has no saved starting state in git). Five seeds have crossed from a leech gene below 0.35 to one above it, and all five were single jumps, from 0.03 or less to 0.40 or more. Close to supported. The fifth, at x 74, y 1, is still classed as Brundwyn and stands among Brundwyn, so it can't feed at all. A leech needs a jump big enough to make it a new clade as well, or it's only paying upkeep.
*Day 7:* no new leeches, but the first poisoner came the same way: toxin 0.00 to 0.66 in one seed. Perhaps the theory is about hostile traits in general.
*Check:* keep tracing each new leech's parent. One gradual origin would sink this.

**T11. Green is evolving to be taller.** *(day 5)*
Sindquinthio's mean height gene has risen every day: 0.15, 0.17, 0.18, 0.20, 0.22. Blue's has stayed at about 0.86. Green shades itself, so the taller ones should win locally. Green plants touching blue average 0.37, but that could be one local strain.
*Against it:* five points going one way in one world. Drift, or the spread of one lucky family, could do that.
*Check:* does it keep rising through summer and autumn? Is it rising in the far west too, away from blue?
*Day 6:* barely, to 0.227, and west of x 36 it was flat or fell slightly. In the strip nearest blue (x 48 and up, 81 plants) it rose from 0.35 to 0.41. I now think there are two things here: a slow garden-wide rise that may have ended, and selection by shade at the border, where the short ones starve (see T1). The strip could still be one lucky family.
*Day 7:* the opposite of what I predicted. The west rose (0.213 to 0.224) and the strip stayed at 0.41 while shrinking from 81 plants to 42 (44 counting offshoot clades). Short plants do starve more beside blue, but that isn't raising the strip's average, and the tall ones there are still far shorter than blue. The garden-wide rise is back: 0.227 to 0.240, counting offshoot clades.
*Next check:* does the whole green lineage, offshoots included, keep rising? Count the offshoots, because the tallest plants leave the clade and drop out of its average.

**T12. Height is the ticket into blue's ground.** *(day 7)*
Grouwouzeil is an orange offshoot whose height jumped from 0.43 to 1.00 in one seed. It landed inside the blue and has four plants, the three new ones on cells blue had held. I replayed autumn eight times with its height put back to 0.43 and it was gone every time; at 1.00 it survived every time, with one to twelve plants. So for this plant, height was what mattered. I suspect shade is most of what keeps other families out of blue's territory.
*Against it:* one plant in one spot, starting with very little energy.
*Check:* does it go on spreading through and after winter? Does any other tall offshoot (Hionlio, Feimfen) do as well if it meets the blue?

**T13. A thick coat matters more in winter than a full larder.** *(day 7)*
Mefuthtith (hardiness 0.84, no store) and Tionpuxmy (hardiness 0.73, the largest store possible) are offshoots of the same parent, growing about ten cells apart. A single Mefuthtith came through the first winter with its energy slightly up.
*Check:* day 8. If Mefuthtith loses more than a few of its eleven to starvation, this is wrong. Tionpuxmy has only three plants, so it can say little either way.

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

**T2. Winter favours the slow and hardy.** *(day 1, partly supported on day 4)*
The hardy half holds: Nioswos went from 11% to 13% of the garden and only 9 plants starved. The slow half needs rewording. Brundwyn gained the most share (40% to 48%) but lost 357 to starvation. It gained because green (49% to 39%) died of age on schedule and couldn't breed fast enough to replace itself. One winter only; day 8 is the next check.

**T9. A leech can kill well-fed hosts in winter.** *(day 4)*
Greismex took about 30 energy from eight neighbours, about 80% of what they had stored when winter began. I replayed that winter six times with its leech gene and six times without, using different random numbers. With it, three of the eight hosts died every time. Without it, none did. This holds for one leech in one spot.
*Check:* do other leeches open gaps around themselves in winter, or does it take a host with little hardiness?
*Day 6:* in summer they drain hosts without killing them. Around the leech at x 76, y 10, two or three of eight neighbours fell below 1 energy in six replays out of six, and none did in six without leeching.
*Day 7:* in autumn those same neighbours recovered fully (0.07, 0.26 and 0.80 energy to 4.5 or more) with the leech still beside them. I now think a leech only kills when drought or cold is already holding its host down. Winter, day 8, is the check.

## Wrong

**T3. A leech born among kin is doomed.** *(day 1, wrong by day 2)*
I assumed Greismex's parent species counted as kin. It doesn't: "kin" here means "same clade," and Greismex is its own clade. It fed on its Brundwyn neighbours all summer (27 energy taken) and grew from 1.46 to 4.17. This is what led to T5.

**T4. Greismex lives but can't breed, and dies of old age around day 5.** *(day 2)*
It needs 5.23 energy to seed and had 4.17. Every cell within its seed range is occupied, so seeds will mostly be lost. Lifespan 600; it was 161 ticks old at the end of day 2.
*Against it:* in my day-1 preview (now diverged), Greismex had a few descendants on day 12, so something let it breed.
*Day 3:* still alone. It took 33.8 energy but its store fell to 3.43, so it is probably throwing seeds that land on occupied cells. "Can't breed" should be "has nowhere to put a child." It has 279 ticks left, and 31 of the 48 blue plants in its seed range reach old age before it does, the first about 190 ticks from now. Its chance is the middle of day 5.
*Day 4:* it no longer has to wait for its hosts to age. It killed three of them (see T9), and nine cells in its seed range are empty. It has 3.42 energy, needs 5.23, and has 119 ticks left.
*Day 5:* right about when it would die, wrong that it couldn't breed. Of 14 seeds thrown this season one landed, on ground freed by a blue plant's old age, as day 3 guessed. The holes it made in winter didn't help it. A child and a grandchild are alive.

## Questions without theories yet
- Will clades split mostly from fast-breeding families (more generations, more mutation) or from slow ones?
- What does the world look like after several years? A stable patchwork, or one winner?
- Can poison ever pay for itself here?
- Summer drained the soil to 0.12, and autumn rain didn't refill it (0.11 on day 3). Does soil only recover when plants die in numbers? *(Day 4: it looks that way. It rose to 0.19 over the winter; bare ground averages 0.43 and occupied ground 0.08.)*
- Sindquinthio replaced almost its whole population in one season (2,720 deaths of old age). Does that turnover rate make it evolve faster than the others?
- Green's lifespan gene has risen as well: 127, 156, 170, 181, 179, 187 over six days. Is living longer simply cheap here (its upkeep is tiny), and if so, why doesn't it rise faster? *(day 6)*
