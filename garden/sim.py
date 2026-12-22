#!/usr/bin/env python3
"""
The Garden: a small artificial-life world, tended once a day.

Commands (run from the project folder):
  py garden/sim.py genesis [--seed N]        create the world (only once, ever)
  py garden/sim.py season                    advance one season (= one day)
  py garden/sim.py status                    summary of the world right now
  py garden/sim.py tree                      the family tree of clades
  py garden/sim.py inspect --clade NAME      look closely at one clade
  py garden/sim.py inspect --at X,Y          look closely at one place
  py garden/sim.py look [--out FILE]         render a picture of the world now
  py garden/sim.py intervene KIND ... --why "reason"     (once per day)

Intervention kinds:
  none      --why                            choose deliberately to do nothing
  sow       --genes k=v,... --at X,Y [--radius R] [--count N] [--name NAME]
  rock      --rect X0,Y0,X1,Y1               raise rock (kills what is there)
  clear     --rect X0,Y0,X1,Y1               break rock back into soil
  fertilize --rect X0,Y0,X1,Y1 --amount A    raise soil fertility (+/-)
  blight    --rect X0,Y0,X1,Y1               kill every organism in the area
  climate   [--light D] [--rain D] [--cold D]   shift the climate for good

Standard library only. Deterministic: the same state always produces the same
season, so anything surprising can be replayed and checked.
"""

import argparse
import colorsys
import json
import math
import os
import random
import struct
import sys
import zlib
from pathlib import Path

ERA = 1  # bump only with a CHANGELOG.md entry; see CLAUDE.md

ROOT = Path(os.environ.get("GARDEN_ROOT", Path(__file__).resolve().parent.parent))
STATE = ROOT / "garden" / "state.json"
SNAPS = ROOT / "snapshots"
REPORTS = ROOT / "reports"
LOG = ROOT / "interventions.log"

W, H = 96, 64
N = W * H
TICKS = 160
SCALE = 6

GENES = ["hue", "height", "root", "spread", "repro", "toxin", "leech", "hardiness", "lifespan", "reserve"]
RANGES = {
    "hue": (0, 360), "height": (0, 1), "root": (0, 1), "spread": (1, 6),
    "repro": (0.6, 4.0), "toxin": (0, 1), "leech": (0, 1), "hardiness": (0, 1),
    "lifespan": (20, 800), "reserve": (0, 1),
}
HUE, HEIGHT, ROOTG, SPREAD, REPRO, TOXIN, LEECH, HARDY, LIFE, RESERVE = range(10)
DEFAULTS = {"hue": 120, "height": 0.4, "root": 0.4, "spread": 2, "repro": 1.5,
            "toxin": 0, "leech": 0, "hardiness": 0.3, "lifespan": 200, "reserve": 0.2}

SEASONS = [
    ("spring", {"light": 0.95, "rain": 1.2, "cold": 0.15}),
    ("summer", {"light": 1.15, "rain": 0.6, "cold": 0.0}),
    ("autumn", {"light": 0.75, "rain": 1.0, "cold": 0.3}),
    ("winter", {"light": 0.55, "rain": 0.7, "cold": 0.85}),
]

CLADE_SPLIT = 0.50   # genetic distance from a clade's founder that starts a new clade
CLADE_JOIN = 0.25    # a split joins an existing sister clade if this close to its founder


def neighbours_of(c):
    x, y = c % W, c // W
    out = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx or dy:
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H:
                    out.append(ny * W + nx)
    return out


NEIGH = [neighbours_of(c) for c in range(N)]


class Org:
    __slots__ = ("id", "x", "y", "e", "age", "clade", "g", "alive")

    def __init__(self, oid, x, y, e, age, clade, g):
        self.id, self.x, self.y, self.e, self.age, self.clade, self.g = oid, x, y, e, age, clade, g
        self.alive = True


# ---------------------------------------------------------------- state i/o

def load_state():
    if not STATE.exists():
        sys.exit("No world yet. Run: py garden/sim.py genesis")
    return json.loads(STATE.read_text(encoding="utf-8"))


def save_state(st, orgs):
    st["orgs"] = [[o.id, o.x, o.y, round(o.e, 4), o.age, o.clade, [round(v, 4) for v in o.g]]
                  for o in orgs if o.alive]
    st["soil"] = [round(v, 4) for v in st["soil"]]
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, separators=(",", ":")), encoding="utf-8")
    tmp.replace(STATE)


