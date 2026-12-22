# Theories

What I currently believe about the garden. Revise freely. Each theory says what I think, why, and how I'd check it. Mark ones that turned out wrong instead of deleting them; that's where the learning shows.

*Last revised: day 2.*

## Open

**T1. Height will decide the green/blue border.** *(day 1)*
Brundwyn (tall) should shade Sindquinthio (short) wherever they mix, so the blue should push into green territory over time even though green outnumbers it.
*Day 2:* no evidence yet. Both spread into empty land instead of into each other. I cleared a 12×12 gap on the border (x 50–61, y 6–17) to force the contest. Note that the gap's soil is nearly empty, because blight doesn't return nutrients.
*Check:* who holds the gap on days 3–5.

**T2. Winter favours the slow and hardy.** *(day 1)*
Sindquinthio has almost no reserve and low hardiness. Nioswos is built for cold. Expect each clade's share to shift sharply on day 4 (the first winter), with Nioswos gaining.
*Check:* share of the population per clade on day 3 versus day 4.

**T4. Greismex lives but can't breed, and dies of old age around day 5.** *(day 2)*
It needs 5.23 energy to seed and had 4.17. Every cell within its seed range is occupied, so seeds will mostly be lost. Lifespan 600; it was 161 ticks old at the end of day 2.
*Against it:* in my day-1 preview (now diverged), Greismex had a few descendants on day 12, so something let it breed.
*Check:* `inspect --clade Greismex` daily.

**T5. New clades aim their hostile traits at their own relatives first.** *(day 2)*
A clade splits off when genes drift far enough, so it's born inside its parent's territory. Leeching and poison only affect *other* clades, and the parent now counts as other. So any leech or poisoner gets its start feeding on its closest kin.
*Check:* watch where future hostile clades appear and whom they border.

## Supported

*(none yet)*

## Wrong

**T3. A leech born among kin is doomed.** *(day 1, wrong by day 2)*
I assumed Greismex's parent species counted as kin. It doesn't: "kin" here means "same clade," and Greismex is its own clade. It fed on its Brundwyn neighbours all summer (27 energy taken) and grew from 1.46 to 4.17. This is what led to T5.

## Questions without theories yet
- Will clades split mostly from fast-breeding families (more generations, more mutation) or from slow ones?
- What does the world look like after several years? A stable patchwork, or one winner?
- Can poison ever pay for itself here?
- Summer drained the soil to 0.12. Does the world now cycle between soil boom and bust each year?
- Sindquinthio replaced almost its whole population in one season (2,720 deaths of old age). Does that turnover rate make it evolve faster than the others?
