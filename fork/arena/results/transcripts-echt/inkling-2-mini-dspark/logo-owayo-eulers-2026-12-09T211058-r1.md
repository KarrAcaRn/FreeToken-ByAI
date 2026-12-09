# inkling-2-mini-dspark - logo-owayo-eulers (2026-12-09T21:10:58)

## Antwort (16793 Tokens, 139.177 s, Ende: stop)

### Denkphase

The user wants a logo for an ice hockey team. The logo should contain an owl and ice hockey sticks. The team name is "Owayo Eulers". The background should be solid color, preferably no background at all. Answer with exactly one complete SVG document in a code block, no external resources, no scripts.

I need to create a good-looking SVG logo with:
- An owl (Eule)
- Ice hockey sticks (Eishockeyschläger)
- Text "Owayo Eulers"
- Solid or transparent background

Let me design this carefully. I'll create a circular emblem perhaps, or just a clean owl with crossed hockey sticks behind it.

Design plan:
- Canvas: 800x800 or similar
- Transparent background (no background rect) as preferred
- Crossed hockey sticks behind the owl
- Owl in the center - stylized geometric owl
- Banner or text below with "OWAYO EULERS"

Colors: maybe dark navy, gold/amber, white. Ice hockey theme - ice blue accents.

Let me construct the owl:
- Body: oval
- Head: could be integrated
- Eyes: large circles with pupils
- Wings: curved shapes on sides
- Beak: small triangle
- Ear tufts maybe
- Belly feathers

Hockey sticks: crossed, each stick has a shaft (long line) and blade (curved hook at bottom). Rotate them ±30 degrees around center.

Text: "OWAYO EULERS" in a bold font. Since no external resources, use font-family like "Georgia, serif" or "Arial, sans-serif" — those are standard. Use letter-spacing.

Let me write the SVG:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">
  <!-- crossed sticks -->
  <g transform="rotate(28 400 360)">
    <rect x="392" y="120" width="16" height="380" rx="8" fill="#1e3a5f"/>
    <path d="M392 500 L392 540 Q392 560 416 560 L470 560 Q470 544 452 544 L408 544 L408 500 Z" fill="#1e3a5f"/>
  </g>
  <g transform="rotate(-28 400 360)">
    ...
  </g>
  <!-- owl -->
  ...
  <!-- text -->
</svg>
```

Hmm, let me think more carefully about hockey stick shape. A hockey stick: long shaft slightly curved, then a blade that's perpendicular at the bottom. I can draw with a path:

Shaft from top, then curve into blade:
`M 400 130 L 400 430 Q 400 470 420 475 L 480 475 Q 490 475 490 490 ... ` hmm.

Simpler: shaft as rounded rect; blade as a rounded rect rotated/attached at bottom with a curved connector. Or draw the whole stick as one path:

Path: starts at top of shaft, goes down, bends 90° at bottom-left for blade:
```
M 392 140
L 392 440
Q 392 470 372 478  <!-- curve -->
L 320 478   <!-- blade extends -->
L 320 500
Q 320 508 332 508
L 386 508
Q 404 508 404 488
L 404 140
Z
```
That makes a shaft from x=392 to 404, going down to y=440-ish then curving to a blade extending left from x=320 to ~404 at y≈478-508. Good enough.

Actually let me make it cleaner: blade extends outward (away from center). With rotation ±25°, one stick leans left, other right; blade at the bottom curving outward.

Owl design (centered at ~400, 350):
- Body: ellipse cx=400 cy=380 rx=95 ry=110, fill brown or navy.
- Ear tufts: two triangles at top.
- Eyes: two big circles white with amber iris and black pupil, at y≈300.
- Brow/face disc: two overlapping circles or a heart-ish face shape.
- Beak: small diamond/triangle between eyes at y≈330.
- Belly: lighter ellipse with feather pattern (arcs).
- Wings: two side shapes (darker), maybe with scalloped bottom edge.
- Feet? Maybe hidden behind text banner.
- Feathers: small chevrons on belly.

Text: "OWAYO EULERS" below the owl, bold condensed sans. Could add a banner ribbon. Maybe a ribbon banner with the text. Let's do a simple modern approach: arc text? Text on path is fine without scripts. But rotated/curved text can be tricky. Simpler: straight text with letter-spacing, plus a small ice-blue underline and ice hockey-ish flair.

Maybe add small decorative elements: skate blades? Could add "EST. 2025" or "ICE HOCKEY CLUB". Keep simple: top small text "ICE HOCKEY" and large "OWAYO EULERS".

Actually, a nice design: circular badge with two crossed sticks behind, owl in center, and text in a banner across the bottom. Ribbon banner with text is classic hockey logo. But transparent background requested; ribbon banner with solid fill is fine.

Let me design:

viewBox 0 0 800 900.

Central circle: subtle ice-blue ring? They said background solid or none. A ring outline is fine (not a background). Maybe two concentric circles as border ring — that adds badge feel without background fill. Or no circle at all. I'll add a subtle double ring behind elements, strokes only.

Layers:
1. Crossed sticks (dark navy with white blade accent).
2. Owl body group.
3. Ribbon banner across lower third with text "OWAYO EULERS".
4. Small text above or below: "ICE HOCKEY CLUB".

Colors:
- Navy: #14213d or #1b2a4a
- Ice blue: #8fd3e8 / #a8d8ea
- Gold: #f2b632 / #e8a020
- White: #ffffff
- Owl body: warm brown? Brown vs ice theme — owls are brown; maybe a sleek dark navy owl with ice-blue accents to match team colors. Better cohesive: navy owl with gold eyes, white face discs, ice-blue belly pattern. Actually classic owl color brown could clash; stick to navy/gold/ice-blue palette for a modern sports logo.

Let's build owl carefully with SVG shapes:

Ear tufts: 
```
<path d="M330 215 L355 150 L380 210 Z" fill="#1b2a4a"/>
<path d="M470 215 L445 150 L420 210 Z" fill="#1b2a4a"/>
```
Body: ellipse cx=400 cy=390 rx=92 ry=118 fill #1b2a4a.
Face disc: a rounded shape, e.g., two overlapping ellipses forming heart-like face:
```
<path d="M400 245 C 350 235 315 265 315 310 C 315 355 350 375 400 375 C 450 375 485 355 485 310 C 485 265 450 235 400 245 Z" fill="#f2ead8"/>
```
That's like a rounded face plate. Fill light cream.

Eyes: circles cx=365 cy=315 r=30, cx=435 cy=315 r=30, fill gold (#f2b632); pupils: circle r=13 fill #14213d; white highlight circle r=5.

Beak: polygon points "400,330 382,358 418,358" fill #e8a020 or orange. Maybe a small diamond: points "400,332 385,352 400,368 415,352".

Belly: ellipse cx=400 cy=455 rx=58 ry=55 fill ice blue #a8d8ea with chevron feather marks (small arcs) in white/navy.

Wings: left wing: path from shoulder:
```
<path d="M318 330 C 285 350 275 430 305 480 C 330 470 335 400 330 350 Z" fill="#26395e"/>
```
Mirror for right.

Feet: two small shapes at bottom of body y≈505. Maybe skip since ribbon covers.

Text banner: ribbon shape around y=600-670. Ribbon with folded ends:
```
<path d="M180 610 L620 610 L620 680 L180 680 Z" fill="#f2b632"/>  <!-- main band -->
<path d="M180 610 L140 625 L180 680 Z" ...>  folded left tail
```
Ribbon tails: left tail: polygon "180,618 130,600 150,645 130,690 180,672" gold darker; right mirrored. Then text centered at (400, 655), font-size ~34, bold, letter-spacing 4, fill navy.

Top text: "ICE HOCKEY" small arcs above? Maybe put small text at y=130? The sticks go up high; placing text there may clutter. Alternatively put "EST. 2025 • ICE HOCKEY CLUB" below banner at y=740, small letter-spacing. And maybe two small diamonds/ice skate blades flanking.

Add sparkle/snowflake maybe: small snowflake shapes flanking banner or near owl. A simple 6-spoke snowflake in ice blue.

Also maybe add "Owayo Eulers" text inside badge and sticks crossed — good.

Let me also consider text font: use font-family="Georgia, 'Times New Roman', serif" for a classic emblem look, or sans like "Arial Black"/"Impact". Hockey logos often use bold condensed. Use font-family="'Arial Narrow', Arial, sans-serif" with font-weight="800"? To be safe across platforms: font-family="Arial, Helvetica, sans-serif" font-weight="900" letter-spacing="3".

Now, the exact layout. Let me define coordinates.

Canvas 800x900.

Ring: circle cx=400 cy=390 r=290, fill none, stroke #a8d8ea, stroke-width 6; inner circle r=270 stroke #f2b632 stroke-width 2. Actually maybe skip rings; crossed sticks extend beyond. Sticks length: from y=120 to y=560, rotated ±26°, their tips will extend beyond r=290 circle. That's fine—crossed sticks often extend beyond emblem. Alternatively emblem circle only around owl (r=170), sticks outside it crossing. Let me do: badge circle r=195 at (400,360) behind owl (fill white? no—transparent). Strokes only.

Hmm, transparent background: any fills other than text/shapes are fine. I'll do two thin rings behind, gold outer, ice-blue inner.

Sticks: shaft width 18. Left stick: drawn vertical centered x=400 in local group; rotate(24 400 360). Blade extends to the right at bottom. But for crossed look, left shaft should have blade extending left? Actually crossed sticks: left shaft goes from upper-left to lower-right, blade at bottom curving to the right... think of two sticks crossed like an X: stick A: top at left, bottom at right with blade curving right; stick B: top at right, bottom at left with blade curving left.

So stick A: rotate(-24 400 360) of a vertical stick? Vertical stick rotated by -24° (counterclockwise) has top going left, bottom going right. Yes: rotation -24° about center moves top toward left. Top tip: point above center moves toward left. Good. Blade at bottom extends to... in local coords, blade extends right at bottom (like a normal hockey stick pointing right). After -24° rotation, the blade still roughly extends right at the bottom. Stick A: top-left → bottom-right, blade curving right at bottom. Stick B: rotate(24 ...), top-right → bottom-left, blade curving left at bottom; draw its blade extending left.

Local stick paths (centered x=400):
Stick A (blade right):
```
<g transform="rotate(-24 400 360)">
  <path d="M391 110 L391 432 Q391 462 421 470 L478 470 Q500 470 500 492 Q500 512 478 512 L416 512 Q400 512 400 492 L400 110 Z" fill="#1b2a4a"/>
