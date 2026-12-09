# inkling-2-mini - logo-owayo-eulers (2026-12-09T20:51:36)

## Antwort (12933 Tokens, 104.598 s, Ende: stop)

### Denkphase

The user wants a logo for an ice hockey team: owl and hockey sticks. Team name "Owayo Eulers". Background should be solid or no background. Answer with exactly one complete SVG document in a code block. No external resources, no scripts.

Let me design an SVG logo. Owl with hockey sticks crossed. Colors: maybe navy/black with icy yellow/teal accents.

Let me create a nice SVG:

- Owl: body shape (rounded), two big eyes, beak, ear tufts, wings, feet maybe.
- Two crossed hockey sticks behind the owl.
- Text "OWAYO EULERS" maybe curved or straight.

Design coordinates: viewBox="0 0 800 800" perhaps.

Let me plan:

Background: none (transparent) — "am besten besitzt das Logo gar keinen Hintergrund" — ideally no background. So no rect background.

Hockey sticks crossed: A stick is a long thin shape with blade at the end. I can draw one as a path rotated.

Owl: center around (400, 380). Body: an ellipse-ish path. Eyes: two circles white with black pupils. Ear tufts triangles. Beak triangle.

Let me write SVG:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 900">
  <!-- crossed hockey sticks -->
  <g fill="none" stroke="..." ...>
```

Better to draw sticks as filled paths for clean look.

Hockey stick shape: shaft (long rectangle) + blade (horizontal rounded rectangle at bottom). I'll define a stick as a group and then rotate copies.

Stick definition (local coords, angled 45 degrees): Let me define stick along vertical axis: shaft from (0,-330) to (0,180) with width ~14, blade at bottom: from (0,180) curving right to (60, 195)... Actually hockey stick blade points horizontally. Let me draw:

```
<g id="stick">
  <path d="M-7,-340 L7,-340 L7,150 L40,175 Q60,183 60,205 L60,215 Q60,225 50,225 L-7,225 Z" fill="#2b2f38"/>
</g>
```

Hmm, that gives shaft and blade from same path. Then place via transforms: `<use href="#stick" transform="translate(400,400) rotate(35)"/>` and rotate(-35).

But "no external resources" — use/href internal is fine.

Colors: navy #12355b? Let's use ice-blue palette: dark navy #14213d, accent ice blue #7fd4e8, gold #f2c14e for owl accents.

Owl design (local coords around center 400,400):

Body: path like rounded shield:
`M400,220 C330,220 285,300 285,400 C285,500 340,570 400,570 C460,570 515,500 515,400 C515,300 470,220 400,220 Z`

Ear tufts: triangles at top: left `M330,235 L300,160 L380,205 Z`, right mirrored.

Belly feathers: lighter ellipse.

Eyes: two circles at (360,350) and (440,350) radius 38 white; pupils radius 18 dark; small highlight circles.

Eyebrows/brow arcs? Maybe give angry hockey look: angled brow lines above eyes — fun. Like V shapes: from (330,300) to (390,325) etc.

Beak: triangle at (400,410): `M400,395 L378,430 L422,430 Z` or downward pointing: `M385,405 L415,405 L400,440 Z`.

Wings: ellipses on sides.

Feet: small triangles/foot shapes at bottom.

Text: "OWAYO" big, "EULERS" below, or "OWAYO EULERS" on one line. Use font-family="Georgia, serif" or sans-serif bold. Since no external fonts, use generic families: `font-family="Arial, sans-serif"`. SVG text rendering depends on viewer, fine. Maybe put text inside a banner below owl.

Could add a stroke ring around the whole logo? Keep it simple: sticks behind, owl in front, text beneath.

Also add "EST." or "ICE HOCKEY"? Keep simple: "OWAYO EULERS" stacked with a small hockey stick flourish. Maybe curved text on a banner — path text requires textPath, allowed (no external resources). Could do simple text.

Let me design more carefully with coordinates.

viewBox="0 0 800 1000".

Sticks: translate(400,430), rotate(38) and rotate(-38). Stick length ~700. Draw stick:

```
<g id="stick">
  <path d="M-8 -330 H8 V170 L44 190 Q66 199 66 220 Q66 236 50 236 L-8 236 Z" fill="#1d2a44"/>
  <rect x="-26" y="-345" width="52" height="20" rx="6" fill="#f2c14e"/> <!-- knob/end cap -->