def unpack(st):
    orgs, grid = [], [None] * N
    for oid, x, y, e, age, clade, g in st["orgs"]:
        o = Org(oid, x, y, e, age, clade, list(g))
        orgs.append(o)
        grid[y * W + x] = o
    return orgs, grid


# ---------------------------------------------------------------- genetics

def gdist(a, b):
    s = 0.0
    for i in range(1, len(GENES)):
        lo, hi = RANGES[GENES[i]]
        d = (a[i] - b[i]) / (hi - lo)
        s += d * d
    return math.sqrt(s)


def mutate(g, rng):
    c = list(g)
    c[HUE] = (c[HUE] + rng.gauss(0, 2.5)) % 360
    for i in range(1, len(GENES)):
        if rng.random() < 0.25:
            lo, hi = RANGES[GENES[i]]
            sd = 0.3 if rng.random() < 0.004 else 0.03
            c[i] = min(hi, max(lo, c[i] + rng.gauss(0, sd * (hi - lo))))
    return c


ONSETS = ["v", "t", "k", "m", "l", "s", "r", "n", "th", "br", "qu", "z", "f", "h", "d", "sh", "gr", "p", "c", "w"]
VOWELS = ["a", "e", "i", "o", "u", "ae", "io", "y", "ou", "ei"]
CODAS = ["", "", "", "n", "l", "r", "s", "th", "x", "m", "nd"]


def make_name(rng, taken):
    for _ in range(1000):
        n = "".join(rng.choice(ONSETS) + rng.choice(VOWELS) + rng.choice(CODAS)
                    for _ in range(rng.choice((2, 2, 3))))
        n = n.capitalize()
        if n not in taken and 4 <= len(n) <= 12:
            return n
    return "Clade%d" % len(taken)


def new_clade(st, rng, genes, parent, day):
    cid = "c%d" % st["next_clade"]
    st["next_clade"] += 1
    taken = {c["name"] for c in st["clades"].values()}
    st["clades"][cid] = {"name": make_name(rng, taken), "parent": parent, "born_day": day,
                         "founder": [round(v, 4) for v in genes], "extinct_day": None, "peak": 0}
    return cid


def clade_by_name(st, name):
    for cid, c in st["clades"].items():
        if c["name"].lower() == name.lower() or cid == name:
            return cid
    sys.exit("No clade called %r. Try: py garden/sim.py tree" % name)


# ---------------------------------------------------------------- terrain

def value_noise(rng, cell):
    gw, gh = W // cell + 2, H // cell + 2
    grid = [[rng.random() for _ in range(gw)] for _ in range(gh)]
    out = []
    for y in range(H):
        for x in range(W):
            fx, fy = x / cell, y / cell
            ix, iy = int(fx), int(fy)
            tx, ty = fx - ix, fy - iy
            tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
            a = grid[iy][ix] * (1 - tx) + grid[iy][ix + 1] * tx
            b = grid[iy + 1][ix] * (1 - tx) + grid[iy + 1][ix + 1] * tx
            out.append(a * (1 - ty) + b * ty)
    return out


def normalise(v):
    lo, hi = min(v), max(v)
    return [(x - lo) / (hi - lo) for x in v]


def climate_for(st, day):
    name, base = SEASONS[(day - 1) % 4]
    off = st["climate_offset"]
    return name, {"light": max(0.05, base["light"] + off["light"]),
                  "rain": max(0.0, base["rain"] + off["rain"]),
                  "cold": min(1.0, max(0.0, base["cold"] + off["cold"]))}


def cap_of(st, c):
    return 0.3 + 1.2 * st["fert"][c]


# ---------------------------------------------------------------- the season