</g>
```
Hmm let me redo: shaft from x=391 to x=400 (width 9?) Let's do width 16: x=392 to 408.

Path: M392 110 L392 430 Q392 458 420 464 L470 464 Q492 464 492 486 Q492 506 470 506 L414 506 Q408 506 408 500 L408 110 Z

Let me verify the curve: start at (392,110), go down left edge to (392,430), then Q control (392,458) to (420,464): curve bends right. Then line to (470,464) — top edge of blade. Then Q (492,464) (492,486): right end of blade rounded top. Then L? from (492,486) Q (492,506) (470,506): bottom edge rounded. Then line to (414,506), then Q(408,506)(408,500): small curve up into shaft right edge. Then L408 110, close. Blade extends right from x≈392 to 492, at y 464-506. Shaft from y=110 to ~500 at x=392-408. Looks reasonable.

Blade accent: white stripe near end? Add small line: `<rect x="460" y="470" width="26" height="30" rx="6" fill="#a8d8ea"/>`? Maybe not needed. Add gold stripe on shaft: `<rect x="392" y="150" width="16" height="14" fill="#f2b632"/>`. Nice accent. And a white tip: `<rect x="392" y="110" width="16" height="10" rx="5" fill="#ffffff"/>`.

Stick B mirrored: rotate(24), blade extends left:
```
M392 110 L392 430 Q392 458 364 464 L314 464 Q292 464 292 486 Q292 506 314 506 L390 506 Q408 506 408 500 L408 110 Z
```
Wait mirror: blade extends left: shaft x 392-408, bottom curve to left: Q from (392,430) control (392,458) to (364,464); line to (314,464); Q (292,464)(292,486); Q(292,506)(314,506); line to (382,506); Q (408,506)(408,500)? Need Q to enter shaft right edge at (408,500): Q control (408,506) to (408,494)... simpler: L(392? ) Let's write:

M392 110 L392 430 Q392 458 364 464 L314 464 Q290 464 290 488 Q290 510 314 510 L392 510 L408 510 L408 500 L408 110 Z — hmm widths.

Let me simplify by drawing the mirrored stick via a group with transform `translate(800 0) scale(-1 1) rotate(-24 400 360)`? Transforms: rotate about center then mirror. Mirroring about x=400: `translate(800 0) scale(-1 1)`. Combined: `transform="translate(800 0) scale(-1 1) rotate(-24 400 360)"`. This applies right-to-left: rotate first, then mirror — that mirrors around x=400 (since translate 800 and scale -1: x' = 800 - x; mirror axis x=400. Yes). Stick A rotated -24 (top leaning left); after mirror, top leans right. Blade right becomes blade left. 

So:
```
<g transform="rotate(-24 400 370)"> stickA paths </g>
<g transform="translate(800 0) scale(-1 1) rotate(-24 400 370)"> same stickA </g>
```
Nice and consistent. Draw stickA with an id and <use>? Use is allowed (not external resource). `<use href="#stick"/>` with transforms — href works in SVG2; xlink:href older. Use both? Just define stick paths once in <defs> with id="stick", then <use> twice with transforms. Since no external resources, <use> with internal reference is fine.

But wait — will the owl sit on top of sticks: yes, draw sticks first.

Stick span: y 110 to ~510 local; rotated ±24°, tips reach roughly y from 110 down; center 370, top at distance 260, at angle 24°: horizontal offset 260*sin(24°)≈106, vertical 260*cos(24°)≈237 → top tip at (400-106, 370-237=133). x from 294 to 506 for tips... plus blade at bottom extends outward. Total width ~ from x=255 to x=545. Within 800 canvas fine.

Owl occupies center ~ x 300-500, y 150-520. Good.

Rings: circle r=210 at (400,370) stroke gold width 10? Let's make outer ring gold stroke 5 at r=228; inner ice-blue stroke 2 r=214. Cute badge. But sticks stick out beyond rings—fine.

Actually maybe skip heavy ring; keep it subtle. OK.

Text banner: ribbon around y=610. Owl bottom at ~530; banner below it. Banner main band: x from 170 to 630, y 600 to 678, fill #f2b632, with stitched edge? Add darker navy fold triangles behind at both ends and tail notches.

Ribbon construction:
- Left tail behind: polygon points "170,618 118,606 136,640 118,674 170,666" fill "#d99a1f"? Actually classic: tails stick out behind band on left/right, with a V notch cut. Draw tails first:
```
<path d="M170 610 L112 596 L128 638 L112 680 L170 668 Z" fill="#d99a1f"/>  left
<path d="M630 610 L688 596 L672 638 L688 680 L630 668 Z" fill="#d99a1f"/>  right
```
- Main band: rect x=160 y=600 w=480 h=78 rx=6 fill #f2b632; maybe top/bottom darker stripes: rect x=160 y=600 w=480 h=8 fill #ffffff33? Add subtle.
- Text "OWAYO EULERS" x=400 y=652, font-size 33, font-weight 800, letter-spacing 3, fill #14213d, text-anchor middle. Width check: 13 characters incl space, at 33px bold Arial avg char ~0.62em ≈ 20px + spacing 3 → ~13*23=300px +... fits 480. Good.

Sub-text below banner: "ICE HOCKEY CLUB • EST. 2025" y=725, font-size 20, letter-spacing 6, fill #1b2a4a, text-anchor middle. Maybe flanked by small snowflakes at x=240 and x=560, y=716.

Snowflake: simple 6-spoke: lines at 0,60,120° with small branch. Simple: 
```
<g stroke="#a8d8ea" stroke-width="4" stroke-linecap="round">
  <line x1="400" y1="720" ...> 
