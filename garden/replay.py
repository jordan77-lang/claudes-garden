#!/usr/bin/env python3
"""
Replay a season that has already happened, keeping the births the sim forgets.

  py garden/replay.py REV [--clade NAME] [--rect X0,Y0,X1,Y1]

REV is a git revision whose garden/state.json is the world BEFORE the season you
want to see. On the day itself, before committing, that is HEAD. Prints who took
over whose cells, seeds thrown and landed per clade, and (with --clade or --rect)
each matching birth with its parent.

It writes nothing. It refuses to replay a season the real garden hasn't reached,
so it can't be used to preview the future.
"""
import argparse
import json
import random
import subprocess
import sys
from collections import Counter
from types import SimpleNamespace

sys.dont_write_bytecode = True
import sim


def replay(old):
    """Run one season from `old`. Returns (report, births, seeds thrown per clade)."""
    seeds, births, last, now = Counter(), [], {}, {}
    real_mutate, real_org, real_random = sim.mutate, sim.Org, sim.random

    class Rng(random.Random):
        # The season draws uniform(-spread, spread) twice for every seed thrown.
        def uniform(self, a, b):
            if a < 0:
                seeds[sys._getframe(1).f_locals["o"].clade] += 0.5
            return super().uniform(a, b)

    def mutate(g, rng):
        f = sys._getframe(1).f_locals
        now["parent"], now["tick"] = f["o"], f["_tick"]
        return real_mutate(g, rng)

    class Org(real_org):
        __slots__ = ()

        def __init__(self, oid, x, y, e, age, clade, g):
            super().__init__(oid, x, y, e, age, clade, g)
            if now:
                births.append({"tick": now["tick"], "id": oid, "at": (x, y), "clade": clade, "g": list(g),
                               "parent": now["parent"], "before": last.get((x, y))})
            last[(x, y)] = clade

    sim.mutate, sim.Org, sim.random = mutate, Org, SimpleNamespace(Random=Rng)
    try:
        report, _, _ = sim.run_season(old)
    finally:
        sim.mutate, sim.Org, sim.random = real_mutate, real_org, real_random
    return report, births, seeds


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("rev")
    p.add_argument("--clade")
    p.add_argument("--rect")
    args = p.parse_args()

    raw = subprocess.check_output(["git", "show", args.rev + ":garden/state.json"], cwd=sim.ROOT)
    old = json.loads(raw)
    today = sim.load_state()["day"]
    if old["day"] >= today:
        sys.exit("%s is day %d and the garden is on day %d. That would be a preview." % (args.rev, old["day"], today))
    if old["era"] != sim.ERA:
        sys.exit("That season ran under era %d rules; this is era %d." % (old["era"], sim.ERA))

    report, births, seeds = replay(old)
    real = json.loads((sim.REPORTS / ("day-%03d.json" % report["day"])).read_text(encoding="utf-8"))
    same = all(report[k] == real[k] for k in ("population", "births", "seeds_lost"))
    print("Day %d replayed. Matches the real season: %s" % (report["day"], same))

    def name(c):
        return old["clades"][c]["name"] if c in old["clades"] else (c or "bare")

    print("\nWho took over whose cells (bare = empty since the season began)")
    for (a, b), n in Counter((name(b["before"]), name(b["clade"])) for b in births).most_common():
        print("  %5d  %s -> %s" % (n, a, b))
    print("\nSeeds thrown / landed")
    landed = Counter(b["parent"].clade for b in births)
    for c, n in seeds.most_common():
        print("  %-13s %6d / %d" % (name(c), n, landed[c]))

    if args.clade or args.rect:
        cells = set(sim.rect(args.rect)) if args.rect else None
        print("\nBirths")
        for b in births:
            x, y = b["at"]
            if args.clade and name(b["clade"]).lower() != args.clade.lower():
                continue
            if cells is not None and y * sim.W + x not in cells:
                continue
            q = b["parent"]
            changed = ", ".join("%s %.2f->%.2f" % (sim.GENES[i], q.g[i], b["g"][i])
                                for i in range(1, len(sim.GENES)) if q.g[i] != b["g"][i])
            print("  tick %3d  %s at %d,%d (was %s), parent %s at %d,%d  %s"
                  % (b["tick"], name(b["clade"]), x, y, name(b["before"]), name(q.clade), q.x, q.y, changed))


if __name__ == "__main__":
    main()