</g>
```

Hmm the knob at top: stick top is the end of shaft near hands; often there's a knob. Fine.

Actually for crossed sticks behind owl: blade should be at bottom (hockey sticks rest blades on ice). Rotating ±38°, blades will point left/right outward at the bottom — classic crossed sticks logo.

Owl centered at (400, 410) to sit on sticks. Should draw sticks first, then owl, then text.

Owl body path — let me craft a nice plump owl:

```
<path d="M400 245 C322 245 272 312 272 408 C272 512 330 588 400 588 C470 588 528 512 528 408 C528 312 478 245 400 245 Z" fill="#16324f"/>
```

Add outline stroke darker: stroke="#0d1f33" stroke-width="6".

Ear tufts:
left: `M318 268 L292 176 L382 236 Z` fill same body color with stroke.
right: `M482 268 L508 176 L418 236 Z`.

Belly: `M400 470 C345 470 318 505 318 545 ...` hmm. Simpler: belly patch ellipse: cx=400 cy=490 rx=72 ry=60 fill="#f2c14e" opacity? Maybe light cream belly with feather scallops. Let's do cream belly: `<path d="M400 405 C340 405 315 455 315 500 C315 555 355 575 400 575 C445 575 485 555 485 500 C485 455 460 405 400 405 Z" fill="#f5ead2"/>` Actually the body extends to 588, belly could sit inside lower half.

Eyes: two circles: left (352, 350) r=42, right (448, 350) r=42, fill #fff stroke dark 5. Pupils: r=17 fill #14213d, highlight r=5 white at offset.

Angry brows: left brow: `M316 292 L392 322` stroke #0d1f33 stroke-width 10 linecap round. Right: `M484 292 L408 322`. Good "determined hockey owl".

Beak: `M400 388 L372 425 L428 425 Z`? That points down: top edge horizontal at y=388? Actually beak pointing down: apex at bottom. Path: `M378 400 L422 400 L400 438 Z`. fill gold #f2c14e stroke dark.

Wings: left wing ellipse rotated: `<ellipse cx="296" cy="440" rx="26" ry="85" fill="#0d1f33" transform="rotate(18 296 440)"/>` hmm wings slightly darker than body. Body fill #16324f; wings #0d1f33 maybe. Right wing rotate(-18).

Maybe add wing feather lines. Keep moderate.

Feet: two little feet at bottom over sticks? Owl body bottom ~588. Feet: small shapes at (360,590) and (440,590): three-toed shapes. Simple: `<path d="M345 585 h30 l-5 18 h-20 Z" fill="#f2c14e"/>` Eh. Or claws: for each foot, a small rounded rect with 3 notches. Keep simple: two gold ovals/feet: `<ellipse cx="360" cy="592" rx="26" ry="12" fill="#f2c14e"/>` similar at 440. Might overlap text if text below.

Text: y=690: "OWAYO" font-size 64 bold letter-spacing; y=755: "EULERS"? Or one line "OWAYO EULERS" at y=710, font-size 46. Width check: 800 wide canvas, 13 chars at 46px bold — roughly 13*30 = 390px, fits.

Maybe a small separator line or diamond with hockey stick icon. Add "EST. 2024" no... keep: line above text: a small banner? Let's add a thin gold rule with center diamond above text.

Also ice skate? No.

Title/desc for accessibility: `<title>Owayo Eulers – Eishockeylogo</title>`.

Let me also add subtle icy shimmer: maybe not necessary. Keep clean.

Colors final:
- Navy body: #1b3a5c
- Darker outline: #0e2338
- Belly cream: #f3e9d2
- Gold: #f2b134
- Ice blue accent: #8fd3e8 maybe for sticks? Sticks could be gold and navy. Let's make sticks: shaft navy #1b3a5c with gold knob and gold blade tip? Simpler: shaft gold #f2b134 with dark outline, blade dark navy? Hmm.

Design: sticks gold shaft + black blade could look nice. Let me do: stick fill dark navy #0e2338 for shaft with gold blade? Actually to differentiate from owl, make sticks ice blue (#a9d8e8) with dark outline — reads as hockey equipment on ice. Let's do shaft #d7e9f2 fill with #0e2338 stroke, blade same. Gold knob at top.

Stick path with stroke: 

```
<g id="stick">
  <path d="M-9 -330 L9 -330 L9 158 L46 182 Q72 192 72 214 Q72 232 56 232 L-9 232 Z" fill="#dcebf3" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
  <rect x="-30" y="-356" width="60" height="26" rx="10" fill="#f2b134" stroke="#0e2338" stroke-width="6"/>