</g>
```
I'll create a symbol "snowflake" in defs scaled; place via use at (245,716) and (555,716).

Snowflake design (centered 0,0, radius 12):
lines: horizontal, vertical? 6 spokes at 30° increments — classic: 0°,60°,120° (through center) gives 6 arms. Each arm: line from center to r=12. Add small chevrons at r=7? Keep simple: 3 lines + center circle.

```
<g id="snow">
  <line x1="-12" y1="0" x2="12" y2="0"/>
  <line x1="-6" y1="-10.4" x2="6" y2="10.4"/>
  <line x1="-6" y1="10.4" x2="6" y2="-10.4"/>
  <circle r="3" fill="#a8d8ea" stroke="none"/>
</g>
```
with stroke on lines: set stroke on the group and fill none.

Small ice skate? Might be too much; skip.

Add two small gold diamonds flanking top? Place small snowflake above owl? There's sticks behind; fine.

Also add tiny stars/sparkles: 4-point star at (300,470) etc. Maybe two small plus-sparkles gold near wings. Optional; add subtle.

Now the owl details concretely:

Body group:
- Ear tufts: left: path M322 252 L330 178 L382 232 Z? Let's compute: ear tuft as triangle leaning outward: left tuft: points (330,240) (318,158) (375,225). Right: (470,240) (482,158) (425,225). Fill #1b2a4a.
- Body ellipse cx=400 cy=392 rx=94 ry=122 fill #1b2a4a.
- Belly patch: path or ellipse cx=400 cy=452 rx=60 ry=56 fill #f5efe0? Cream colored belly with chevrons navy. Actually make belly ice blue to add second color: fill #a8d8ea, chevrons navy strokes. Hmm cream face plate + ice-blue belly: nice.
- Face plate cream: path M400 250 C348 244 316 268 316 312 C316 352 350 372 400 372 C450 372 484 352 484 312 C484 268 452 244 400 250 Z fill #f5efe0.
- Eyes: gold iris circle r=26 at (362,312) & (438,312); pupil r=12 fill #14213d; highlight white r=4.5 at offset (-4,-5) relative; gold outer ring? iris outer stroke navy width 3.
- Beak: polygon 400,338 384,362 416,362 fill #e8a020 with slight inner line: add small line from 400,338 to 400,362 stroke #b56f13? Keep flat.
- Wings: left: path M318 330 C282 356 270 436 306 492 C334 476 338 386 332 342 Z fill #26395e (slightly lighter navy). Add feather: three white strokes? Maybe two curved strokes stroke #a8d8ea width 4: M312 380 C296 410 296 440 312 462; M326 392 C314 418 314 444 326 466. Mirror right via transform translate(800 0) scale(-1 1): reuse wing path with <use>. Right wing x = 800-x.
- Chest chevrons on belly: three rows of small "V" shapes stroke navy width 5 fill none:
  row1 y=428: M372 428 L400 442 L428 428
  row2 y=456: M368 456 L400 470 L432 456  (within belly ellipse rx60 ry56 center 400,452: y=456 x range 340-460 fine)
  row3 y=484: M374 484 L400 497 L426 484.
  Clip maybe not needed.

Feet: two small rects/toes at bottom y=505: skip (banner at 600, body ends 514; fine to leave feet out). Actually add simple feet: small orange triangles at (368,508) and (432,508) hidden partially by ... nothing covers; just add:
```
<path d="M366 508 l8 14 8-14 z" fill="#e8a020"/>
<path d="M428 508 l8 14 8-14 z" fill="#e8a020"/>
```
Body bottom at 392+122=514. Feet at 510-522 peeks out. ok.

Eyebrows? maybe fine.

Outline style: give owl a subtle white stroke? Sports logo sticker style: outer stroke on main silhouette. Could add stroke="#ffffff" stroke-width="6" on body ellipse and wings to create sticker cut-out look — nice for logos. But wings with stroke might look messy. Alternative: put whole owl group inside a subtle outline via paint-order stroke on body only. Let's add stroke #ffffff width 5 on body ellipse and face plate? Face plate stroke would outline face too much... Just body outline: stroke #ffffff stroke-width="6" on body ellipse and tufts group? Tufts are separate paths; stroke each.

Actually simpler & polished: sticker effect on the entire owl by drawing silhouette shape behind with stroke. Too complex; skip. Use white stroke on body ellipse + wing fills only. Fine.

Also gold collar? skip.

Top small text above owl? Could add small arc text "OWAYO" ... redundant with banner. Instead, above crossed sticks top: small snowflake gold? Add gold snowflake at (400, 92) small size, above where sticks rise at tips... sticks tops at x≈294 and 506, y≈133. Center top free. Put small snowflake (ice blue stroke) at (400, 96) sized 1.4x. Good.

Let me also double check crossed stick drawing vs owl overlap: owl body spans x 306-494, y 270-514; sticks shaft passes behind across that region—good, hidden partially by owl.

Now text font: I'll use font-family="Arial, 'Helvetica Neue', sans-serif". For a more sporty look use font-weight 900, transform uppercase.

Letter spacing in SVG text: attribute letter-spacing="4" works.

Banner ribbon "OWAYO EULERS": maybe two lines? "OWAYO" big and "EULERS" ? "OWAYO EULERS" on one line at 30px fits.

Let's also add small text "EST. 2025" inside banner? No, keep clean.

Sub-text: "ICE HOCKEY CLUB" at y=735 with letter-spacing 8, font-size 19, fill navy #14213d; flanked by snowflakes at x=250/550 y=727.

Hmm wait: banner y 600-678, sub-text at 730 fine, canvas height 900 leaves bottom margin 900-740=160 too much; adjust: use viewBox 0 0 800 800 and tighten: canvas top: sticks tips y≈120 (local 110 rotated ~ up to 133)... Add margin: viewBox 0 0 800 780? Let's calculate: top tip y≈125; snowflake at y=96... maybe reduce stick height. Simplify: viewBox="0 0 800 820", elements: sticks top y≈120, owl center y≈370, banner 600-678, sub-text 720, bottom margin 820-735 ≈ 80. Top margin: snowflake at 90, tips at 125. Balanced-ish. Let's set viewBox 0 0 800 800 and: local stick y from 100 to 500 (blade to 505). Center 350. Top tip ≈ y 350 - 250*cos24 ≈ 350-228=122. Snowflake at (400,74)? tips region x 294/506 — snow at center ok at y=80. Canvas 800x800: bottom: sub-text at y=730 + margin 70. Good.

Let me finalize coordinates:
- viewBox 0 0 800 800
- badge rings: outer r=232 at (400,360) gold stroke 5 fill none; inner r=216 ice-blue stroke 2.5.

Wait ring at 232 with owl body ry=122 (bottom 514): ring bottom at 360+232=592; banner at 600 — ok. Ring top at 128, sticks tips 122: fine.

Hmm rings nearly touch banner—ok.

- sticks: local group coordinates: shaft from y=112 to 500; blade to y=505; width 16 (x 392-408). rotate ±22° about (400,360).

Compute top tip position with rotation 22°: distance from center (400,360) to (400,112) = 248; vertical 248*cos22=229.6 → y=130; horizontal 248*sin22=92.7 → left tip (400-92.7=307,130) for -22° (top leaning left: rotate(-22) rotates counterclockwise; point above center moves toward... rotate(-22): (x,y) relative (0,-248) → x' = 0*cos(-22) - (-248)*sin(-22) = -248*sin(22)?? Let's compute properly: rotation matrix for angle θ: (x cosθ - y sinθ, x sinθ + y cosθ). θ=-22°: cos=0.927, sin=-0.375. Point (0,-248): x' = 0*0.927 - (-248)*(-0.375) = -(-248*0.375)=... careful: x' = x cosθ − y sinθ = 0 − (−248)(−0.375) = −(93) = −93. y' = x sinθ + y cosθ = 0 + (−248)(0.927) = −230. New point: (400−93, 360−230) = (307,130). Yes top leans left. 

- Blades at bottom local y 464-505: point (400,505) distance from center 145: x' for θ=-22: (0,145): x' = −145*sin(-22)=−145*(−0.375)=54.4; y' = 145*0.927=134.4 → (454, 494). Blade extends right locally; after rotation sticks slightly down-right; good, crossed X.

Stick blade extends local to x=492 (width ~100). Good.

- Owl as above, body cy 392.

Check owl overlaps sticks visually: sticks pass behind owl. Sticks visible above owl (y 112-270ish) and below (y 514-505? blade at bottom behind banner region). Blade y≈494-505+ rotation — banner at y=600 covers below; blade tips might peek between owl bottom (514) and banner top (600): blade y 494-505 before rotation... at center x=400 blade spans y 464-505; rotated, blade region shifts. For stick A rotated -22: blade polygon near (400..500, 464-505) → after rotation around (400,360): e.g., point (492,470): relative (92,110): x' = 92*0.927 − 110*(−0.375) = 85.3+41.3=126.6 → x=526.6; y' = 92*(−0.375)+110*0.927 = −34.5+101.9=67.4 → y=427. So blade around (527,427) — right side mid-height, partially behind wing/body? Body spans x≤494; blade at x 527-560ish visible to the right of body. Nice, tips peek out.

Stick B mirrored: blade visible left.

- banner etc as planned.

Also small ice-blue skate? skip.

Details for ribbon text with letter-spacing: text-anchor middle x=400; letter-spacing adds trailing space shifting center slightly left — acceptable; or set x=402.

Sub-text with letter-spacing 8 will shift; use x=404.

Snowflake at top center (400,76): 6-spoke radius 16, stroke #8fd3e8 width 5 linecap round, plus center circle gold r=4? Make it ice-blue with gold center.

Flanking snowflakes at (252,727) and (548,727) radius 11.

Gold sparkles: four-point star path at (298,232) and (502,232) near owl top corners: path "M0 -10 L2.5 -2.5 L10 0 L2.5 2.5 L0 10 L-2.5 2.5 L-10 0 L-2.5 -2.5 Z" fill #f2b632, placed with translate. Small size 0.8.

Hmm star at (298,232) might collide with left ear tuft (x≥318) fine.

Let me also add subtle drop shadow? No filters allowed? Filters are allowed in SVG (not scripts). But keep simple/clean; skip filters.

Now write the final SVG carefully.

Elements order:
1. sticks (2 use)
2. rings
3. gold sparkles
4. owl group
5. banner (tails, band, text)
6. sub-text + snowflakes + top snowflake

Define stick in defs with id="stick":

```
<g id="stick">
  <path d="M392 112 L392 428 Q392 458 424 464 L468 464 Q490 464 490 486 Q490 508 468 508 L414 508 Q408 508 408 500 L408 112 Z" fill="#1b2a4a"/>
  <rect x="392" y="150" width="16" height="12" fill="#f2b632"/>
  <rect x="392" y="112" width="16" height="9" rx="4.5" fill="#ffffff"/>
  <circle cx="455" cy="486" r="7" fill="#a8d8ea"/>  <!-- blade accent dot? -->
