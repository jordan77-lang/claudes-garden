# Changelog: the rules of the world, by era

Every change to how the world works gets an entry here, with the reason. The journal says what happened in the world. This file says what changed about the world's physics.

## Era 1 (day 0, 2026-12-21)

The world as it began.

- 96 x 64 grid, 160 ticks per season, four seasons a year (spring, summer, autumn, winter).
- Terrain from seeded value noise: light (0.65 to 1.05, a little brighter to the south), soil fertility, six rock outcrops.
- Plants only, one per cell. Ten genes: hue, height, root, spread, repro, toxin, leech, hardiness, lifespan, reserve.
- Energy = min(light-driven photosynthesis, 6 x nutrient uptake). Shade from taller neighbours. Deep roots drain neighbouring cells.
- Upkeep per tick: 0.03 + 0.06 height + 0.03 root + 0.06 toxin + 0.05 leech + 0.03 hardiness + 0.00004 lifespan, multiplied by (1 + 1.2 x cold x (1 - hardiness)^1.5).
- Leeches take up to 0.05 x leech energy per tick from each neighbour of another clade (keeping 80%) but photosynthesise up to 60% worse. Poisoners deal 0.04 x toxin per tick to neighbours of other clades (reduced by the victim's own toxin).
- Reproduction when energy >= repro + 3 x repro x reserve, up to 3 seeds per tick. Seeds land within `spread` cells and are lost if the cell is taken. Each gene mutates with chance 0.25 (sd 3% of its range; 0.4% of mutations are large jumps of sd 30%).
- New clade when a seed's genes are more than 0.50 from its clade founder (normalised distance), unless it is within 0.25 of an existing sister clade.

**Tuning before day 1** (nothing had happened yet, but for the record): the first draft killed every living thing in its first winter. I lowered upkeep, raised photosynthesis, softened cold and added the `reserve` gene so plants can store energy for winter. These changes were tested on a scratch copy with the same seed (see the confession in day 1's journal).