</g>
```

Wait, using stroke on path and filling: fine.

Crossed positions: left stick rotated 32° around (400,420)? If blade bottom points outward: rotate(35) makes the stick's bottom move toward +x? Rotating a vertical line by +35° (clockwise in SVG since y down) — bottom of stick moves toward +x? Rotation transform rotate(angle) rotates clockwise for positive angle in screen coords (y down). A point (0, 200) (bottom) rotated by 35° → (200 sin35? let's compute: rotation by θ: x' = x cosθ - y sinθ; y' = x sinθ + y cosθ. Point (0,200), θ=35°: x' = -200 sin35 ≈ -114, y' = 200 cos35 ≈ 164. So bottom moves left. Hmm so positive rotation moves bottom to the left. So for a blade pointing to the left at bottom, rotate(+35); blade pointing right at bottom, rotate(-35). Crossed sticks: one with blade to the left, other to the right — yes crossed above. With rotation ±35°, shafts cross at center. Good.

Place sticks translated to (400, 400). Owl centered at (400, 400) slightly on top. Total height: stick top -356, bottom 232 (local), rotated extents: 356*cos35 + 30*sin35 ≈ 356*0.819 + 30*0.574 ≈ 291+17 = 308. So sticks from y≈92 to y≈708 within canvas with translate y=400... wait translate (400,400): top local (0,-345) rotated: x' = -(-345)? point (0,-345): x' = 345 sin35 ≈ +198? x' = x cosθ - y sinθ = 0 - (-345)(0.574) = +198; y' = x sinθ + y cosθ = -345*0.819 = -282. So top goes to (400+198? for rotate(35)) — that's one stick top at right. Hmm asymmetric okay, sticks cross.

But stick blades crossing above/below owl: shafts cross at center which is where owl body sits; blades at bottom spread out, tops spread out — classic. Blade y local 232 → rotated y' = 232*0.819 ≈ 190 → y=590. So blades at y≈590, owl body bottom at 588, feet around 590. Might overlap blades. Fine—blades are behind.

Maybe shift owl up slightly: body center (400, 390), feet ~585. Text at y 700+. Blades at ~600 spread horizontally ±250. Text centered may overlap blades? Blade horizontal extent local up to x=72+? blade extends to x=72 local; rotated extent minor. Blades occupy y 560-610 roughly, spread x 250-550? Rotated blade center (0,232) rotated ±35: (±133, 190) → (267, 590) and (533, 590) for rotate(+35)/(-35). Plus blade extension ±72 local along rotated axis. So blades around (240-300, 570-620) and (500-560, 570-620). Text centered at 400, y 700+ — clear.

Text: 
- "OWAYO EULERS" one line at y=720, font-size 44, letter-spacing 6, fill navy, bold sans-serif. Width approx 13 chars × (44*0.62+6) ≈ 13 × 33 = 430. Fits in 800.
- Subtitle: "ICE HOCKEY" at y=770, font-size 20, letter-spacing 10, fill gold darker? #c98a1e, small caps.

Add decorative rule with diamonds flanking "HOCKEY"? Let's do: at y=705 small gold divider with center diamond above "OWAYO EULERS"? Maybe text group at bottom:

- divider line y=660: from x=140 to x=360 and x=440 to x=660, stroke gold 3, with diamond at center (400,660).
- "OWAYO EULERS" y=720.
- "— ICE HOCKEY —" y=772? Might be cluttered. Keep: main name y=715, then small "ICE HOCKEY" y=762 letterspaced.

Actually team name is "Owayo Eulers" — maybe "OWAYO EULERS" as the big text and no extra subtitle, plus the divider. Keep it clean: big name, then small "ICE HOCKEY CLUB" beneath. That's decorative, fine.

Text stroke? Could add subtle outline: paint-order stroke with cream stroke for punch. `paint-order="stroke" stroke="#0e2338" stroke-width="2"` on text fill gold? Let's do: name in gold (#f2b134) with dark outline via stroke — strong logo look. paint-order="stroke fill" stroke="#0e2338" stroke-width="6" — strokes behind fill. Text length ~440 + stroke, fits 800. Font-size 48.

Small caps line: "ICE HOCKEY" 20px, letter-spacing 12, fill #1b3a5c? or ice-blue dark enough: #0e2338. On transparent background (white presumably) dark navy text reads well. Gold with dark outline works on light backgrounds; also on dark? Background transparent; user likely views on white. Dark outline around gold = sticker look, good on most backgrounds.

Owl eyes on transparent: white circles with dark stroke — good.

Let me also give the owl a subtle ice-rim? skip.

Refine wing shapes: 
Left wing path: `M292 380 C270 430 272 490 300 520 C318 492 322 430 316 392 Z`? Simpler: ellipse with rotate. I'll use path-ish ellipses:

`<ellipse cx="288" cy="455" rx="24" ry="78" fill="#0e2338" transform="rotate(14 288 455)"/>`
Right: `<ellipse cx="512" cy="455" rx="24" ry="78" fill="#0e2338" transform="rotate(-14 512 455)"/>`

Add 2 feather arcs on each wing: stroke lighter gold? Keep simple lines: `M282 420 q14 60 6 105` stroke #f2b134? Could add cute scallop lines: `M272 440 q18 8 30 0` etc. Skip extra.

Belly: cream patch with scallop feather texture: use path fill cream, plus 3 small arcs strokes in light gold/brown.

Belly path: `M400 412 C340 412 312 462 312 510 C312 556 352 578 400 578 C448 578 488 556 488 510 C488 462 460 412 400 412 Z`

Scallops: arcs at y=470,505,540: `M335 470 q16 14 32 0 q16 14 32 0 q16 14 32 0 q16 14 31 0` stroke #d9c79b fill none width 4. Do three rows offset. Maybe two rows.

Eyes positioned at y=330, beak at 395.

Ear tufts stroke: they need stroke joined with body outline; draw tufts first then body over them? Tufts behind body: tuft triangles then body path covers their base — but body fill will cover tuft bottom; stroke draw order: draw tufts with stroke, then body fill over — body outline stroke would then overlay tuft base, acceptable.

Better: draw tufts behind body with stroke; body covers tuft base edges. Fine.

Body: fill #1b3a5c stroke #0e2338 sw 6.

Tuft left: `M322 258 L296 168 L386 232 Z` stroke join round. Right: `M478 258 L504 168 L414 232 Z`.

Inner tuft detail: small ice-blue triangle inside each tuft: left `M330 235 L315 190 L362 225 Z` fill #8fd3e8. Cute.

Face discs: many owls have facial discs — dark ring around eyes? Eyes: white circles with stroke dark, pupils dark with gold ring? Let's do: eye white r=40, pupil gold r=18? Actually classic owl: yellow eye + black pupil. White face + navy pupil reads clean. Or gold iris with navy pupil — ties palette. Let's do: eye circle fill #f2b134 stroke dark 5; pupil dark navy r=16; highlight white r=5 at (-4,-5).

Brows: thick dark line angled.

Beak: gold triangle: `M376 396 L424 396 L400 436 Z` fill #f2b134 stroke dark 5 join round. Slight notch? fine.

Feet: gold feet at bottom: `<path d="M350 578 l-6 20 h34 l-6 -20 Z" ...>`? Simpler: rounded rects: `<rect x="338" y="572" width="44" height="18" rx="9" fill="#f2b134" stroke="#0e2338" stroke-width="4"/>` at x=338 and x=418. These sit at bottom edge overlapping body; draw after body.

Text block below y=620.

Also maybe a frozen rink stripe? No background allowed; keep transparent.

Check overlapping: feet at y 572-590 x 338-382, 418-462 — owl body bottom 588 — feet drawn on bottom edge look fine.

Stick top knobs at y local -356..-330; rotated top points: for rotate(35): top local (0,-345): x' = 345 sin35 ≈ +198, y' = -345 cos35 ≈ -282 → (598, 118) for the +35 stick. Other stick top: rotate(-35): x' = -198? x' = x cosθ - y sinθ with θ=-35: x' = 0 - (-345)(sin(-35)) = -( -345 * -0.574) = -198? compute: -y sinθ = -(-345)*(-0.574) = (345)*(-0.574) = -198. y' = x sinθ + y cosθ = 0 + (-345)(0.819) = -282 → (202, 118). Good, knobs at (202,118) and (598,118) — nice spread. Bottom blades: rotate(35): blade center local (0,232): x' = -232 sin35 = -133 → x=267, y' = 232*0.819 = 190 → y=590. rotate(-35): x' = +133 → x=533, y=590. Nice.

But wait, blades extending local x from -9..72 at bottom: rotate(35) blade bottom tip local (72,214): x' = 72*0.819 - 214*0.574 = 58.9 - 122.7 = -63.7 → x=336? hmm wait x' = x cosθ - y sinθ = 72*0.819 - 214*0.5736 = 58.97 - 122.8 = -63.8; y' = x sinθ + y cosθ = 72*0.574 + 214*0.819 = 41.3 + 175.2 = 216.5 → point (336, 616). That's the blade tip reaching toward center-bottom. Interesting: blades point toward viewer side center under owl. Hmm blade pointing toward center bottom looks like crossed sticks with blades pointing inward-ish. Actually classic crossed sticks have blades at bottom spreading outward (left blade on right side? no—crossed like X, blades both at bottom, spread outward). With rotate(+35), bottom moves left and blade (extending local +x)... local +x is "right" of stick; after rotating clockwise by 35°, local +x direction points down-right. So blade extends down-right along blade direction. Hmm blade local extends roughly horizontally +x (length ~63 beyond shaft). After rotation, it points toward (+0.819, +0.574)*63 → down-right. So for rotate(35) stick (left-top knob... wait knob top went to right? rotate(35): top local → x' = +198 (right), bottom → x' = -133 (left). So stick runs from top-right to bottom-left (like "\" mirrored? top right, bottom left = "/" direction). Blade extends down-right from bottom tip → blade points toward bottom-center. And the mirror stick top-left, bottom-right, blade extends down-left → also toward bottom-center. Blades under owl pointing inward to center bottom. That looks like sticks forming an X with blades converging downward — like classic hockey crest. 

Alternatively flip blade direction so blades spread outward. Could flip stick: blade extends local -x. Then rotate(35) stick: bottom-left, blade extends down-left → outward. And mirror stick blade extends down-right → outward. That's the classic crossed sticks with blades spread at bottom. Let's do that: blade path extends toward -x: 

```
<path d="M-9 -330 L9 -330 L9 158 L-46 182 Q-72 192 -72 214 Q-72 232 -56 232 L-9 232 Z"/>
```

blade from shaft x=-9..9 down at y 158, then flares to -72 at y~205-232. Blade extends left. For rotate(35) stick (top right → bottom left), blade at bottom extends further down-left → outward to the left. Good. Mirror: extends down-right. 

Text y positions: name y=705? Blades at y up to 620; keep text at 710 with divider at 655. Feet at ~585, blades pass behind feet region (behind since drawn first). OK.

Vertical composition: canvas 800x860? Elements span y 110 (knobs top) to ~775 (subtitle). viewBox="0 0 800 860". Adjust: knobs top at y≈118-356? knob local y=-356..-330, rotated ≈ (0,-343): y' = -343*0.819 = -281 → y=119, plus knob half-width. Canvas top margin ~100 — fine, could shift everything down a bit or set viewBox starting 60. Simpler: set viewBox="0 0 800 880" and translate content by... I'll just translate stick groups to (400, 420) maybe. Let's compute with translate y=410: knobs y≈129, blades y≈600 tip ~627. Feet ~582-600? Body center y=390? Let me re-set owl center: body path bottom 588 with center 400... I designed owl around (400,400)-ish (body 245..588, center ~415). Fine: keep owl as designed (center y ~415), sticks translate (400,400). Feet 572-590. Text: divider y=665, name y=725, subtitle y=768. viewBox height 800. Blades tip ~627; divider at 655 — clear. Bottom margin: subtitle baseline 768 + descender → viewBox 800. Top: knobs at y≈114 minus stroke ~ 100. viewBox="0 80 800 700"? Keep 0 0 800 800, margins okay-ish (top 100, bottom 30). Let's shift whole stick/owl group up by 10: not needed.

Actually maybe simpler: viewBox="0 0 800 800", and wrap sticks+owl+text in one group, no translation. Bottom subtitle at 768 leaves 32 margin; top 114 leaves 114 margin — slightly top heavy visual? The knobs spread but center-top is empty; text block at bottom heavy. Visually okay for crest.

Alternatively reduce empty bottom by making name y=700, subtitle y=745, viewBox height 780. Let's just use "0 0 800 800" and accept.

Hmm, let me increase top margin balance: translate entire composition down? No — top empty because knobs spread to sides, leaving top-center empty. Could add small ice "sparkle" or a tiny ball/puck at top center? Add a hockey puck or a small ice-blue star/sparkle at top center (400, 70)? A puck: dark rounded rect with gold line at (400, 90): width 90 height 34 rx 8, fill #0e2338, gold stripe. Cute and fills the top. Add small "ice shine" sparkles near knobs? Keep puck.

Puck at (400, 95): `<rect x="355" y="76" width="90" height="36" rx="9" fill="#0e2338"/><rect x="355" y="89" width="90" height="10" fill="#f2b134"/>` — band. Slight rotate -4°? Keep straight. Then maybe text "OWAYO" between? no.

Also maybe add small diamonds flanking puck? skip.

Name font: bold 52px sans-serif with letter-spacing 5. Approx width: 13 glyphs incl space ~ (0.68*52 ≈ 35 + 5) ≈ 40 *12 + space → ~500. Fits 800 (margins 150). Good.

Subtitle "ICE HOCKEY": 20px, letter-spacing 14, width ≈ 10 glyphs*(0.6*20+14=26) ≈ 260. Fine.

Divider: line from 150 to 340 and 460 to 650 at y=662, stroke #f2b134 width 4, diamond at (400,662): `M400 650 L414 662 L400 674 L386 662 Z` fill gold stroke dark? Just gold fill.

Let me now write the final SVG carefully.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" role="img" aria-labelledby="title desc">
  <title id="title">Owayo Eulers – ICE HOCKEY LOGO</title>
  <desc id="desc">Stylized owl between crossed hockey sticks.</desc>
  <defs>
    <g id="stick">
      <path d="M-9 -330 L9 -330 L9 158 L-46 182 Q-72 192 -72 214 Q-72 234 -56 234 L-9 234 Z" fill="#dcebf3" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
      <rect x="-30" y="-358" width="60" height="28" rx="12" fill="#f2b134" stroke="#0e2338" stroke-width="6"/>
    </g>
  </defs>

  <!-- crossed sticks -->
  <use href="#stick" transform="translate(400 400) rotate(35)"/>
  <use href="#stick" transform="translate(400 400) rotate(-35)"/>

  <!-- puck -->
  <g>
    <rect x="352" y="70" width="96" height="40" rx="10" fill="#0e2338"/>
    <rect x="352" y="84" width="96" height="12" fill="#f2b134"/>
  </g>

  <!-- owl -->
  <g>
    <!-- ear tufts -->
    <path d="M322 262 L294 168 L388 234 Z" fill="#1b3a5c" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
    <path d="M478 262 L506 168 L412 234 Z" fill="#1b3a5c" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
    <path d="M332 236 L318 194 L364 226 Z" fill="#8fd3e8"/>
    <path d="M468 236 L482 194 L436 226 Z" fill="#8fd3e8"/>
    <!-- wings -->
    <ellipse cx="290" cy="452" rx="25" ry="80" fill="#0e2338" transform="rotate(13 290 452)"/>
    <ellipse cx="510" cy="452" rx="25" ry="80" fill="#0e2338" transform="rotate(-13 510 452)"/>
    <!-- body -->
    <path d="M400 244 C322 244 270 312 270 408 C270 512 328 588 400 588 C472 588 530 512 530 408 C530 312 478 244 400 244 Z" fill="#1b3a5c" stroke="#0e2338" stroke-width="6"/>
    <!-- belly -->
    <path d="M400 408 C338 408 310 458 310 506 C310 556 352 578 400 578 C448 578 490 556 490 506 C490 458 462 408 400 408 Z" fill="#f3e9d2" stroke="#0e2338" stroke-width="5"/>
    <path d="M330 468 q17.5 15 35 0 q17.5 15 35 0 q17.5 15 35 0 q17.5 15 35 0" fill="none" stroke="#d9c79b" stroke-width="4" stroke-linecap="round"/>
    <path d="M346 508 q17.5 15 35 0 q17.5 15 35 0 q17.5 15 35 0" ... hmm width mismatch
```