</g>
```
Hmm the dot on blade: blade spans x 392-490, y 464-508; dot at (455,486) r=7 → nice accent. ok.

But the gold stripe rect at y=150 overlaps white tip rect (y 112-121). fine.

Owl group:
```
<g>
  <!-- ear tufts -->
  <path d="M330 246 L322 150 L384 232 Z" fill="#1b2a4a"/>
  <path d="M470 246 L478 150 L416 232 Z" fill="#1b2a4a"/>
  <!-- body -->
  <ellipse cx="400" cy="392" rx="94" ry="122" fill="#1b2a4a"/>
  <!-- wings -->
  <path id? 
```
Left wing: M318 336 C286 360 276 432 310 486 C332 472 336 396 330 348 Z fill #26395e
Right: use with translate(800 0) scale(-1 1).
Wing feather strokes: left: path M312 384 C300 412 300 442 314 464 stroke #a8d8ea width 4 fill none linecap round; second: M330 376 C322 404 322 434 332 458 stroke #a8d8ea width 4? Wait these x positions are within wing region (276-336). ok. Mirror for right.

Face plate: path M400 248 C346 242 314 270 314 314 C314 356 352 376 400 376 C448 376 486 356 486 314 C486 270 454 242 400 248 Z fill #f5efe0
Eyes gold circles: (363,314) r=27, (437,314) r=27, fill #f2b632, stroke #14213d width 3
Pupils: r=12 fill #14213d; highlights r=4 fill #fff at (359,309) and (433,309) — relative offset (-4,-5).
Beak: polygon 400,340 382,364 418,364 fill #e8a020; small inner line: path M400 340 L400 362 stroke #b56f13 width 3? Adds beak ridge. ok.
Cheek? skip.

Belly: ellipse cx=400 cy=452 rx=58 ry=54 fill #a8d8ea
Belly chevrons stroke #14213d width 5 linecap round linejoin round fill none:
M370 430 L400 444 L430 430
M366 458 L400 473 L434 458
M374 486 L400 499 L426 486

Wait belly ellipse center (400,452) ry=54 → y from 398 to 506; chevrons at 430..499 within. x range at y=430: dy=-22, ry=54 → dx = 58*sqrt(1-(22/54)^2) = 58*sqrt(1-0.166)=58*0.912=52.9 → 347-453; chevrons x 366-434 fits. At y=486: dy=34, (34/54)^2=0.396, 1-... sqrt(0.604)=0.777*58=45 → 355-445; chevron 374-426 fits. Good. Corner feet at y~508.

Feet: path M366 506 l8 16 8-16 z fill #e8a020; mirrored M416 506 l8 16 8-16 z? that's right foot at x 416-432 vs left 366-382: place left at 362: M362 506 l8 16 8-16 z; right: M430 506 l8 16 8-16 z.

Wings: check left wing path: starts (318,336) on body edge (body left edge at cy392 rx94 → x=306 at mid; at y=336, dy=-56, dx=94*sqrt(1-(56/122)^2)=94*sqrt(1-0.210)=94*0.888=83.5 → left edge x=316.5). Good start (318,336). Outer control (286,360),(276,432): wing bulges left to x~276. Body left edge at y=432: dy=40, dx=94*sqrt(1-0.107)=94*0.944=88.7 → x=311. Wing extends to 276 beyond body: good, ruffled outside silhouette. Wing tip at (310,486): body at y=486: dy=94, dx=94*sqrt(1-0.594)=94*0.636=59.7 → x=340. Wing extends to 276+. Great, wing wraps outside body edge — that's what we want (visible).

Wings stroke: none; maybe stroke #14213d width 3 for definition? Try stroke #14213d width 3, opacity? Keep flat no stroke; different navy #26395e vs body #1b2a4a gives definition.

Body sticker outline: add stroke="#ffffff" stroke-width="7" on body ellipse AND feet? Ellipse stroke white will draw over wing start etc. It's drawn before wings/face so wings cover part. Ear tufts: fill same navy; stroke white? If tufts have white stroke, looks sticker-like: stroke-width 7 stroke #ffffff on tuft paths. Also wings? Add white stroke to wings too (width 6) but then feather strokes inside wings drawn after with their own stroke—fine.

Actually, wings have white stroke then body ellipse overlapped... draw order: tufts → wings → body ellipse (covers wing inner parts) → belly (clip? belly ellipse drawn on body, fine) → face → eyes → beak → chevrons → feet.

Wing white stroke will be covered by body ellipse partially—wings drawn before body, so body covers inner wing edges; white stroke on outer wing edge visible. 

Feet: draw before body? Feet at y 506-522; body bottom at 514; feet peek below if drawn after body? If drawn after, full foot visible overlapping body bottom edge; fine and looks attached. Draw feet after body, before belly? feet at y506+ mostly below body (bottom 514): visible part 506-522. White stroke on feet? small, skip white stroke; flat orange.

Order: tufts(white stroke) → wings(white stroke) → body(white stroke) → feet(no stroke) → belly chevrons → face plate → eyes → beak → feather strokes.

Feather inner strokes on wings: after wings; but wings get covered by body... feather strokes at x 300-332 region partially inside body (x≥306-318 region at y 380-460) — body drawn after would cover feather strokes! So draw feather strokes AFTER body: but they're strokes on the wing area x 276-336; body covers x≥~306 region... chevron region visible only outside body edge. Feather strokes at x≈296-310: partially covered. Hmm.

Reorder: tufts → wings → body (covers inner wing) → feather strokes (on visible wing, drawn over body edge—bad, crosses onto body).

Better: draw wing white stroke + feather strokes together after body, but clip? Simplest: skip feather strokes; instead make wing scalloped bottom edge with three scallops in a darker navy, no inner strokes. Wing path with scalloped bottom:

Left wing: M318 340 C288 362 278 424 296 470 Q304 462 310 472 Q318 468 322 478 Q330 470 334 474? — complicated.

Alternative cleaner design: skip 3D wings; keep simple flat owl: body, face, belly, feet tufts, with two small wing shapes drawn AFTER body as simple rounded shapes hanging on body sides within silhouette (like patches): ellipse-ish path on each side of body, same body navy but lighter #26395e, occupying x 320-360 area on the body (inside body), y 360-480: 

Left wing patch: path M328 352 C312 378 310 430 330 470 C344 452 346 396 340 360 Z fill #26395e. This sits on body left side. Right mirrored. Stroke none. Clean, no overlap issues.

Then body white stroke behind: draw body ellipse then wing patches on top. Wing patches stay within body silhouette. 

Wing patch shape check: at y=352, body left edge x=~311 (dy=-40, dx=88.7 → 311). Wing leftmost x=310-312 at y≈410 (dy=18, dx=91.7→x=308): 310-312 < 311 slightly outside? 310 < 311 means patch extends 1px outside; make it safe: control points ≥316. Use M330 350 C316 380 315 428 332 466 C345 450 347 398 342 360 Z. Left edge min ≈ 315 at y≈415; body edge at y=415: dy=23, dx=92.9→ x=307. Patch min 315 > 307 ✓ inside.

Feather detail on wing: add two short navy (#ffffff22?) small dashes: skip, keep clean flat.

OK final composition. Also small white highlight? skip.

Banner:
- left tail: path M168 612 L104 596 L122 638 L104 682 L168 668 Z fill #c98a17? darker gold #d99a1f. Right: M632 612 L696 596 L678 638 L696 682 L632 668 Z.
  Tail notch: the tail points: top-left (104,596), inner (122,638) creates V cut inward? Path: M168 612 → line to (104,596) → line to (122,638) → line to (104,682) → line to (168,668) → close. Shape: ribbon tail with notch: from (168,612) top-right of tail to (104,596) top-left, to (122,638) diagonal into notch, to (104,682) bottom-left, to (168,668) bottom-right. Yes that makes a ribbon tail with a V-notch at left edge (notch pointing right at x=122). Good.
- main band: rect x=158 y=598 w=484 h=82 rx=10 fill #f2b632.
- band inner stripe: rect x=158 y=606 w=484 h=6 rx=3 fill #ffffff opacity .35? And bottom stripe similarly? Add subtle: rect x=158 y=668 w=484 h=6 fill #c98a17 opacity .6? Maybe keep single stripe top: rect x=158 y=606 w=484 h=7 rx=3.5 fill #ffe08a.
- text: x=400 y=654? Band y 598-680, center 639; text baseline y≈657 for 30px font. font-size 32, letter-spacing 4, fill #14213d, font-weight 800? Use 900.

Sub-text y=726: "ICE HOCKEY CLUB" font-size 19 letter-spacing 7 fill #14213d opacity .85? Full opacity. Snowflakes at (246,719) and (554,719) radius 10 stroke #1b2a4a? Ice blue. Use ice blue #8fd3e8 with navy outline... just ice blue strokes.

Top snowflake at (400,78): spokes stroke #8fd3e8 width 5, plus gold center circle r=5.

Also gold sparkles near owl: at (283,262) and (517,262): small 4-point stars fill #f2b632, scale 0.9. Path defined as id="spark".

Rings: outer circle cx=400 cy=362 r=236 stroke #f2b632 stroke-width 6 fill none; inner circle cx=400 cy=362 r=221 stroke #8fd3e8 stroke-width 3 fill none.

Sticks rotated ±22° about (400,362)? Earlier calc used center 360 — use 362 consistent-ish; fine.

Wait: rings cross over the owl/sticks? Rings drawn after sticks, before owl: outer r=236 top at y=126 — crosses sticks visually (rings pass in front of sticks). That's fine; rings are thin. But ring bottom y=598 passes behind banner at 598 — banner drawn later, covers ring bottom. Nice badge look.

Hmm, ring crossing at bottom behind banner fine.

Let me also double check text width: "OWAYO EULERS" with letter-spacing 4 at font-size 32: chars: O,W,A,Y,O,space,E,U,L,E,R,S = 12 glyphs. Avg width ~0.65*32=20.8, plus 4 spacing = ~24.8*12 ≈ 298px. Fits 484. Good.

Now, write it. Also include <title> for accessibility. No background rect per request.

Snowflake definition:
```
<g id="snow">
  <line x1="-12" y1="0" x2="12" y2="0"/>
  <line x1="-6" y1="-10.4" x2="6" y2="10.4"/>
  <line x1="-6" y1="10.4" x2="6" y2="-10.4"/>