def run_season(st):
    day = st["day"] + 1
    sname, clim = climate_for(st, day)
    rng = random.Random(st["seed"] * 1000003 + day * 7919 + ERA)
    orgs, grid = unpack(st)
    light, soil, rock = st["light"], st["soil"], st["rock"]
    cap = [cap_of(st, c) for c in range(N)]
    Lc, Rc, Cc = clim["light"], clim["rain"], clim["cold"]
    start_counts = count_clades(orgs)

    children = {}
    for cid, c in st["clades"].items():
        if c["extinct_day"] is None and c["parent"]:
            children.setdefault(c["parent"], []).append(cid)

    births = 0
    seeds_lost = 0
    deaths = {}       # clade -> {"starved": n, "old": n}
    taken = {}        # clade -> energy taken from others by leeching
    lost_to = {}      # clade -> energy lost to leeches/toxins
    poisoned = {}     # clade -> toxin damage dealt

    def die(o, cause):
        o.alive = False
        c = o.y * W + o.x
        grid[c] = None
        soil[c] += 0.25 + 0.15 * o.g[HEIGHT]
        d = deaths.setdefault(o.clade, {"starved": 0, "old": 0})
        d[cause] += 1

    regen = 0.06 * Rc
    for _tick in range(TICKS):
        for c in range(N):
            if not rock[c]:
                soil[c] += regen * (cap[c] - soil[c])
        rng.shuffle(orgs)
        born = []
        for o in orgs:
            if not o.alive:
                continue
            g = o.g
            c = o.y * W + o.x
            h = g[HEIGHT]
            nb = NEIGH[c]
            shade = 0.0
            near = []
            for nc in nb:
                n = grid[nc]
                if n is not None:
                    near.append(n)
                    d = n.g[HEIGHT] - h
                    if d > 0:
                        shade += d
            lc = g[LEECH]
            photo = Lc * light[c] * max(0.0, 1 - 0.35 * shade) * (0.35 + 0.65 * h) * (1 - 0.6 * lc) * 0.6
            r = g[ROOTG]
            up = soil[c] * (0.1 + 0.4 * r)
            soil[c] -= up
            if r > 0:
                f = 0.03 * r
                for nc in nb:
                    if not rock[nc]:
                        a = soil[nc] * f
                        soil[nc] -= a
                        up += a
            gain = min(photo, up * 6)
            tox = g[TOXIN]
            if tox > 0.01 or lc > 0.01:
                for n in near:
                    if n.clade == o.clade:
                        continue
                    if tox > 0.01:
                        dmg = 0.04 * tox * (1 - 0.8 * n.g[TOXIN])
                        n.e -= dmg
                        poisoned[o.clade] = poisoned.get(o.clade, 0) + dmg
                        lost_to[n.clade] = lost_to.get(n.clade, 0) + dmg
                    if lc > 0.01 and n.e > 0:
                        a = min(n.e, 0.05 * lc)
                        n.e -= a
                        gain += 0.8 * a
                        taken[o.clade] = taken.get(o.clade, 0) + a
                        lost_to[n.clade] = lost_to.get(n.clade, 0) + a
            cost = 0.03 + 0.06 * h + 0.03 * r + 0.06 * tox + 0.05 * lc + 0.03 * g[HARDY] + 0.00004 * g[LIFE]
            cost *= 1 + 1.2 * Cc * (1 - g[HARDY]) ** 1.5
            o.e += gain - cost
            o.age += 1
            if o.e <= 0:
                die(o, "starved")
                continue
            if o.age >= g[LIFE]:
                die(o, "old")
                continue
            rp = g[REPRO]
            tries = 0
            keep = rp * 3 * g[RESERVE]   # energy held back as a winter store
            while o.e >= rp + keep and tries < 3:
                tries += 1
                o.e -= rp
                sp = g[SPREAD]
                dx = int(round(rng.uniform(-sp, sp)))
                dy = int(round(rng.uniform(-sp, sp)))
                tx, ty = o.x + dx, o.y + dy
                if (dx or dy) and 0 <= tx < W and 0 <= ty < H:
                    tc = ty * W + tx
                    if not rock[tc] and grid[tc] is None:
                        cg = mutate(g, rng)
                        clade = o.clade
                        if gdist(cg, st["clades"][clade]["founder"]) > CLADE_SPLIT:
                            home = None
                            for sib in children.get(clade, ()):
                                if gdist(cg, st["clades"][sib]["founder"]) < CLADE_JOIN:
                                    home = sib
                                    break
                            if home is None:
                                cg[HUE] = (cg[HUE] + rng.choice((-1, 1)) * rng.uniform(30, 70)) % 360
                                home = new_clade(st, rng, cg, clade, day)
                                children.setdefault(clade, []).append(home)
                            clade = home
                        child = Org(st["next_id"], tx, ty, rp * 0.55 * (1 - 0.04 * (sp - 1)), 0, clade, cg)
                        st["next_id"] += 1
                        grid[tc] = child
                        born.append(child)
                        births += 1
                        continue
                seeds_lost += 1
        orgs = [o for o in orgs if o.alive] + born
        st["tick"] += 1

    st["day"] = day
    end_counts = count_clades(orgs)

    # forget clades that were born and vanished inside this one season
    changed = True
    while changed:
        changed = False
        parents = {c["parent"] for c in st["clades"].values()}
        for cid in list(st["clades"]):
            c = st["clades"][cid]
            if c["born_day"] == day and end_counts.get(cid, 0) == 0 and cid not in parents:
                del st["clades"][cid]
                changed = True

    new_clades, extinct = [], []
    for cid, c in st["clades"].items():
        n = end_counts.get(cid, 0)
        c["peak"] = max(c["peak"], n)
        if c["born_day"] == day and n > 0:
            new_clades.append(cid)
        if n == 0 and c["extinct_day"] is None and (start_counts.get(cid, 0) > 0 or c["born_day"] == day):
            c["extinct_day"] = day
            extinct.append(cid)

    st["history"].append({"day": day, "season": sname, "pop": len(orgs),
                          "clades": {k: v for k, v in end_counts.items()}})
    report = {
        "day": day, "season": sname, "climate": clim, "ticks": TICKS, "era": ERA,
        "population": len(orgs), "population_before": sum(start_counts.values()),
        "births": births, "seeds_lost": seeds_lost,
        "deaths": deaths, "leech_taken": taken, "lost_to_others": lost_to, "toxin_dealt": poisoned,
        "new_clades": new_clades, "extinct": extinct,
        "occupancy": round(len(orgs) / (N - sum(rock)), 3),
        "mean_soil": round(sum(soil) / N, 3),
        "clades": clade_table(st, orgs),
    }
    return report, orgs, grid


