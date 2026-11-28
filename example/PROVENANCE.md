# Genomic Generator provenance -- Kiln & Field (fictional ceramics studio landing page), gen 1, 2026-11-27

- seed: `32a7b41fd03bb5182456fb28a3debb03f4a9281d68514fe4e5b05580fadb942616d065df2253dd704209c994c8b35feb4ba7a39c90093b21aa936da2`  [openssl rand -hex 60]
- components (user-selected): 1=Visual System, 2=Composition, 3=Interaction
- overrides: none

## Component 1 -- Visual System

### Population

| V | name | density | type_scale_ratio | corner_radius_px | accent_hue_deg | typeface_class |
|---|---|---|---|---|---|---|
| V0 | Newsprint | 0.7 | 1.333 | 0 | 0 | serif |
| V1 | Soft Studio | 0.3 | 1.5 | 16 | 28 | humanist-sans |
| V2 | Brutal Grid | 0.95 | 1.414 | 0 | 60 | grotesk |
| V3 | SaaS Default *(prior)* | 0.5 | 1.25 | 8 | 220 | humanist-sans |
| V4 | Gallery Label | 0.6 | 1.25 | 4 | 150 | serif |
| V5 | Swiss Poster | 0.8 | 1.2 | 2 | 350 | grotesk |
| V6 | Terminal | 0.9 | 1.125 | 0 | 120 | mono |
| V7 | Airy Pebble | 0.1 | 1.618 | 24 | 190 | humanist-sans |
| V8 | Editorial Luxe | 0.2 | 1.618 | 0 | 40 | serif |
| V9 | Night Market | 0.75 | 1.333 | 12 | 300 | grotesk |

Gene schema: `density` num 0.0-1.0; `type_scale_ratio` num 1.125-1.618; `corner_radius_px` num 0-24; `accent_hue_deg` circ 0-360; `typeface_class` cat {serif, humanist-sans, grotesk, mono}

### Weights
```
w1: int(32a7,16)+1 = 12968, 12968/168052 = 0.0772
w2: int(b41f,16)+1 = 46112, 46112/168052 = 0.2744
w3: int(d03b,16)+1 = 53308, 53308/168052 = 0.3172
w4: int(b518,16)+1 = 46361, 46361/168052 = 0.2759
w5: int(2456,16)+1 = 9303, 9303/168052 = 0.0554
sum = 1.0000
```

### Picks
```
pick 1: int(fb28,16) = 64296, 64296 % 10 = 6 -> V6  (w1 = 0.0772)
pick 2: int(a3de,16) = 41950, 41950 % 9 = 1 -> V1  (w2 = 0.2744)
pick 3: int(bb03,16) = 47875, 47875 % 8 = 3 -> V4  (w3 = 0.3172)
pick 4: int(f4a9,16) = 62633, 62633 % 7 = 4 -> V7  (w4 = 0.2759)
pick 5: int(281d,16) = 10269, 10269 % 6 = 3 -> V5  (w5 = 0.0554)
selected: [6, 1, 4, 7, 5]
```

### Blended genome
```
density = 0.0772*0.9 + 0.2744*0.3 + 0.3172*0.6 + 0.2759*0.1 + 0.0554*0.8 = 0.4140
type_scale_ratio = 0.0772*1.125 + 0.2744*1.5 + 0.3172*1.25 + 0.2759*1.618 + 0.0554*1.2 = 1.4078
corner_radius_px = 0.0772*0 + 0.2744*16 + 0.3172*4 + 0.2759*24 + 0.0554*2 = 12.3916
accent_hue_deg = circular mean of [120, 28, 150, 190, 350] with weights [0.0772, 0.2744, 0.3172, 0.2759, 0.0554] = 134.16
typeface_class = {humanist-sans: 0.5503, serif: 0.3172, mono: 0.0772, grotesk: 0.0554} -> humanist-sans
```

### Snapped and implemented (after/index.html)

- `density`: 0.4140 -> --space: 1.1875rem (1.5 - 0.75 * 0.414 = 1.1895rem, snapped to 19px)
- `type_scale_ratio`: 1.4078 -> --ratio: 1.414 (augmented fourth)
- `corner_radius_px`: 12.3916 -> --radius: 12px
- `accent_hue_deg`: 134.16 -> --accent-hue: 134 (OKLCH)
- `typeface_class`: humanist-sans -> data-typeface="humanist-sans" (unchanged from before)

## Component 2 -- Composition

### Population

| V | name | content_max_width_px | hero_height_vh | grid_columns | section_spacing_rem | alignment |
|---|---|---|---|---|---|---|
| V0 | Single Column Essay | 680 | 40 | 1 | 6 | left |
| V1 | Full-Bleed Hero | 1280 | 100 | 3 | 8 | center |
| V2 | Magazine Spread | 1200 | 70 | 4 | 5 | asymmetric |
| V3 | Centered Landing *(prior)* | 1100 | 60 | 3 | 5 | center |
| V4 | Narrow Gallery | 900 | 50 | 2 | 9 | left |
| V5 | Dense Catalog | 1440 | 30 | 4 | 2 | left |
| V6 | Split Hero | 1200 | 80 | 2 | 6 | asymmetric |
| V7 | Zine | 760 | 90 | 1 | 3 | asymmetric |
| V8 | Wide Editorial | 1360 | 55 | 3 | 10 | left |
| V9 | Card Mosaic | 1040 | 35 | 4 | 4 | center |

Gene schema: `content_max_width_px` num 640-1440; `hero_height_vh` num 30-100; `grid_columns` num 1-4; `section_spacing_rem` num 2-10; `alignment` cat {left, center, asymmetric}

