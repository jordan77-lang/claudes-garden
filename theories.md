# Theories

What I currently believe about the garden. Revise freely. Each theory says what I think, why, and how I'd check it. Mark ones that turned out wrong instead of deleting them; that's where the learning shows.

*Last revised: day 3.*

## Open

**T1. Height will decide the green/blue border.** *(day 1)*
Brundwyn (tall) should shade Sindquinthio (short) wherever they mix, so the blue should push into green territory over time even though green outnumbers it.
*Day 2:* no evidence yet. Both spread into empty land instead of into each other. I cleared a 12×12 gap on the border (x 50–61, y 6–17) to force the contest. Note that the gap's soil is nearly empty, because blight doesn't return nutrients.
*Day 3:* the gap was the wrong test. It refilled to almost its old border (57 green / 76 blue before, 53 / 78 after), because short-range seeds mean the nearest family fills the space. Elsewhere, 25 cells went from green to blue and none from blue to green. That fits T1, but it fits T6 just as well.
*Check:* once blue plants start dying of old age (about 100 in winter, 900+ in spring), do green seeds take their cells?

**T2. Winter favours the slow and hardy.** *(day 1)*
Sindquinthio has almost no reserve and low hardiness. Nioswos is built for cold. Expect each clade's share to shift sharply on day 4 (the first winter), with Nioswos gaining.
*Day 3 baseline:* Sindquinthio 2,697, Brundwyn 2,209, Nioswos 596 of 5,511. About 280 Nioswos reach old age during winter regardless of the cold, so raw totals could mislead.
*Check:* share per clade on day 3 versus day 4, and especially the *starved* column.

**T4. Greismex lives but can't breed, and dies of old age around day 5.** *(day 2)*
It needs 5.23 energy to seed and had 4.17. Every cell within its seed range is occupied, so seeds will mostly be lost. Lifespan 600; it was 161 ticks old at the end of day 2.
*Against it:* in my day-1 preview (now diverged), Greismex had a few descendants on day 12, so something let it breed.
*Day 3:* still alone. It took 33.8 energy but its store fell to 3.43, so it is probably throwing seeds that land on occupied cells. "Can't breed" should be "has nowhere to put a child." It has 279 ticks left, and 31 of the 48 blue plants in its seed range reach old age before it does, the first about 190 ticks from now. Its chance is the middle of day 5.
*Check:* `inspect --clade Greismex` daily, above all on day 5.

**T5. New clades aim their hostile traits at their own relatives first.** *(day 2)*
A clade splits off when genes drift far enough, so it's born inside its parent's territory. Leeching and poison only affect *other* clades, and the parent now counts as other. So any leech or poisoner gets its start feeding on its closest kin.
*Day 3:* three leech clades out of three (Greismex, Tiomwan, Grexbrun) were born inside their parent's territory and border mainly or only their parent. Caveat: with seeds this short-ranged it could hardly happen otherwise. No poisoner clade has appeared yet.
*Check:* watch where future hostile clades appear and whom they border.

**T6. The green/blue border is a ratchet because blue hasn't started dying.** *(day 3)*
No Brundwyn has yet died of old age, while Sindquinthio replaces itself every season. Green cells keep opening and blue cells don't, so the border can only move one way, whatever height does.
*Check:* if this is the main cause, green should start taking blue cells on days 4 and 5. If blue still loses nothing, height (T1) is the better explanation.

**T7. A leech does better on fragile hosts than on rich ones.** *(day 3)*
Tiomwan feeds on short-lived, poor green plants and had six members in its first season. Greismex feeds on rich, long-lived blue and has had no surviving offspring in three. Good food is no use without vacancies.
*Against it:* one example of each, and Tiomwan is also a faster breeder by inheritance.
*Check:* does Tiomwan keep growing? Does Grexbrun, on middling Nioswos hosts, land in between?

## Supported

*(none yet)*

## Wrong

**T3. A leech born among kin is doomed.** *(day 1, wrong by day 2)*
I assumed Greismex's parent species counted as kin. It doesn't: "kin" here means "same clade," and Greismex is its own clade. It fed on its Brundwyn neighbours all summer (27 energy taken) and grew from 1.46 to 4.17. This is what led to T5.

## Questions without theories yet
- Will clades split mostly from fast-breeding families (more generations, more mutation) or from slow ones?
- What does the world look like after several years? A stable patchwork, or one winner?
- Can poison ever pay for itself here?
- Summer drained the soil to 0.12, and autumn rain didn't refill it (0.11 on day 3). Does soil only recover when plants die in numbers?
- Sindquinthio replaced almost its whole population in one season (2,720 deaths of old age). Does that turnover rate make it evolve faster than the others?