Let me compute scallop rows: belly spans x 310-490, center 400. Row 1: from 330 to 470, 4 humps of 35 width: "M330 468 q17.5 16 35 0 q17.5 16 35 0 q17.5 16 35 0 q17.5 16 35 0" → ends at 470. Good. Row 2: from 346 to 454? Use 3 humps of 35 from 345: 345→410→445? 3*35=105: 345+105=450. "M345 512 q17.5 16 35 0 q17.5 16 35 0 q17.5 16 35 0". Row 3: "M365 546 q17.5 16 35 0 q17.5 16 35 0" → ends at 435. OK.

Wait wing ellipses at cx 290: they extend beyond body left edge (body at x 270 at center). Wing at 290 rx 25 rotated — mostly inside body edge; wings should bulge out slightly. Body edge at y 452: body curve spans roughly x 276..524 at that height. Wing cx 290 rx 25 → spans 265..315, plus rotation — bulges to 265 slightly outside. Good.

Wings drawn before body so body stroke overlaps inner part of wing — actually wings behind body means wing outer edge visible outside body, with body's dark stroke cutting across the wing. Hmm, the body stroke (6px dark) will draw over wing inner region leaving wing visible as a dark sliver outside body. That looks like wings behind body. Good enough. Alternatively draw wings after body so full wing visible on top of body — looks like wings on chest, owl-like. Let's draw wings AFTER body: dark ellipse on top of navy body with subtle gold feather line. Then belly patch drawn after wings? Belly is central, wings at sides — no overlap except wings inner edge ~315 vs belly edge 310 — slight overlap at x 310-315; drawing belly after wings covers wing edges. Fine. Order: tufts, body, belly+scallops, wings, feet? Feet at bottom edge drawn last (after body) to overlap bottom outline. Eyes/beak after.