</g>
```
Used in groups with stroke attributes and transforms; add center circle separately.

Spark definition:
```
<path id="spark" d="M0 -11 L3 -3 L11 0 L3 3 L0 11 L-3 3 L-11 0 L-3 -3 Z"/>
```

Gold center circle for top snowflake: circle cx=400 cy=78 r=5 fill #f2b632.

Top snowflake lines: use <g stroke="#8fd3e8" stroke-width="5" stroke-linecap="round"><use href="#snow" transform="translate(400 78) scale(1.4)"/></g> then center circle.

Flanking: <g stroke="#8fd3e8" stroke-width="4" stroke-linecap="round"><use href="#snow" transform="translate(246 719)"/><use href="#snow" transform="translate(554 719)"/></g><circle cx="246" cy="719" r="3.5" fill="#8fd3e8"/><circle cx="554" cy="719" r="3.5" fill="#8fd3e8"/>

Sub-text baseline with letter-spacing: set x=400 y=726 text-anchor="middle". letter-spacing shifts slightly; acceptable.

Now check ears tufts coordinates vs face plate: tuft at (322,150)-(330,246)-(384,232). Body top at y=270 (392-122=270). So tufts stick up from 150 to 246 — but there's a gap between tufts top (150) and owl head region (270)? Tufts bottom edge at y=246 overlaps... body starts 270, face plate starts 242 (y=242..248). Tufts (150-246) overlap face plate top (~248) by a bit and connect. Tufts should connect to body though; gap 246→270 is covered by face plate (248-376) at center-x region. Tuft x range 322-384; face plate spans 314-486, y 242-376. Tuft bottom (330,246),(384,232): inside face plate region horizontally and vertically near top. So tufts appear as spikes above the face disc emerging — acceptable: they look like ear tufts rising behind/above head? They'd look like brows. Hmm.

Better: make tufts start at y=215 to y=150 and be drawn BEFORE face plate, so face plate covers their bases; they'd look like ear tufts behind face. Draw order: tufts → body → wings → face plate... face plate covers tuft bases at y 232-246. Tuft visible part: y 150-242ish. The face plate top is at y≈242-248 in center, but at x=330-384, plate top edge: plate is a blob, top edge near y=246-250 across x 330-470. So tuft visible from 150 to ~248. Looks like ear tufts above the face disc — reasonable owl look.

Alternatively make body larger/extend up: it's fine.

Check tufts white stroke: stroke #ffffff width 6 linejoin round on tuft paths. With paint-order? strokes will draw over fill (drawn normally: stroke straddles edge). OK.

Feet drawn after belly? Feet at y 506-522; body bottom 514; belly bottom 506. Draw feet after body but before belly? Belly covers to 506; feet below that. Draw feet right after body.

White stroke on body ellipse width 7 — belly/face drawn over it. Feet drawn after body ellipse: feet at y 506-522 partially outside (body bottom edge 514): bottom half of feet visible, top half overlaps body fill — looks attached. Good.

Wings: drawn after body? Wing patches after body, inside silhouette. Then chevrons... belly ellipse (after wings) — belly center (400,452) rx58: left edge x=342; wing right edge x≈347 → slight overlap at y 380-466 between wing (max x 347) and belly (min x 342): overlap 5px, belly drawn after wing → belly edge covers wing inner edge: fine.

Feather strokes: skip; instead add tiny chevrons on wings? Small "v" marks: on left wing: path M322 392 L334 402 L326? hmm keep simple: two short curved strokes:
left: <path d="M322 386 C316 408 316 434 326 456" stroke="#a8d8ea" stroke-width="4" fill="none" stroke-linecap="round"/>
right mirrored via use on group? Use translate(800 0) scale(-1 1).

These strokes x range 316-326; body left edge at y=400: dy=8, dx≈94 → x=306; at y=456: dy=64, dx=94*sqrt(1-(64/122)^2)=94*sqrt(1-0.274)=94*0.85=80 → x=320. Wing region x 316-332 at y=456 vs body edge x=320 → stroke at x=326 outside body edge (320)? 326>320 meaning inside body side (body spans 320-480 at y456). So stroke inside body — fine, it's on the wing patch area (wing x 315-347 at y≈450). Body fill behind? Wait body fill is navy; wing patch drawn over body; feather stroke over wing patch — visible on navy. Good.

But the left feather stroke at x316-326 at y 386-456: body edge at y=386 (dy=-6): x=306; stroke inside body ✓.

Eyes highlight: white circles r=4.5.

Now banner text font-size 30, weight 900, letter-spacing 4, fill #14213d.

Sub-text: "ICE HOCKEY CLUB" — German-ish? Team name "Owayo Eulers" is cute (Owayo? Eulers). Keep exactly requested: "OWAYO EULERS". Sub: "ICE HOCKEY CLUB".

Also add small gold diamonds at banner text sides? skip.

Sparkles positions: (283,262) left of left eye, (517,262) right. Above face plate corners. Might overlap tuft (x322-384 y150-246)? 283 < 322 ✓, 517 > 384+... right tuft x 416-478; 517>478 ✓.

Draw sparkles after rings before owl, or anywhere top-ish; put after owl, before banner.

Also maybe add "★"? no, keep.

Double-check ribbon tail left path orientation — fine.

Sub-text snowflakes sized to match text width: text "ICE HOCKEY CLUB" 15 chars at 19px ls 7: width ≈ 15*(0.65*19+7) ≈ 15*19.35 ≈ 290px → spans 255-545. Snowflakes at 246/554 would overlap text! Move flanking snowflakes to x=225 and x=575, or shrink spacing to 5 and place at 240/560. Text half-width ~145 → spans 255-545. Snowflake at 240 overlaps start (255) by ~15px. Place at x=228 and x=572, radius 10 → spans 218-238 and 562-582 ✓.

Alternatively drop flanking snowflakes; place small ice skates? Keep snowflakes at 228/572.

Top snowflake at (400,78): sticks tips at y≈130; fine.

Also add two small gold dots flanking sub-text? no.

Check overall vertical balance: top snow 78, tips 130, owl 150-522, banner 596-680, text 726, bottom margin 800-726=74. Top margin 78 vs bottom 74 ✓ nice.

Rings: r=236 outer at cy=362: bottom 598 meets banner top 598 — the ring's bottom arc hides behind banner band (drawn after) ✓; top arc 126 vs tips 130 — overlap, fine.

Left/right ring extent: x 164-636; tails extend to 104/696 — beyond rings, fine.

Now write final code. Ensure DOCTYPE not necessary; "complete SVG document" with xmlns. Add width/height? Use viewBox only (responsive). Add <title>Owayo Eulers – Hockey-Logo</title>.

Font: font-family="Arial, Helvetica, sans-serif".

Write the stick def once in defs, use with two transforms:

<use href="#stick" transform="rotate(-22 400 362)"/>
<use href="#stick" transform="translate(800 0) scale(-1 1) rotate(-22 400 362)"/>

Wait mirroring: translate(800 0) scale(-1 1) rotates... order: transforms apply left-to-right? In SVG, transform attribute lists are applied right-to-left (i.e., the rightmost transform is applied first to the coordinate system)? Actually in SVG, transform="a b c" means: translate then... The list is applied in order: the coordinate system is transformed by each in sequence, equivalent to matrix multiplication M = T * S * R, applied as M * point. So rotate first, then scale, then translate: point p → T(S(R(p))). p rotated about (400,362), then multiplied by (-1,1) and shifted by +800 x → x' = 800 - x. Mirror across x=400 ✓.

Draw stick in defs:
```
<g id="stick">
  <path d="M392 112 L392 428 Q392 458 424 464 L468 464 Q490 464 490 486 Q490 508 468 508 L414 508 Q408 508 408 500 L408 112 Z" fill="#1b2a4a"/>
  <rect x="392" y="152" width="16" height="14" fill="#f2b632"/>
  <rect x="392" y="112" width="16" height="10" rx="5" fill="#ffffff"/>
  <circle cx="452" cy="486" r="7" fill="#8fd3e8"/>
