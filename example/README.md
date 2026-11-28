# Genomic Generator example: Kiln & Field

A complete, checkable run of the protocol in
[`docs/GenomicGenerator/SKILL.md`](../docs/GenomicGenerator/SKILL.md) on a
small landing page for a fictional ceramics studio.

| File | What it is |
|---|---|
| `before/index.html` | The starting site. Every component uses its *prior* variation (V3): the version an LLM writes without the protocol. |
| `after/index.html` | Generation 1. Same markup; the tokens and data attributes express the blended genome. |
| `site.css`, `reveal.js` | Shared by both versions. Every gene maps to a CSS custom property or a data attribute on `<html>`. |
| `genomes.json` | Seed, the user's three components, the gene schemas, all ten variations per component, and how each blended gene was rounded and implemented. |
| `genomic.py` | Recomputes the per-component weights, picks, and weighted averages from the seed. |
| `PROVENANCE.md` | Output of `genomic.py`: the provenance block for this run. |

## The run

- **Components (picked by the user):** Visual System, Composition, Interaction
- **Seed:** `32a7b41f...36da2` (`openssl rand -hex 60`; full value in `genomes.json`)

Each component got its own five weights and its own five picks:

| Component | Picks (weight) |
|---|---|
| Visual System | V6 Terminal (0.0772), V1 Soft Studio (0.2744), V4 Gallery Label (0.3172), V7 Airy Pebble (0.2759), V5 Swiss Poster (0.0554) |
| Composition | V6 Split Hero (0.1390), V9 Card Mosaic (0.1065), V8 Wide Editorial (0.3061), V2 Magazine Spread (0.1140), V0 Single Column Essay (0.3344) |
| Interaction | V4 Tactile (0.1032), V0 Instant (0.3150), V2 Calm Fade (0.3136), V3 Standard App *(prior)* (0.1499), V8 Playful (0.1182) |

What changed from before to after:

| Gene | Before (prior) | Blended | Implemented |
|---|---|---|---|
| density | 0.5 | 0.4140 | `--space: 1.1875rem` |
| type_scale_ratio | 1.25 | 1.4078 | `1.414` |
| corner_radius_px | 8 | 12.3916 | `12px` |
| accent_hue_deg | 220 (blue) | 134.16 | `134` (green) |
| typeface_class | humanist-sans | humanist-sans | unchanged |
| content_max_width_px | 1100 | 1058.048 | `1056px` |
| hero_height_vh | 60 | 53.039 | `53vh` |
| grid_columns | 3 | 2.4127 | `2` |
| section_spacing_rem | 5 | 6.8974 | `7rem` |
| alignment | center | left | `data-align="left"` |
| transition_ms | 200 | 265.984 | `266ms` |
| hover_lift_px | 2 | 1.6582 | `2px` (unchanged) |
| scroll_reveal_strength | 0.3 | 0.4295 | `0.43` |
| nav_pattern | sticky-top | static-top | `data-nav="static-top"` |
| cta_style | solid | outline | `data-cta="outline"` |

Overrides: none.

Some blended values ended up near the prior (typeface, hover lift). The
protocol accepts that outcome; it doesn't adjust values afterward to look
more different.

## Verify it

```bash
python3 example/genomic.py example/genomes.json | diff - example/PROVENANCE.md && echo "provenance matches"
```

Spot-check single numbers by hand:

```bash
python3 -c 'print(int("fb28", 16) % 10)'            # 6  -> Visual System pick 1 is V6
python3 -c 'print(round(0xb420/168052, 4))'         # 0.2744 -> Visual System w2
```

Then open `before/index.html` and `after/index.html` in a browser and
compare them. The only differences between the two files are the token
block and the data attributes on `<html>`.

## Run another generation

```bash
SEED=$(openssl rand -hex 60)
python3 example/genomic.py example/genomes.json "$SEED"
```

For a real next generation, follow Step 9 of the skill. Ask the user for
three components again, write new populations (the current genome can
compete as a `parent` variation), and record a new provenance block.