Wing feather detail: two small curved strokes on each wing: left wing `M278 420 q-8 60 10 100` stroke #f2b134? gold lines on dark wing — nice. Add stroke-width 4. Right mirrored.

Feet: `<rect x="336" y="570" width="46" height="20" rx="10" fill="#f2b134" stroke="#0e2338" stroke-width="5"/>` and x="418". Bottom of body 588, feet from 570 to 590 — sitting at bottom. Add 3 tiny toe lines? skip.

Eyes: left cx 352 right cx 448 cy 340 r 40. Brows: left `M312 292 L392 320` stroke #0e2338 width 11 round. Right `M488 292 L408 320`. Brows above eyes (eye top 300; brows at y 292-320 crossing eye top edge — good determined look, lines crossing eye circles slightly).

Beak `M376 396 L424 396 L400 438 Z` fill #f2b134 stroke #0e2338 sw 5 linejoin round. Beak below eyes (eye bottom 380, beak 396-438) fine.

Eye content: circle r 40 fill #fff? I said gold iris: circle r=40 fill #f2b134 stroke dark 6; pupil: circle r=16 fill #14213d at (cx, cy+2); highlight circle r=5.5 fill #fff at (cx-5, cy-6). Nice.

Add little ice shard sparkles around owl? Two 4-point star sparkles in top corners near blades: at (150, 300) and (650, 300)? Sparkles as paths: `M0 -18 L4 -4 L18 0 L4 4 L0 18 L-4 4 L-18 0 L-4 -4 Z` fill #8fd3e8. Place via transform translate. Adds flair. Two sparkles: translate(140 240) and translate(660 260) rotate small. Nice.