</g>
```
Blade bottom y=508 near owl bottom area 514; fine.

Hmm white tip rx 5 at top: y 112 height 10 → rounded top. Good.

Owl white stroke: body ellipse stroke #ffffff stroke-width 7. Tufts stroke white 6, linejoin round.

Face plate: fill #f7f0dd.

Let me also slightly color body: use #22304f? Choose #1e2c49.

Wing patch fill #2a3b5c.

Belly #9fd9ee. Chevron stroke #14213d.

Feet #e8a020.

Beak #e8a020, ridge #c47a14.

Eyes: iris #f2b632 stroke #14213d width 3; pupil #14213d; highlight #ffffff.

Everything consistent.

Text: "OWAYO EULERS" — exact. 

Now compute ring stroke color redundancy fine.

Write final answer with exactly one svg code block.

One more consideration: href vs xlink:href — modern browsers support href in <use>. To be safe include both? xlink requires xmlns:xlink. I'll just use href (fine in modern browsers).

Center text with letter-spacing: text-anchor middle accounts spacing poorly at end (adds spacing after last char, shifting left by spacing/2). Set letter-spacing 4, fine visually.

Final check of all coordinates and write it.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">
  <title>Owayo Eulers – Eishockey-Logo</title>

  <defs>
    <g id="stick">
      <path d="M392 112 L392 428 Q392 458 424 464 L468 464 Q490 464 490 486 Q490 508 468 508 L414 508 Q408 508 408 500 L408 112 Z" fill="#1e2c49"/>
      <rect x="392" y="152" width="16" height="14" fill="#f2b632"/>
      <rect x="392" y="112" width="16" height="10" rx="5" fill="#ffffff"/>
      <circle cx="452" cy="486" r="7" fill="#8fd3e8"/>
    </g>
    <g id="snow">
      <line x1="-12" y1="0" x2="12" y2="0"/>
      <line x1="-6" y1="-10.4" x2="6" y2="10.4"/>
      <line x1="-6" y1="10.4" x2="6" y2="-10.4"/>
    </g>
    <path id="spark" d="M0 -11 L3 -3 L11 0 L3 3 L0 11 L-3 3 L-11 0 L-3 -3 Z"/>
  </defs>

  <!-- Angekreuzte Eishockeyschläger -->
  <use href="#stick" transform="rotate(-22 400 362)"/>
  <use href="#stick" transform="translate(800 0) scale(-1 1) rotate(-22 400 362)"/>

  <!-- Badge-Ringe -->
  <circle cx="400" cy="362" r="236" fill="none" stroke="#f2b632" stroke-width="6"/>
  <circle cx="400" cy="362" r="221" fill="none" stroke="#8fd3e8" stroke-width="3"/>

  <!-- Snowflake oben -->
  <g stroke="#8fd3e8" stroke-width="5" stroke-linecap="round" fill="none">
    <use href="#snow" transform="translate(400 78) scale(1.4)"/>
  </g>
  <circle cx="400" cy="78" r="5" fill="#f2b632"/>

  <!-- Eule -->
  <g>
    <!-- Ohrfetzchen -->
    <path d="M330 246 L322 150 L384 232 Z" fill="#1e2c49" stroke="#ffffff" stroke-width="6" stroke-linejoin="round"/>
    <path d="M470 246 L478 150 L416 232 Z" fill="#1e2c49" stroke="#ffffff" stroke-width="6" stroke-linejoin="round"/>
    <!-- Körper -->
    <ellipse cx="400" cy="392" rx="94" ry="122" fill="#1e2c49" stroke="#ffffff" stroke-width="7"/>
    <!-- Füße -->
    <path d="M362 506 l8 16 8 -16 Z" fill="#e8a020"/>
    <path d="M428 506 l8 16 8 -16 Z" fill="#e8a020"/>
    <!-- Flügel -->
    <path d="M330 350 C316 380 315 428 332 466 C345 450 347 398 342 360 Z" fill="#2a3b5c"/>
    <path d="M470 350 C484 380 485 428 468 466 C455 450 453 398 458 360 Z" fill="#2a3b5c"/>
    <!-- Bauch -->
    <ellipse cx="400" cy="452" rx="58" ry="54" fill="#9fd9ee"/>
    <g fill="none" stroke="#14213d" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
      <path d="M370 430 L400 444 L430 430"/>
      <path d="M366 458 L400 473 L434 458"/>
      <path d="M374 486 L400 499 L426 486"/>
    </g>
    <!-- Gesicht -->
    <path d="M400 248 C346 242 314 270 314 314 C314 356 352 376 400 376 C448 376 486 356 486 314 C486 270 454 242 400 248 Z" fill="#f7f0dd"/>
    <!-- Augen -->
    <circle cx="363" cy="314" r="27" fill="#f2b632" stroke="#14213d" stroke-width="3"/>
    <circle cx="437" cy="314" r="27" fill="#f2b632" stroke="#14213d" stroke-width="3"/>
    <circle cx="363" cy="314" r="12" fill="#14213d"/>
    <circle cx="437" cy="314" r="12" fill="#14213d"/>
    <circle cx="359" cy="309" r="4.5" fill="#ffffff"/>
    <circle cx="433" cy="309" r="4.5" fill="#ffffff"/>
    <!-- Schnabel -->
    <polygon points="400,338 382,364 418,364" fill="#e8a020"/>
    <line x1="400" y1="340" x2="400" y2="362" stroke="#c47a14" stroke-width="3" stroke-linecap="round"/>
  </g>

  <!-- Funken -->
  <use href="#spark" fill="#f2b632" transform="translate(283 262)"/>
  <use href="#spark" fill="#f2b632" transform="translate(517 262)"/>

  <!-- Banderole -->
  <path d="M168 612 L104 596 L122 638 L104 682 L168 668 Z" fill="#d99a1f"/>
  <path d="M632 612 L696 596 L678 638 L696 682 L632 668 Z" fill="#d99a1f"/>
  <rect x="158" y="598" width="484" height="82" rx="10" fill="#f2b632"/>
  <rect x="158" y="606" width="484" height="7" rx="3.5" fill="#ffe08a"/>
  <text x="403" y="656" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="32" font-weight="900" letter-spacing="4" fill="#14213d">OWAYO EULERS</text>

  <!-- Unterzeile -->
  <text x="404" y="728" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="19" font-weight="700" letter-spacing="7" fill="#14213d">ICE HOCKEY CLUB</text>
  <g stroke="#8fd3e8" stroke-width="4" stroke-linecap="round" fill="none">
    <use href="#snow" transform="translate(228 720)"/>
    <use href="#snow" transform="translate(572 720)"/>
  </g>
  <circle cx="228" cy="720" r="3.5" fill="#8fd3e8"/>
  <circle cx="572" cy="720" r="3.5" fill="#8fd3e8"/>
</svg>
```