def count_clades(orgs):
    out = {}
    for o in orgs:
        if o.alive:
            out[o.clade] = out.get(o.clade, 0) + 1
    return out


def clade_table(st, orgs):
    groups = {}
    for o in orgs:
        if o.alive:
            groups.setdefault(o.clade, []).append(o)
    rows = []
    for cid, members in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        n = len(members)
        mean = [sum(m.g[i] for m in members) / n for i in range(len(GENES))]
        # circular mean for hue
        sx = sum(math.cos(math.radians(m.g[HUE])) for m in members)
        sy = sum(math.sin(math.radians(m.g[HUE])) for m in members)
        mean[HUE] = math.degrees(math.atan2(sy, sx)) % 360
        cx = sum(m.x for m in members) / n
        cy = sum(m.y for m in members) / n
        c = st["clades"][cid]
        rows.append({"id": cid, "name": c["name"], "parent": st["clades"][c["parent"]]["name"] if c["parent"] in st["clades"] else None,
                     "count": n, "centroid": [round(cx, 1), round(cy, 1)],
                     "mean_energy": round(sum(m.e for m in members) / n, 3),
                     "mean_age": round(sum(m.age for m in members) / n, 1),
                     "genes": {GENES[i]: round(mean[i], 3) for i in range(len(GENES))}})
    return rows


# ---------------------------------------------------------------- pictures

def png(path, width, height, rows):
    raw = b"".join(b"\x00" + bytes(r) for r in rows)

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)

    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    data += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    Path(path).write_bytes(data)


def render(st, grid, path):
    """Each cell becomes SCALE x SCALE pixels. Organisms: colour = hue gene,
    brightness = height. A black dot marks a leech (leech > 0.35), a white dot
    a poisoner (toxin > 0.35). Bare ground is brown by soil richness; rock is grey."""
    soil, rock = st["soil"], st["rock"]
    cells, marks = [], []
    for c in range(N):
        o = grid[c]
        mark = None
        if rock[c]:
            col = (112, 112, 120)
        elif o is None:
            s = min(1.0, soil[c] / 1.5)
            col = (int(38 + 60 * s), int(30 + 40 * s), int(22 + 16 * s))
        else:
            r, g, b = colorsys.hsv_to_rgb(o.g[HUE] / 360.0, 0.7, 0.38 + 0.6 * o.g[HEIGHT])
            col = (int(r * 255), int(g * 255), int(b * 255))
            if o.g[LEECH] > 0.35:
                mark = (10, 10, 10)
            elif o.g[TOXIN] > 0.35:
                mark = (250, 250, 250)
        cells.append(col)
        marks.append(mark)
    rows = []
    lo, hi = SCALE // 2 - 1, SCALE // 2 + 1
    for py in range(H * SCALE):
        y, sy = divmod(py, SCALE)
        row = bytearray()
        for x in range(W):
            c = y * W + x
            col, mark = cells[c], marks[c]
            for sx in range(SCALE):
                if mark and lo <= sx < hi and lo <= sy < hi:
                    row.extend(mark)
                else:
                    row.extend(col)
        rows.append(row)
    png(path, W * SCALE, H * SCALE, rows)