### Weights
```
w1: int(6851,16)+1 = 26706, 26706/192069 = 0.1390
w2: int(4fe4,16)+1 = 20453, 20453/192069 = 0.1065
w3: int(e5b0,16)+1 = 58801, 58801/192069 = 0.3061
w4: int(5580,16)+1 = 21889, 21889/192069 = 0.1140
w5: int(fadb,16)+1 = 64220, 64220/192069 = 0.3344
sum = 1.0000
```

### Picks
```
pick 1: int(9426,16) = 37926, 37926 % 10 = 6 -> V6  (w1 = 0.1390)
pick 2: int(16d0,16) = 5840, 5840 % 9 = 8 -> V9  (w2 = 0.1065)
pick 3: int(65df,16) = 26079, 26079 % 8 = 7 -> V8  (w3 = 0.3061)
pick 4: int(2253,16) = 8787, 8787 % 7 = 2 -> V2  (w4 = 0.1140)
pick 5: int(dd70,16) = 56688, 56688 % 6 = 0 -> V0  (w5 = 0.3344)
selected: [6, 9, 8, 2, 0]
```

### Blended genome
```
content_max_width_px = 0.139*1200 + 0.1065*1040 + 0.3061*1360 + 0.114*1200 + 0.3344*680 = 1058.0480
hero_height_vh = 0.139*80 + 0.1065*35 + 0.3061*55 + 0.114*70 + 0.3344*40 = 53.0390
grid_columns = 0.139*2 + 0.1065*4 + 0.3061*3 + 0.114*4 + 0.3344*1 = 2.4127
section_spacing_rem = 0.139*6 + 0.1065*4 + 0.3061*10 + 0.114*5 + 0.3344*6 = 6.8974
alignment = {left: 0.6405, asymmetric: 0.253, center: 0.1065} -> left
```

### Snapped and implemented (after/index.html)

- `content_max_width_px`: 1058.048 -> --max-width: 1056px (16px grid)
- `hero_height_vh`: 53.039 -> --hero-height: 53vh
- `grid_columns`: 2.4127 -> --cols: 2
- `section_spacing_rem`: 6.8974 -> --section-gap: 7rem
- `alignment`: left -> data-align="left"

## Component 3 -- Interaction

### Population

| V | name | transition_ms | hover_lift_px | scroll_reveal_strength | nav_pattern | cta_style |
|---|---|---|---|---|---|---|
| V0 | Instant | 0 | 0 | 0.0 | static-top | underline-link |
| V1 | Springy | 450 | 6 | 0.8 | floating-pill | solid |
| V2 | Calm Fade | 600 | 0 | 1.0 | static-top | outline |
| V3 | Standard App *(prior)* | 200 | 2 | 0.3 | sticky-top | solid |
| V4 | Tactile | 120 | 4 | 0.0 | sticky-top | outline |
| V5 | Cinematic | 550 | 1 | 0.9 | floating-pill | underline-link |
| V6 | Brisk | 80 | 3 | 0.2 | sticky-top | solid |
| V7 | Gallery Hush | 350 | 0 | 0.5 | static-top | underline-link |
| V8 | Playful | 300 | 8 | 0.6 | floating-pill | solid |
| V9 | Utility | 150 | 1 | 0.0 | sticky-top | outline |

Gene schema: `transition_ms` num 0-600; `hover_lift_px` num 0-8; `scroll_reveal_strength` num 0-1; `nav_pattern` cat {static-top, sticky-top, floating-pill}; `cta_style` cat {solid, outline, underline-link}

### Weights
```
w1: int(4209,16)+1 = 16906, 16906/163815 = 0.1032
w2: int(c994,16)+1 = 51605, 51605/163815 = 0.3150
w3: int(c8b3,16)+1 = 51380, 51380/163815 = 0.3136
w4: int(5feb,16)+1 = 24556, 24556/163815 = 0.1499
w5: int(4ba7,16)+1 = 19368, 19368/163815 = 0.1182
sum = 1.0000
```

### Picks
```
pick 1: int(a39c,16) = 41884, 41884 % 10 = 4 -> V4  (w1 = 0.1032)
pick 2: int(9009,16) = 36873, 36873 % 9 = 0 -> V0  (w2 = 0.3150)
pick 3: int(3b21,16) = 15137, 15137 % 8 = 1 -> V2  (w3 = 0.3136)
pick 4: int(aa93,16) = 43667, 43667 % 7 = 1 -> V3  (w4 = 0.1499)
pick 5: int(6da2,16) = 28066, 28066 % 6 = 4 -> V8  (w5 = 0.1182)
selected: [4, 0, 2, 3, 8]
```

### Blended genome
```
transition_ms = 0.1032*120 + 0.315*0 + 0.3136*600 + 0.1499*200 + 0.1182*300 = 265.9840
hover_lift_px = 0.1032*4 + 0.315*0 + 0.3136*0 + 0.1499*2 + 0.1182*8 = 1.6582
scroll_reveal_strength = 0.1032*0.0 + 0.315*0.0 + 0.3136*1.0 + 0.1499*0.3 + 0.1182*0.6 = 0.4295
nav_pattern = {static-top: 0.6286, sticky-top: 0.2531, floating-pill: 0.1182} -> static-top
cta_style = {outline: 0.4168, underline-link: 0.315, solid: 0.2681} -> outline
```

### Snapped and implemented (after/index.html)

- `transition_ms`: 265.984 -> --transition: 266ms
- `hover_lift_px`: 1.6582 -> --lift: 2px (unchanged from before)
- `scroll_reveal_strength`: 0.4295 -> --reveal: 0.43
- `nav_pattern`: static-top -> data-nav="static-top"
- `cta_style`: outline -> data-cta="outline"

