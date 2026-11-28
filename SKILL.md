---
name: genomic-generator
description: Genomic Generator -- protocol for evolving a project's high-level components by breeding seeded variations. Analyze the project, have the user pick three components, write ten "genome" variations per component, then for each component draw its own five normalized random weights, select five of its variations from the seed, blend them by weighted average, and implement the blended result. NEVER implement a "blended" change without the seed, the per-component weight and selection arithmetic, and the per-gene weighted-average math recorded in the provenance block -- without it you picked your favorite variation and called it a blend.
---

# Genomic Generator

Protocol for changing a project's design, behavior, or structure where the
LLM would otherwise converge on its single most likely idea. Instead of
choosing one variation, you write a population of variations as comparable
"genomes," let real randomness decide which five reproduce and how much each
contributes, and implement the weighted-average offspring.

**Lineage:** Extends String Seed of Thought (Misaki & Akiba, 2025, arxiv
2510.21150; see `docs/StringSeedGenerator/SKILL.md`). SSoT uses a seed to
*select* one candidate per axis. The Genomic Generator uses a seed to
*select and blend* several candidates per component, so the result can land
between the options you wrote rather than on one of them.

**If you cannot point to a hex seed, the selection arithmetic, the
normalized weights, and the per-gene weighted average that produced your
implementation, you did not run the Genomic Generator.** Writing ten
variations and then implementing "a blend of the best ideas" is *ceremonial
breeding*. It is the same prior collapse SSoT exists to prevent.

## The failure mode this catches

You write ten variations, notice that one "feels strongest," and implement
that one with a few touches from the others. That is curation, not
breeding. The randomness has to decide which variations contribute and by
how much, and the arithmetic has to decide where the final values land.

Red flags you're doing ceremonial breeding:

- The variations are prose descriptions with no shared gene schema, so
  there is nothing numeric to average.
- The "blend" looks just like the variation you would have picked anyway.
- The weights were described ("mostly V3, a bit of V7") instead of computed.
- The implemented values don't match the blended genome in the provenance
  block.
- You chose the three components yourself instead of asking the user.

If any of those apply, stop and restart from the step where it went wrong.

## The mandatory protocol

### Step 1 -- Analyze the project and propose components

Read enough of the project to understand what it does and how it is put
together: entry points, README, config, main source directories, styles,
assets, tests. Then propose **6-10 high-level components** that describe how
the project works. Each component must be:

- **High-level.** A layer or concern, not a file. "Visual System," not
  `theme.css`.
- **Changeable.** Something you could actually vary in this codebase.
- **Distinct.** Two components should not cover the same decisions.

For each candidate, give a one-line description tied to what you found
("Visual System -- colors, type, spacing tokens in `src/styles/tokens.ts`").

Example component sets by project type:

| Project type | Example components |
|---|---|
| Website | Composition, Visual System, Interaction, Content Voice, Motion, Information Architecture |
| Game | Core Loop, Difficulty Curve, Visual Style, Audio Palette, Controls Feel, Progression |
| CLI tool | Command Grammar, Output Formatting, Error Handling, Configuration Model, Defaults |
| Generative art | Form Generator, Color Model, Composition Rules, Motion/Time, Noise Character |
| API / service | Resource Model, Error Contract, Pagination Strategy, Auth Flow, Observability |

### Step 2 -- Ask the user to pick three

Present the list and ask the user to **pick exactly three components, or
suggest their own**. Use the AskUserQuestion tool when it's available
(multi-select, with "Other" for custom components). Otherwise ask in plain
text and wait for the reply.

Do not proceed until three components are confirmed. Do not pick for the
user. If they name more or fewer than three, ask them to settle on three.
A component the user invents is valid as long as it's changeable in this
project; restate how you'll interpret it in one line.

### Step 3 -- Define each component's gene schema

Before writing any variations, define the **genes** for each component:
4-8 traits that every variation must specify. Genes are what make variations
averageable. Each gene is one of:

- **Numeric:** a value with units and a range (`density: 0.0-1.0`,
  `corner_radius_px: 0-32`, `enemy_spawn_rate_hz: 0.2-3.0`). Blended by
  weighted arithmetic mean.
- **Circular:** an angle or cyclic value (`accent_hue_deg: 0-360`). Blended
  by weighted circular mean (`atan2(sum(w*sin), sum(w*cos))`), never by the
  plain mean, which turns red (350°) and red (10°) into cyan (180°).
- **Categorical:** a discrete choice (`typeface_class`, `nav_pattern`,
  `layout_grid`). Blended by weighted plurality: sum the weights of the
  variations that chose each option, and the highest total wins. Break ties
  in favor of the option held by the single highest-weighted variation.

