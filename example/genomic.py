#!/usr/bin/env python3
"""Recompute a Genomic Generator run from a seed and a population file.

Usage:
    python3 example/genomic.py example/genomes.json            # uses the seed in the file
    python3 example/genomic.py example/genomes.json <seed>     # overrides the seed

Prints the provenance arithmetic as Markdown: per-component weights, picks,
and the weighted-average genome. Mirrors Steps 5-6 of
docs/GenomicGenerator/SKILL.md.
"""
import json
import math
import sys


def run(doc, seed):
    assert len(seed) == 120, "seed must be 120 hex chars (openssl rand -hex 60)"
    assert len(doc["components"]) == 3, "exactly three components"
    sl = lambda k: seed[4 * k:4 * k + 4]
    out = []
    p = out.append
    p(f"# Genomic Generator provenance -- {doc['project']}, gen {doc['generation']}, {doc['date']}\n")
    p(f"- seed: `{seed}`  [openssl rand -hex 60]")
    p("- components (user-selected): " + ", ".join(f"{i+1}={c['name']}" for i, c in enumerate(doc["components"])))
    p("- overrides: none\n")

    for c, comp in enumerate(doc["components"]):
        base = 10 * c
        p(f"## Component {c+1} -- {comp['name']}\n")

        # Population table
        genes = comp["genes"]
        names = list(genes)
        p("### Population\n")
        p("| V | name | " + " | ".join(names) + " |")
        p("|---|---|" + "---|" * len(names))
        for v in comp["variations"]:
            label = v["name"] + (" *(prior)*" if v.get("prior") else "")
            p(f"| V{v['id']} | {label} | " + " | ".join(str(v["genes"][g]) for g in names) + " |")
        p("")
        p("Gene schema: " + "; ".join(
            f"`{g}` {s['type']} " + (f"{s['range'][0]}-{s['range'][1]}" if "range" in s else "{" + ", ".join(s["options"]) + "}")
            for g, s in genes.items()) + "\n")

        # Weights
        raw = [int(sl(base + k), 16) + 1 for k in range(5)]
        total = sum(raw)
        w = [r / total for r in raw]
        p("### Weights\n```")
        for k, r in enumerate(raw):
            p(f"w{k+1}: int({sl(base+k)},16)+1 = {r}, {r}/{total} = {w[k]:.4f}")
        p(f"sum = {sum(w):.4f}\n```\n")
        w4 = [round(x, 4) for x in w]  # blend with the 4-decimal weights shown above

        # Picks
        pool, picks = list(range(10)), []
        p("### Picks\n```")
        for j in range(5):
            k = base + 5 + j
            v, n = int(sl(k), 16), len(pool)
            i = v % n
            picks.append(pool.pop(i))
            p(f"pick {j+1}: int({sl(k)},16) = {v}, {v} % {n} = {i} -> V{picks[-1]}  (w{j+1} = {w4[j]:.4f})")
        p(f"selected: {picks}\n```\n")

        # Blend
        var = {v["id"]: v["genes"] for v in comp["variations"]}
        pw = list(zip(picks, w4))
        p("### Blended genome\n```")
        for g, spec in genes.items():
            vals = [var[pk][g] for pk in picks]
            if spec["type"] == "num":
                terms = " + ".join(f"{wt}*{var[pk][g]}" for pk, wt in pw)
                p(f"{g} = {terms} = {sum(wt * var[pk][g] for pk, wt in pw):.4f}")
            elif spec["type"] == "circ":
                s = sum(wt * math.sin(math.radians(var[pk][g])) for pk, wt in pw)
                co = sum(wt * math.cos(math.radians(var[pk][g])) for pk, wt in pw)
                deg = math.degrees(math.atan2(s, co)) % 360
                p(f"{g} = circular mean of {vals} with weights {w4} = {deg:.2f}")
            else:
                tally = {}
                for pk, wt in pw:
                    tally[var[pk][g]] = round(tally.get(var[pk][g], 0) + wt, 4)
                top = max(tally.values())
                tied = [o for o, t in tally.items() if t == top]
                win = tied[0] if len(tied) == 1 else next(
                    var[pk][g] for pk, wt in sorted(pw, key=lambda x: -x[1]) if var[pk][g] in tied)
                ranked = ", ".join(f"{o}: {t}" for o, t in sorted(tally.items(), key=lambda x: -x[1]))
                p(f"{g} = {{{ranked}}} -> {win}")
        p("```\n")

        if comp.get("implementation"):
            p("### Snapped and implemented (after/index.html)\n")
            for g, how in comp["implementation"].items():
                p(f"- `{g}`: {how}")
            p("")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(sys.argv[1]) as f:
        doc = json.load(f)
    seed = sys.argv[2] if len(sys.argv) > 2 else doc["seed"]
    print(run(doc, seed))