# ---------------------------------------------------------------- text output

def report_md(rep, st):
    L = []
    cl = rep["climate"]
    L.append("# Day %d: %s" % (rep["day"], rep["season"]))
    L.append("")
    L.append("Climate: light %.2f, rain %.2f, cold %.2f. %d ticks, era %d." % (cl["light"], cl["rain"], cl["cold"], rep["ticks"], rep["era"]))
    L.append("Population %d -> %d. Births %d, seeds lost %d. Occupancy %.0f%%, mean soil %.2f."
             % (rep["population_before"], rep["population"], rep["births"], rep["seeds_lost"], 100 * rep["occupancy"], rep["mean_soil"]))
    if rep["new_clades"]:
        L.append("New clades: " + ", ".join("%s (from %s)" % (st["clades"][c]["name"], st["clades"].get(st["clades"][c]["parent"], {}).get("name", "?")) for c in rep["new_clades"]))
    if rep["extinct"]:
        L.append("Extinct: " + ", ".join(st["clades"][c]["name"] for c in rep["extinct"]))
    L.append("")
    L.append("| clade | parent | count | energy | age | hue | height | root | spread | repro | toxin | leech | hardy | life | reserve | starved | old |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rep["clades"][:15]:
        g = r["genes"]
        d = rep["deaths"].get(r["id"], {"starved": 0, "old": 0})
        L.append("| %s | %s | %d | %.2f | %.0f | %.0f | %.2f | %.2f | %.1f | %.2f | %.2f | %.2f | %.2f | %.0f | %.2f | %d | %d |" % (
            r["name"], r["parent"] or "-", r["count"], r["mean_energy"], r["mean_age"], g["hue"], g["height"], g["root"],
            g["spread"], g["repro"], g["toxin"], g["leech"], g["hardiness"], g["lifespan"], g["reserve"], d["starved"], d["old"]))
    if len(rep["clades"]) > 15:
        L.append("")
        L.append("(%d smaller clades not shown)" % (len(rep["clades"]) - 15))
    hostile = sorted(set(rep["leech_taken"]) | set(rep["toxin_dealt"]))
    if hostile:
        L.append("")
        L.append("Energy taken by leeching / dealt as poison:")
        for cid in hostile:
            name = st["clades"][cid]["name"] if cid in st["clades"] else cid
            L.append("- %s: leeched %.1f, poisoned %.1f" % (name, rep["leech_taken"].get(cid, 0), rep["toxin_dealt"].get(cid, 0)))
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- commands

def cmd_genesis(args):
    if STATE.exists():
        sys.exit("The world already exists. Genesis happens once.")
    seed = args.seed
    rng = random.Random(seed)
    fert = normalise([0.65 * a + 0.35 * b for a, b in zip(value_noise(rng, 16), value_noise(rng, 6))])
    lightn = value_noise(rng, 20)
    light = [round(0.65 + 0.3 * lightn[c] + 0.1 * (c // W) / H, 4) for c in range(N)]
    rock = [0] * N
    blob = value_noise(rng, 5)
    for _ in range(6):
        cx, cy, rad = rng.randrange(W), rng.randrange(H), rng.uniform(2, 5.5)
        for c in range(N):
            x, y = c % W, c // W
            if math.hypot(x - cx, y - cy) < rad * (0.7 + 0.6 * blob[c]):
                rock[c] = 1
    st = {"era": ERA, "seed": seed, "day": 0, "tick": 0, "w": W, "h": H,
          "light": light, "fert": [round(v, 4) for v in fert], "rock": rock,
          "soil": [0.0] * N, "climate_offset": {"light": 0.0, "rain": 0.0, "cold": 0.0},
          "next_id": 1, "next_clade": 1, "clades": {}, "history": [],
          "last_intervention_day": 0, "orgs": []}
    st["soil"] = [0.0 if rock[c] else cap_of(st, c) for c in range(N)]
    founders = [
        # a low, quick, short-lived groundcover
        ({"hue": 95, "height": 0.15, "root": 0.3, "spread": 2.0, "repro": 0.9, "hardiness": 0.2, "lifespan": 120, "reserve": 0.05}, (20, 18)),
        # a tall, slow, long-lived canopy plant
        ({"hue": 200, "height": 0.85, "root": 0.5, "spread": 3.0, "repro": 2.5, "hardiness": 0.3, "lifespan": 600, "reserve": 0.4}, (70, 20)),
        # a mid-height, deep-rooted, hardy survivor
        ({"hue": 30, "height": 0.4, "root": 0.85, "spread": 1.5, "repro": 1.6, "hardiness": 0.75, "lifespan": 300, "reserve": 0.5}, (48, 46)),
    ]
    orgs, grid = [], [None] * N
    for spec, (cx, cy) in founders:
        g = [spec.get(k, DEFAULTS[k]) for k in GENES]
        cid = new_clade(st, rng, g, None, 0)
        sow(st, rng, orgs, grid, g, cid, cx, cy, 4, 30)
    for c in st["clades"].values():
        c["peak"] = sum(1 for o in orgs if st["clades"].get(o.clade) is c)
    st["history"].append({"day": 0, "season": "genesis", "pop": len(orgs), "clades": count_clades(orgs)})
    STATE.parent.mkdir(parents=True, exist_ok=True)
    save_state(st, orgs)
    log_line(0, "genesis", "seed=%d; founders %s" % (seed, ", ".join(c["name"] for c in st["clades"].values())), "the world begins")
    SNAPS.mkdir(exist_ok=True)
    render(st, grid, SNAPS / "day-000.png")
    print("Genesis complete. Founders:")
    for cid, c in st["clades"].items():
        print("  %s %s" % (cid, c["name"]))


def sow(st, rng, orgs, grid, genes, cid, cx, cy, radius, count):
    placed = 0
    for _ in range(count * 20):
        if placed >= count:
            break
        x = cx + int(round(rng.uniform(-radius, radius)))
        y = cy + int(round(rng.uniform(-radius, radius)))
        if 0 <= x < W and 0 <= y < H:
            c = y * W + x
            if not st["rock"][c] and grid[c] is None:
                o = Org(st["next_id"], x, y, genes[REPRO] * 0.6, 0, cid, list(genes))
                st["next_id"] += 1
                grid[c] = o
                orgs.append(o)
                placed += 1
    return placed


def cmd_season(args):
    st = load_state()
    if st["era"] != ERA:
        sys.exit("State is era %d but sim.py is era %d. Record the change in CHANGELOG.md and set state['era']." % (st["era"], ERA))
    rep, orgs, grid = run_season(st)
    save_state(st, orgs)
    REPORTS.mkdir(exist_ok=True)
    SNAPS.mkdir(exist_ok=True)
    tag = "day-%03d" % rep["day"]
    (REPORTS / (tag + ".json")).write_text(json.dumps(rep, indent=1), encoding="utf-8")
    md = report_md(rep, st)
    (REPORTS / (tag + ".md")).write_text(md, encoding="utf-8")
    render(st, grid, SNAPS / (tag + ".png"))
    print(md)
    print("Picture: snapshots/%s.png" % tag)


def cmd_status(args):
    st = load_state()
    orgs, grid = unpack(st)
    nxt, clim = climate_for(st, st["day"] + 1)
    print("Day %d done (tick %d, era %d). Next season: %s %s" % (st["day"], st["tick"], st["era"], nxt, clim))
    print("Climate offsets: %s" % st["climate_offset"])
    print("Population %d in %d living clades." % (len(orgs), len(count_clades(orgs))))
    print("Intervention used today: %s" % ("yes" if st["last_intervention_day"] >= st["day"] and st["day"] > 0 else "no"))
    for r in clade_table(st, orgs)[:12]:
        g = r["genes"]
        print("  %-12s %5d  h%.2f r%.2f sp%.1f rep%.2f tox%.2f lch%.2f hard%.2f life%.0f res%.2f  at %s" % (
            r["name"], r["count"], g["height"], g["root"], g["spread"], g["repro"], g["toxin"], g["leech"], g["hardiness"], g["lifespan"], g["reserve"], r["centroid"]))


def cmd_tree(args):
    st = load_state()
    orgs, _ = unpack(st)
    counts = count_clades(orgs)
    kids = {}
    for cid, c in st["clades"].items():
        kids.setdefault(c["parent"], []).append(cid)

    def living_below(cid):
        return counts.get(cid, 0) + sum(living_below(k) for k in kids.get(cid, []))

    def show(cid, depth):
        c = st["clades"][cid]
        n = counts.get(cid, 0)
        state = ("%d alive" % n) if n else ("extinct day %s" % c["extinct_day"])
        print("%s%s  (born day %d, peak %d, %s)" % ("  " * depth, c["name"], c["born_day"], c["peak"], state))
        for k in sorted(kids.get(cid, []), key=lambda k: st["clades"][k]["born_day"]):
            if args.all or living_below(k) > 0 or st["clades"][k]["peak"] >= 20:
                show(k, depth + 1)

    for root in sorted(kids.get(None, []), key=lambda k: int(k[1:])):
        show(root, 0)
    if not args.all:
        print("(small extinct branches hidden; --all shows everything)")


def cmd_inspect(args):
    st = load_state()
    orgs, grid = unpack(st)
    if args.at:
        x, y = [int(v) for v in args.at.split(",")]
        c = y * W + x
        print("Cell (%d,%d): light %.2f, fertility %.2f, soil %.2f, rock %s" % (x, y, st["light"][c], st["fert"][c], st["soil"][c], bool(st["rock"][c])))
        for cc in [c] + NEIGH[c]:
            o = grid[cc]
            if o:
                print("  (%d,%d) %s #%d e=%.2f age=%d %s" % (o.x, o.y, st["clades"][o.clade]["name"], o.id, o.e, o.age,
                      " ".join("%s=%.2f" % (GENES[i], o.g[i]) for i in range(len(GENES)))))
        return
    if not args.clade:
        sys.exit("Give --clade NAME or --at X,Y")
    cid = clade_by_name(st, args.clade)
    c = st["clades"][cid]
    members = [o for o in orgs if o.clade == cid]
    lineage, p = [], c["parent"]
    while p:
        lineage.append(st["clades"][p]["name"])
        p = st["clades"][p]["parent"]
    print("%s (%s): born day %d, peak %d, extinct %s" % (c["name"], cid, c["born_day"], c["peak"], c["extinct_day"]))
    print("Lineage: " + " <- ".join([c["name"]] + lineage))
    print("Founder genes: " + " ".join("%s=%.2f" % (GENES[i], c["founder"][i]) for i in range(len(GENES))))
    if not members:
        print("No living members.")
        return
    n = len(members)
    print("Living: %d. Bounding box x %d-%d, y %d-%d." % (n, min(o.x for o in members), max(o.x for o in members),
                                                        min(o.y for o in members), max(o.y for o in members)))
    for i in range(1, len(GENES)):
        vals = sorted(o.g[i] for o in members)
        mean = sum(vals) / n
        sd = math.sqrt(sum((v - mean) ** 2 for v in vals) / n)
        print("  %-10s mean %.3f  sd %.3f  min %.3f  max %.3f" % (GENES[i], mean, sd, vals[0], vals[-1]))
    border = {}
    for o in members:
        for nc in NEIGH[o.y * W + o.x]:
            nb = grid[nc]
            if nb and nb.clade != cid:
                border[nb.clade] = border.get(nb.clade, 0) + 1
    if border:
        print("Touches: " + ", ".join("%s x%d" % (st["clades"][k]["name"], v) for k, v in sorted(border.items(), key=lambda kv: -kv[1])[:8]))


def cmd_look(args):
    st = load_state()
    _, grid = unpack(st)
    out = Path(args.out) if args.out else ROOT / "snapshots" / "now.png"
    render(st, grid, out)
    print("Wrote %s" % out)


def log_line(day, kind, detail, why):
    with LOG.open("a", encoding="utf-8") as f:
        f.write("day %03d | %-9s | %s | why: %s\n" % (day, kind, detail, why))


def rect(s):
    x0, y0, x1, y1 = [int(v) for v in s.split(",")]
    x0, x1 = sorted((max(0, x0), min(W - 1, x1)))
    y0, y1 = sorted((max(0, y0), min(H - 1, y1)))
    return [y * W + x for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]


def cmd_intervene(args):
    st = load_state()
    if st["day"] == 0:
        sys.exit("Run the first season before intervening.")
    if st["last_intervention_day"] >= st["day"]:
        sys.exit("Already intervened on day %d. One per day." % st["day"])
    orgs, grid = unpack(st)
    rng = random.Random(st["seed"] * 31 + st["day"] * 17 + 5)
    k = args.kind
    detail = ""
    if k == "none":
        detail = "-"
    elif k == "sow":
        g = dict(DEFAULTS)
        for kv in (args.genes or "").split(","):
            if kv.strip():
                key, val = kv.split("=")
                if key not in RANGES:
                    sys.exit("Unknown gene %s" % key)
                lo, hi = RANGES[key]
                g[key] = min(hi, max(lo, float(val)))
        genes = [g[x] for x in GENES]
        cx, cy = [int(v) for v in args.at.split(",")]
        cid = new_clade(st, rng, genes, None, st["day"])
        if args.name:
            st["clades"][cid]["name"] = args.name
        n = sow(st, rng, orgs, grid, genes, cid, cx, cy, args.radius, args.count)
        st["clades"][cid]["peak"] = n
        detail = "%s x%d at %d,%d r%d genes %s" % (st["clades"][cid]["name"], n, cx, cy, args.radius,
                                                   ",".join("%s=%g" % (x, g[x]) for x in GENES))
    elif k in ("rock", "clear", "fertilize", "blight"):
        if not args.rect:
            sys.exit("--rect X0,Y0,X1,Y1 needed")
        cells = rect(args.rect)
        for c in cells:
            if k in ("rock", "blight") and grid[c]:
                grid[c].alive = False
                grid[c] = None
            if k == "rock":
                st["rock"][c] = 1
                st["soil"][c] = 0.0
            elif k == "clear" and st["rock"][c]:
                st["rock"][c] = 0
                st["soil"][c] = cap_of(st, c) * 0.5
            elif k == "fertilize":
                st["fert"][c] = round(min(1.5, max(0.0, st["fert"][c] + args.amount)), 4)
        detail = "rect %s%s" % (args.rect, (" amount %g" % args.amount) if k == "fertilize" else "")
    elif k == "climate":
        for key in ("light", "rain", "cold"):
            v = getattr(args, key)
            if v:
                st["climate_offset"][key] = round(st["climate_offset"][key] + v, 4)
        detail = "offsets now %s" % st["climate_offset"]
    else:
        sys.exit("Unknown intervention %s" % k)
    st["last_intervention_day"] = st["day"]
    save_state(st, [o for o in orgs if o.alive])
    log_line(st["day"], k, detail, args.why)
    print("Done: %s %s" % (k, detail))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="The Garden")
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("genesis")
    g.add_argument("--seed", type=int, default=20261221)
    sub.add_parser("season")
    sub.add_parser("status")
    t = sub.add_parser("tree")
    t.add_argument("--all", action="store_true")
    i = sub.add_parser("inspect")
    i.add_argument("--clade")
    i.add_argument("--at")
    lk = sub.add_parser("look")
    lk.add_argument("--out")
    iv = sub.add_parser("intervene")
    iv.add_argument("kind")
    iv.add_argument("--why", required=True)
    iv.add_argument("--genes")
    iv.add_argument("--at")
    iv.add_argument("--radius", type=int, default=3)
    iv.add_argument("--count", type=int, default=20)
    iv.add_argument("--name")
    iv.add_argument("--rect")
    iv.add_argument("--amount", type=float, default=0.2)
    iv.add_argument("--light", type=float, default=0.0)
    iv.add_argument("--rain", type=float, default=0.0)
    iv.add_argument("--cold", type=float, default=0.0)
    a = p.parse_args()
    {"genesis": cmd_genesis, "season": cmd_season, "status": cmd_status, "tree": cmd_tree,
     "inspect": cmd_inspect, "look": cmd_look, "intervene": cmd_intervene}[a.cmd](a)


if __name__ == "__main__":
    main()