Prefer numeric genes. A schema that is mostly categorical turns the blend
into a weighted vote and loses the in-between results this protocol is for.
Values must be **executable**: a reader could tell two values apart in the
running project.

### Step 4 -- Generate ten variations per component

For each component, write **ten variations, indexed V0-V9**. Each variation
gets a short name, a one-line concept, and a value for **every** gene in
that component's schema.

Rules for the population:

- **Span the space.** Together, the ten variations should cover each
  numeric gene's range, from low to high. Clustering near the current state
  makes the blend a no-op.
- **Strike the prior first.** Write the variation you would have proposed
  without this protocol and label it as such. It stays in the pool, but it
  is one of ten.
- **At least three variations far from the current implementation.**
- **No duplicates.** Each pair must differ on at least two genes.
- **Index order is arbitrary.** Do not put your favorite at V0, and do not
  sort by quality. The seed selects by index.

Write the full gene table for each component (rows = V0-V9, columns =
genes) into the provenance file before you run any randomness.

### Step 5 -- Generate the seed, weights, and selections (in a shell)

One seed drives everything. Generate it once:

```bash
SEED=$(openssl rand -hex 60)   # 120 hex chars = 30 four-char slices
echo "$SEED"
```

No approximations, no "hash of the project name." If `openssl` is
unavailable, use `head -c 60 /dev/urandom | xxd -p | tr -d '\n'`. If you
don't have a shell, you can't run the Genomic Generator.

Each component gets its own block of ten slices: five for its weights and
five for its picks. Slice allocation (4 hex chars per slice,
non-overlapping):

| Slices | Hex chars | Purpose |
|---|---|---|
| 0-4 | 0-19 | Component 1: five raw weights |
| 5-9 | 20-39 | Component 1: five picks |
| 10-14 | 40-59 | Component 2: five raw weights |
| 15-19 | 60-79 | Component 2: five picks |
| 20-24 | 80-99 | Component 3: five raw weights |
| 25-29 | 100-119 | Component 3: five picks |

**Weights (per component):** `raw_k = int(slice_k, 16) + 1` (the +1 rules
out a zero weight), then `w_k = raw_k / sum(raw)`. Each component's five
weights sum to 1. Weights are never shared between components.

**Selection (per component):** sampling without replacement. Start with
the pool `[0..9]`. For pick *j* (1-5), take `i = int(slice, 16) % len(pool)`
and remove `pool[i]`. Pick *j* receives that component's weight `w_j`.

Run this script and paste its output verbatim into the provenance block:

```bash
python3 - "$SEED" <<'EOF'
import sys
seed = sys.argv[1]
assert len(seed) == 120, "seed must be 120 hex chars (openssl rand -hex 60)"
sl = lambda k: seed[4*k:4*k+4]
for c in range(3):
    base = 10 * c
    raw = [int(sl(base + k), 16) + 1 for k in range(5)]
    total = sum(raw)
    w = [r / total for r in raw]
    print(f"component {c+1} weights:")
    for k, (r, x) in enumerate(zip(raw, w)):
        print(f"  w{k+1}: int({sl(base+k)},16)+1 = {r}, {r}/{total} = {x:.4f}")
    print(f"  sum = {sum(w):.4f}")
    pool, picks = list(range(10)), []
    print(f"component {c+1} picks:")
    for j in range(5):
        k = base + 5 + j
        v, n = int(sl(k), 16), len(pool)
        i = v % n
        picks.append(pool.pop(i))
        print(f"  pick {j+1}: int({sl(k)},16) = {v}, {v} % {n} = {i} -> V{picks[-1]}  (w{j+1} = {w[j]:.4f})")
    print(f"  selected: {picks}")
EOF
```

### Step 6 -- Compute the weighted-average genome

For each component, blend its five selected variations gene by gene using
**that component's own** weights. Run the math in a shell, once per
component; don't do it in your head. Template:

```bash
python3 - <<'EOF'
import math
picks   = [6, 1, 4, 7, 5]                       # this component's picks, in pick order
weights = [0.0772, 0.2744, 0.3172, 0.2759, 0.0554]  # this component's weights
genes = {                                       # only the selected rows needed
  "density":          ("num", {6: 0.9, 1: 0.3, 4: 0.6, 7: 0.1, 5: 0.8}),
  "typeface_class":   ("cat", {6: "mono", 1: "humanist-sans", 4: "serif",
                               7: "humanist-sans", 5: "grotesk"}),
  # "accent_hue_deg": ("circ", {6: 350, 2: 20, ...}),
}
for name, (kind, vals) in genes.items():
    pw = list(zip(picks, weights))
    if kind == "num":
        terms = " + ".join(f"{w}*{vals[p]}" for p, w in pw)
        print(f"{name}: {terms} = {sum(w*vals[p] for p, w in pw):.4f}")
    elif kind == "circ":
        s = sum(w*math.sin(math.radians(vals[p])) for p, w in pw)
        c = sum(w*math.cos(math.radians(vals[p])) for p, w in pw)
        print(f"{name}: circular mean = {math.degrees(math.atan2(s, c)) % 360:.2f}")
    else:
        tally = {}
        for p, w in pw:
            tally[vals[p]] = round(tally.get(vals[p], 0) + w, 4)
        top = max(tally.values())
        tied = [k for k, v in tally.items() if v == top]
        win = tied[0] if len(tied) == 1 else next(vals[p] for p, w in sorted(pw, key=lambda x: -x[1]) if vals[p] in tied)
        print(f"{name}: {tally} -> {win}")
EOF
```

