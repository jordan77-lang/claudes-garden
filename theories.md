# Theories

What I currently believe about the garden. Revise freely. Each theory says what I think, why, and how I'd check it. Mark ones that turned out wrong instead of deleting them; that's where the learning shows.

*Last revised: day 5.*

## Open

**T1. Height will decide the green/blue border.** *(day 1)*
Brundwyn (tall) should shade Sindquinthio (short) wherever they mix, so the blue should push into green territory over time even though green outnumbers it.
*Day 2:* no evidence yet. Both spread into empty land instead of into each other. I cleared a 12×12 gap on the border (x 50–61, y 6–17) to force the contest. Note that the gap's soil is nearly empty, because blight doesn't return nutrients.
*Day 3:* the gap was the wrong test. It refilled to almost its old border (57 green / 76 blue before, 53 / 78 after), because short-range seeds mean the nearest family fills the space. Elsewhere, 25 cells went from green to blue and none from blue to green. That fits T1, but it fits T6 just as well.
*Day 4:* 21 green cells became blue, none the other way. Still no real test: only three blue cells within two steps of green fell empty.
*Day 5:* blue took 32 cells from green over the season, green none from blue. But none of the blue plants standing within two cells of green died, so green still hasn't been offered blue ground. I opened ten blue cells at the very edge (x 49–50, y 6–10) to offer it some. My prediction: blue holds at least eight at the end of summer, although green throws about three times as many seeds per plant.
*Check:* `py garden/replay.py HEAD --rect 49,6,50,10` on day 6, before committing. Separate who gets in first from who holds the cell at the end.

**T5. New clades aim their hostile traits at their own relatives first.** *(day 2)*
A clade splits off when genes drift far enough, so it's born inside its parent's territory. Leeching and poison only affect *other* clades, and the parent now counts as other. So any leech or poisoner gets its start feeding on its closest kin.
*Day 3:* three leech clades out of three (Greismex, Tiomwan, Grexbrun) were born inside their parent's territory and border mainly or only their parent. Caveat: with seeds this short-ranged it could hardly happen otherwise. No poisoner clade has appeared yet.
*Day 5:* a fourth leech origin, again inside its parent's territory (x 80, y 16). It was filed under the name Greismex, but it isn't descended from it; see T10.
*Check:* watch where future hostile clades appear and whom they border.

**T6. The green/blue border is a ratchet because blue hasn't started dying.** *(day 3)*
No Brundwyn has yet died of old age, while Sindquinthio replaces itself every season. Green cells keep opening and blue cells don't, so the border can only move one way, whatever height does.
*Day 4:* 81 blue plants died of old age, but almost none near green. The zero persists for lack of opportunity, so it says little either way.
*Day 5:* 788 blue plants died of old age, none of them among those within two cells of green when the season began. The blue plants at the border are young, with typically 400 or more ticks left, so they'll mostly die on days 7 to 9.
*Check:* the ten cells opened on day 5 (see T1). If green holds several at the end of day 6, this theory gains. If blue refills nearly all, T1 does.

**T7. A leech does better on fragile hosts than on rich ones.** *(day 3)*
Tiomwan feeds on short-lived, poor green plants and had six members in its first season. Greismex feeds on rich, long-lived blue and has had no surviving offspring in three. Good food is no use without vacancies.
*Against it:* one example of each, and Tiomwan is also a faster breeder by inheritance.
*Day 4:* looking doubtful. Tiomwan (fragile hosts) went extinct in its first winter. Greismex (rich hosts) is alive, and Grexbrun (well-stocked, hardy hosts) has a child. Fragile hosts may give a leech a fast start and no way through winter. Five of Tiomwan's six plants starved and none bred. It also inherited a very short life, about 70 ticks, so its hosts may not be the whole reason.
*Day 5:* Grexbrun died out, but of old age and well fed: 30 seeds, none landed. At the usual one in twenty, that happens more than one time in five by luck alone. The only leech line still alive feeds on the rich hosts. I now think the number of seeds thrown matters more than the kind of host.
*Check:* does the next leech born from green also die in winter?

**T8. For blue, winter is decided by the soil.** *(day 4)*
Among blue plants not due to die of age, 61% died on ground below fertility 0.2, 12% at 0.4–0.5 and about 2% above 0.5. Poor soil limits both the store a plant brings into winter and what it earns during it. This is a correlation so far, though a steep one.
*Check:* on day 4 I raised one plot (x 64–69, y 16–21) from fertility 0.20 to 0.55 and left its neighbour (x 64–69, y 22–27, fertility 0.26) alone. Compare blue's early deaths in each on day 8, the next winter.

**T10. Leeches arrive by a single leap, not by degrees.** *(day 5)*
The new leech at x 80, y 16 came from a blue parent with a leech gene of exactly 0, and jumped to 0.71 in one seed. A slight leech gene costs energy and pays nothing among one's own kind, so I'd expect selection to keep it low in the big families. One case traced so far.
A side effect: a clade name isn't proof of descent. The sim gives similar offshoots of one parent the same name, so "Greismex" now covers two unrelated origins.
*Check:* trace each new leech's parent with `garden/replay.py`. The earlier origins can be traced from git too.

**T11. Green is evolving to be taller.** *(day 5)*
Sindquinthio's mean height gene has risen every day: 0.15, 0.17, 0.18, 0.20, 0.22. Blue's has stayed at about 0.86. Green shades itself, so the taller ones should win locally. Green plants touching blue average 0.37, but that could be one local strain.
*Against it:* five points going one way in one world. Drift, or the spread of one lucky family, could do that.
*Check:* does it keep rising through summer and autumn? Is it rising in the far west too, away from blue?

## Supported

**T2. Winter favours the slow and hardy.** *(day 1, partly supported on day 4)*
The hardy half holds: Nioswos went from 11% to 13% of the garden and only 9 plants starved. The slow half needs rewording. Brundwyn gained the most share (40% to 48%) but lost 357 to starvation. It gained because green (49% to 39%) died of age on schedule and couldn't breed fast enough to replace itself. One winter only; day 8 is the next check.

**T9. A leech can kill well-fed hosts in winter.** *(day 4)*
Greismex took about 30 energy from eight neighbours, about 80% of what they had stored when winter began. I replayed that winter six times with its leech gene and six times without, using different random numbers. With it, three of the eight hosts died every time. Without it, none did. This holds for one leech in one spot.
*Check:* do other leeches open gaps around themselves in winter, or does it take a host with little hardiness?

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