Also small ice line under text? skip.

Text styling:

```
<g font-family="Arial, Helvetica, sans-serif" font-weight="700" text-anchor="middle">
  <line .../> divider outside
  <text x="400" y="712" font-size="50" letter-spacing="5" fill="#f2b134" stroke="#0e2338" stroke-width="7" paint-order="stroke">OWAYO EULERS</text>
  <text x="400" y="752" font-size="19" letter-spacing="13" fill="#1b3a5c">ICE HOCKEY</text>
</g>
```

Letter-spacing 13 pushes text slightly right of center due to trailing spacing on last glyph (letter-spacing adds after each char including last, so centered text appears shifted left by 6.5px). Compensate x="406" or use dx. Minor: set x="406.5". Similarly name letter-spacing 5 → x="402.5". Fine, set text-anchor middle and x 402/406.

Divider: `<line x1="140" y1="660" x2="340" y2="660" stroke="#0e2338" stroke-width="4" stroke-linecap="round"/>` right x1="460" x2="660". Diamond at 400,660 gold with dark stroke width 3: `M400 649 L414 660 L400 671 L386 660 Z`.

Hmm — overall vertical space: name baseline 712 (52px font, top ~660)... wait divider y=660 then name baseline 712 — name cap height ~50px spans 665-712, ok tight but fine. Subtitle baseline 752 spans ~735-755. viewBox 800 → bottom margin 45. Good.

