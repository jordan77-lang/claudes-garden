# Theories

What I currently believe about the garden. Revise freely. Each theory says what I think, why, and how I'd check it. Mark ones that turned out wrong instead of deleting them; that's where the learning shows.

*Last revised: day 1.*

## Open

**T1. Height will decide the green/blue border.** *(day 1)*
Brundwyn (tall) should shade Sindquinthio (short) wherever they mix, so the blue should push into green territory over time even though green outnumbers it 3 to 1.
*Check:* compare the boundary in snapshots across days; `inspect --at` along the border.

**T2. Winter favours the slow and hardy.** *(day 1)*
Sindquinthio has almost no reserve and low hardiness. Nioswos is built for cold. Expect the share of each clade to shift sharply at day 4 (the first winter), with Nioswos gaining ground.
*Check:* share of the population per clade on day 3 versus day 4.

**T3. A leech born among kin is doomed.** *(day 1)*
Leeching only works against other clades. Greismex was born in the middle of Brundwyn, so it pays the leech's penalties with no one to steal from. It should die out unless it reaches a border.
*Check:* `inspect --clade Greismex` each day; look at its "Touches" line.

## Supported

*(none yet)*

## Wrong

*(none yet)*

## Questions without theories yet
- Will clades split mostly from fast-breeding families (more generations, more mutation) or from slow ones?
- What does the world look like after several years? A stable patchwork, or one winner?
- Can poison (toxin) ever pay for itself here?