Then snap the results to what the project can actually express, and record
every snap: round `corner_radius_px: 12.3916` to `12`, map a type-scale
ratio of `1.4078` to the nearest step your tokens support, and so on. Snapping is
rounding, not reinterpretation. If the nearest valid value is far from the
blended value, the gene's range was badly defined; fix the schema and
restart from Step 3.

### Step 7 -- Write the provenance block BEFORE implementing

Write the provenance to a versionable place (`docs/genomic/<date>-<slug>.md`,
a PR description, or a commit trailer) before touching project code. Format:

```
Genomic Generator provenance -- <project>, <generation>, <date>
  seed: <120 hex chars>  [openssl rand -hex 60]
  components (user-selected): 1=<name>  2=<name>  3=<name>

  component 1 -- <name>
    gene schema: <gene: type, range>, ...
    population: V0..V9 table (inline or linked)
    weights:                                    [script output]
      w1: int(32a7,16)+1 = 12968, 12968/168052 = 0.0772
      ...
      sum = 1.0000
    picks: V6 (w1), V1 (w2), V4 (w3), V7 (w4), V5 (w5)   [script output]
    blended genome:
      density = 0.0772*0.9 + 0.2744*0.3 + 0.3172*0.6 + 0.2759*0.1 + 0.0554*0.8 = 0.4140
      ...
    snapped: corner_radius_px 12.3916 -> 12
  component 2 -- ...
  component 3 -- ...

  overrides: none
```

No provenance block, no Genomic Generator. If the arithmetic doesn't match
the stated picks or blended values, discard the result and restart.

### Step 8 -- Implement the blended genome

For each of the three components, change the project so it expresses the
blended (and snapped) genome:

- **Implement the genome, not a variation.** The target is the blended
  values, even when they match none of the ten variations. That
  in-between result is the point of the protocol.
- **Stay inside the component.** Don't change things outside the three
  chosen components, except for the wiring needed to make the changes work.
- **Map each gene to code.** In the provenance, list which files or tokens
  express each gene (`density -> spacing scale in tokens.ts`).
- **Verify.** Build, run, or test the project so the changes actually take
  effect. Report anything that didn't work.

**Overrides count against you.** If a blended value is unworkable (it
breaks accessibility contrast, violates a user requirement, or produces
something that can't run), override it once, explicitly, in the provenance:

```
  override: component 2 gene text_contrast_ratio 3.1 -> 4.5
    reason: WCAG AA minimum (hard constraint, not taste)
```

More than one override per generation means the gene ranges are wrong.
Tighten the schema so unworkable values can't occur, and re-run from
Step 3 with a fresh seed.

### Step 9 -- Next generations

Each new run is a **generation** with its own seed. Provenance stacks:

```
Genomic Generator lineage
  gen 1: seed=32a7b41f...  components=Composition, Visual System, Interaction
  gen 2: seed=9f03a1c2...  components=Visual System, Motion, Content Voice
  gen 3: LOCK gen 2 Visual System genome; re-breed Motion + Content Voice
         seed=4be7d0e1...
```

- The current implementation's genome may be included in the next
  generation's population as one of the ten variations (label it
  `parent`). It competes like any other variation and gets no extra weight.
- Lock a component only when the user stipulates it or it tested well in
  review. A locked component keeps its genome and skips Steps 4-6.
- Re-ask the user which components to breed in every generation. Don't
  assume last generation's three.

## Provenance is load-bearing

- **Verifiable.** A reviewer can re-run the Step 5 script with the recorded
  seed and get the same per-component weights and picks, then re-run the Step 6 math and
  get the same genome.
- **Faithful.** If the provenance says `density = 0.4140` and the
  implementation clearly uses the densest layout in the population, either
  the block is lying or the implementation drifted. Restart.
- **Complete.** All ten variations per component are recorded, not just
  the five that were selected. Otherwise nobody can check that the
  population spanned the space.