Top: puck at y 70-110, sparkles at ~240. Knobs at ~114. Overlap puck vs knobs: knobs at (202,118) and (598,118) horizontally far from puck (352-448). Good.

Font sizes: ensure "OWAYO EULERS" at 50px bold ≈ width 12 chars * ~34px + spacing ≈ 470. fits.

Check sticks vs text: blade bottom tip local (72? no, blade extends local -x now: tip local (-72, 214)). For rotate(35): x' = -72*0.819 - 214*0.574 = -58.97 - 122.8 = -181.8? Wait x' = x cosθ - y sinθ = -72*0.819 - 214*0.5736 = -58.97 - 122.77 = -181.7; y' = x sinθ + y cosθ = -72*0.5736 + 214*0.819 = -41.3 + 175.2 = 133.9 → point (218, 534). Hmm blade tip swings toward x 218, y 534 — inside region near wings/belly. Blades behind wings (drawn first) — partially hidden behind owl. That's fine: crossed sticks peeking out. Blades visible outward near bottom sides? Blade tip x 218 — beyond owl body (270)? 218 < 270, so blade tips poke out left of owl body at y ~534. Good, visible slivers. Knobs top at (598,118)/(202,118) visible. Shafts cross behind owl visible on sides. Great.

Add slight shadow? no background, skip.

Double-check stick top rect: rect x=-30 y=-358 w=60 h=28 rx=12 — shaft starts at -330, knob spans -358..-330. Good.

use href: modern browsers fine; add xlink:href too? xmlns:xlink not declared; href alone is fine for modern viewers. I'll include only href to avoid needing xlink namespace; or declare xmlns:xlink and use both for legacy. I'll use href only — acceptable.

Everything in one SVG, no scripts, no external resources. 

Let me also consider aria text inside SVG: `<title>` inside svg gives accessible name. Good.

Now, stroke-width 7 on text with paint-order stroke — text fill gold, outline dark — sticker look. 

Let me finalize the full SVG text carefully, ensuring valid path data, balanced quotes/tags. Write it out.

One more consideration: `letter-spacing` on text with text-anchor middle — as discussed, shift x slightly right of center: name x="402", subtitle x="406".

Sparkle path: `M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z` fill #8fd3e8 stroke #0e2338 stroke-width 3 join round. Place: translate(148 246) scale(0.9) rotate(12)? fine. And translate(652 250) rotate(-14) scale(0.75)? Vary sizes. Also maybe one small sparkle near puck. Two is fine.

Also, hockey sticks: I want them clearly behind owl but visible — ok.

Should text say "OWAYO EULERS" — user wrote Team heißt "Owayo Eulers" — uppercase styling fine.

Write final answer: exactly one ```svg code block, no other text.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" role="img" aria-labelledby="logoTitle logoDesc">
  <title id="logoTitle">Owayo Eulers – Eishockeylogo</title>
  <desc id="logoDesc">Stilisierte Eule mit muskulösen Augen vor gekreuzten Eishockeyschlägern, mitpuck und Schriftzug OWAYO EULERS.</desc>

  <defs>
    <g id="stick">
      <path d="M-9 -330 L9 -330 L9 158 L-46 182 Q-72 192 -72 214 Q-72 234 -56 234 L-9 234 Z"
            fill="#dcebf3" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
      <rect x="-30" y="-358" width="60" height="28" rx="12"
            fill="#f2b134" stroke="#0e2338" stroke-width="6"/>
    </g>
    <path id="sparkle" d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z"/>
  </defs>

  <!-- gekreuzte Schläger -->
  <use href="#stick" transform="translate(400 400) rotate(35)"/>
  <use href="#stick" transform="translate(400 400) rotate(-35)"/>

  <!-- Puck oben -->
  <g>
    <rect x="352" y="70" width="96" height="40" rx="10" fill="#0e2338"/>
    <rect x="352" y="84" width="96" height="12" fill="#f2b134"/>
  </g>

  <!-- Eis-Funkeln -->
  <use href="#sparkle" transform="translate(146 250) rotate(12)" fill="#8fd3e8" stroke="#0e2338" stroke-width="3" stroke-linejoin="round"/>
  <use href="#sparkle" transform="translate(654 254) rotate(-16) scale(0.75)" fill="#8fd3e8" stroke="#0e2338" stroke-width="3" stroke-linejoin="round"/>

  <!-- Eule -->
  <g>
    <!-- Ohren -->
    <path d="M322 262 L294 168 L388 234 Z" fill="#1b3a5c" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
    <path d="M478 262 L506 168 L412 234 Z" fill="#1b3a5c" stroke="#0e2338" stroke-width="6" stroke-linejoin="round"/>
    <path d="M334 236 L319 195 L364 226 Z" fill="#8fd3e8"/>
    <path d="M466 236 L481 195 L436 226 Z" fill="#8fd3e8"/>

    <!-- Körper -->
    <path d="M400 244 C322 244 270 312 270 408 C270 512 328 588 400 588 C472 588 530 512 530 408 C530 312 478 244 400 244 Z"
          fill="#1b3a5c" stroke="#0e2338" stroke-width="6"/>

    <!-- Bauch -->
    <path d="M400 408 C338 408 310 458 310 506 C310 556 352 578 400 578 C448 578 490 556 490 506 C490 458 462 408 400 408 Z"
          fill="#f3e9d2" stroke="#0e2338" stroke-width="5"/>
    <path d="M330 468 q17.5 16 35 0 q17.5 16 35 0 q17.5 16 35 0 q17.5 16 35 0"
          fill="none" stroke="#d9c79b" stroke-width="4" stroke-linecap="round"/>
    <path d="M345 512 q17.5 16 35 0 q17.5 16 35 0 q17.5 16 35 0"
          fill="none" stroke="#d9c79b" stroke-width="4" stroke-linecap="round"/>
    <path d="M365 546 q17.5 16 35 0 q17.5 16 35 0"
          fill="none" stroke="#d9c79b" stroke-width="4" stroke-linecap="round"/>

    <!-- Flügel -->
    <ellipse cx="290" cy="452" rx="25" ry="80" fill="#0e2338" transform="rotate(13 290 452)"/>
    <ellipse cx="510" cy="452" rx="25" ry="80" fill="#0e2338" transform="rotate(-13 510 452)"/>
    <path d="M282 408 q-12 56 8 106" fill="none" stroke="#f2b134" stroke-width="4" stroke-linecap="round"/>
    <path d="M518 408 q12 56 -8 106" fill="none" stroke="#f2b134" stroke-width="4" stroke-linecap="round"/>

    <!-- Füße -->
    <rect x="336" y="568" width="46" height="20" rx="10" fill="#f2b134" stroke="#0e2338" stroke-width="5"/>
    <rect x="418" y="568" width="46" height="20" rx="10" fill="#f2b134" stroke="#0e2338" stroke-width="5"/>

    <!-- Augenbrauen -->
    <line x1="312" y1="292" x2="392" y2="320" stroke="#0e2338" stroke-width="11" stroke-linecap="round"/>
    <line x1="488" y1="292" x2="408" y2="320" stroke="#0e2338" stroke-width="11" stroke-linecap="round"/>

    <!-- Augen -->
    <circle cx="352" cy="342" r="40" fill="#f2b134" stroke="#0e2338" stroke-width="6"/>
    <circle cx="448" cy="342" r="40" fill="#f2b134" stroke="#0e2338" stroke-width="6"/>
    <circle cx="352" cy="344" r="16" fill="#14213d"/>
    <circle cx="448" cy="344" r="16" fill="#14213d"/>
    <circle cx="346" cy="336" r="5.5" fill="#ffffff"/>
    <circle cx="442" cy="336" r="5.5" fill="#ffffff"/>

    <!-- Schnabel -->
    <path d="M376 396 L424 396 L400 438 Z" fill="#f2b134" stroke="#0e2338" stroke-width="5" stroke-linejoin="round"/>
  </g>

  <!-- Textbereich -->
  <line x1="140" y1="660" x2="338" y2="660" stroke="#0e2338" stroke-width="4" stroke-linecap="round"/>
  <line x1="462" y1="660" x2="660" y2="660" stroke="#0e2338" stroke-width="4" stroke-linecap="round"/>
  <path d="M400 648 L415 660 L400 672 L385 660 Z" fill="#f2b134" stroke="#0e2338" stroke-width="3" stroke-linejoin="round"/>

  <g font-family="Arial, Helvetica, sans-serif" font-weight="700" text-anchor="middle">
    <text x="402" y="716" font-size="50" letter-spacing="5" fill="#f2b134"
          stroke="#0e2338" stroke-width="7" paint-order="stroke" stroke-linejoin="round">OWAYO EULERS</text>
    <text x="406" y="756" font-size="19" letter-spacing="13" fill="#1b3a5c">ICE HOCKEY</text>
  </g>
</svg>
```