## When NOT to apply the Genomic Generator

- **Single-correct-answer work:** bug fixes, security patches, data
  migrations, performance fixes with a measurable target. Blending wrong
  answers with a right one makes things worse.
- **Components fixed by spec:** brand-mandated colors, a legally required
  flow, a stable public API contract. Exclude them from the Step 1 list or
  make them locked genes.
- **When the user has stipulated the exact change.** Don't breed around an
  instruction.

## Worked example (verifiable)

Website project. The user picked Composition, Visual System, and
Interaction. The complete run is in `example/` at the repo root: all
thirty variations (`genomes.json`), a script that recomputes this block
from the seed (`genomic.py`), the full provenance (`PROVENANCE.md`), and the
site before and after (`before/`, `after/`).

```
Genomic Generator provenance -- example site, gen 1, 2026-11-27
  seed: 32a7b41fd03bb5182456fb28a3debb03f4a9281d68514fe4e5b05580fadb942616d065df2253dd704209c994c8b35feb4ba7a39c90093b21aa936da2
  components (user-selected): 1=Visual System  2=Composition  3=Interaction

  component 1 -- Visual System
    weights:
      w1: int(32a7,16)+1 = 12968, 12968/168052 = 0.0772
      w2: int(b41f,16)+1 = 46112, 46112/168052 = 0.2744
      w3: int(d03b,16)+1 = 53308, 53308/168052 = 0.3172
      w4: int(b518,16)+1 = 46361, 46361/168052 = 0.2759
      w5: int(2456,16)+1 = 9303,  9303/168052  = 0.0554
      sum = 1.0000
    picks:
      pick 1: int(fb28,16) = 64296, 64296 % 10 = 6 -> V6 (w1 = 0.0772)
      pick 2: int(a3de,16) = 41950, 41950 % 9  = 1 -> V1 (w2 = 0.2744)
      pick 3: int(bb03,16) = 47875, 47875 % 8  = 3 -> V4 (w3 = 0.3172)
      pick 4: int(f4a9,16) = 62633, 62633 % 7  = 4 -> V7 (w4 = 0.2759)
      pick 5: int(281d,16) = 10269, 10269 % 6  = 3 -> V5 (w5 = 0.0554)
    selected genes (V6 / V1 / V4 / V7 / V5):
      density:          0.9 / 0.3 / 0.6 / 0.1 / 0.8
      type_scale_ratio: 1.125 / 1.5 / 1.25 / 1.618 / 1.2
      corner_radius_px: 0 / 16 / 4 / 24 / 2
      accent_hue_deg:   120 / 28 / 150 / 190 / 350
      typeface_class:   mono / humanist-sans / serif / humanist-sans / grotesk
    blended genome:
      density          = 0.0772*0.9 + 0.2744*0.3 + 0.3172*0.6 + 0.2759*0.1 + 0.0554*0.8 = 0.4140
      type_scale_ratio = 0.0772*1.125 + 0.2744*1.5 + 0.3172*1.25 + 0.2759*1.618 + 0.0554*1.2 = 1.4078
      corner_radius_px = 0.0772*0 + 0.2744*16 + 0.3172*4 + 0.2759*24 + 0.0554*2 = 12.3916
      accent_hue_deg   = circular mean of [120, 28, 150, 190, 350] = 134.16
      typeface_class   = {humanist-sans: 0.5503, serif: 0.3172, mono: 0.0772, grotesk: 0.0554} -> humanist-sans
    snapped: type_scale_ratio 1.4078 -> 1.414 (augmented fourth); corner_radius_px 12.3916 -> 12;
             accent_hue_deg 134.16 -> 134

  component 2 -- Composition
    weights: w1 = 0.1390, w2 = 0.1065, w3 = 0.3061, w4 = 0.1140, w5 = 0.3344  (sum = 1.0000)
    picks:   V6 (w1), V9 (w2), V8 (w3), V2 (w4), V0 (w5)

  component 3 -- Interaction
    weights: w1 = 0.1032, w2 = 0.3150, w3 = 0.3136, w4 = 0.1499, w5 = 0.1182  (sum = 1.0000)
    picks:   V4 (w1), V0 (w2), V2 (w3), V3 (w4), V8 (w5)

  overrides: none
```

Each component's weights are different: Visual System leans on its third
pick, Composition on its fifth, and Interaction splits between its second
and third.

Anyone can verify a pick: `python3 -c 'print(int("fb28", 16) % 10)'` prints
`6`. They can verify a weight: `python3 -c 'print(round(0xb420/168052, 4))'`
prints `0.2744`. If the recorded numbers match the arithmetic and the code
matches the genome, it's a real Genomic Generator run. If not, it's
ceremony.
