# qwen4-35b-a3b - logo-owayo-eulers (2026-12-09T21:53:13)

## Antwort (9916 Tokens, 58.538 s, Ende: stop)

### Denkphase

Create an SVG logo: an owl holding a hockey stick, team name "Owayo Eulers". Solid or no background. Make a decent vector design.

Let me design it: circular emblem with an owl's head/body, crossed hockey sticks behind, banner with the text "Owayo Eulers".

Build with paths. Reasonably detailed: owl body, ear tufts, eyes, beak, wings, hockey sticks crossed behind, banner ribbon with team name.

Let me write the SVG (viewBox 0 0 500 500). No background (transparent).

Elements:
- Two crossed hockey sticks behind the owl (rotated rectangles with blade curve).
- Owl: body oval, head, ear tufts, big eyes, beak, wing detail, chest feather pattern.
- Banner at the bottom with the text "Owayo Eulers".
- Maybe also an arched "EISHOCKEY" at the top? Keep it simple: a banner that says "Owayo Eulers".

Colors: deep navy, teal/orange accents.

Let me assemble the coordinates.

Sticks: Stick 1: shaft line from (150,80) to (330,330), rotated; simpler to use a group with rotate transform. Draw a vertical stick and then rotate it.

Stick shape: shaft rectangle width 14, length 260, blade at the bottom is a path curving to the left. Define a stick group at origin: shaft at x=-7..7, y=-130..110; blade path from (-7,110) curves down-left to (-70,130), then up... Actually the blade extends horizontally. Path: M -7,95 L -7,120 L -60,140 L -66,125 L -12,105 L -12,95 Z approximately. More simply: use a path with quadratic curve.

Use <g transform="translate(250,220) rotate(20)"> for stick 1, and rotate(-20) with a flipped blade for stick 2.

Owl in front, center around (250,230), body radius ~90.

Owl design:
- Body: oval cx=250 cy=250 rx=85 ry=100, dark navy #1b2a4a.
- Head merges with body (owl shape is like an inverted egg shape). Use path: wide head on top with ear tufts.
- Facial disc: two overlapping circles, bright color (#e8d5a3?). Eyes: large white circle with orange iris and black pupil.
- Beak: diamond/triangle, orange.
- Ear tufts: triangles on top.
- Wings: curved shapes on both sides.
- Chest: scalloped feather arcs.
- Feet might hold a stick.
- Stick held by wing: wing overlaps the stick.

Banner: ribbon path across the bottom at y≈390-430, "OWAYO EULERS" in bold. Use <text> with font-family sans-serif.

Maybe also an arc text at the top? Skip; include team name in the banner. Add a small "EST" circle? Keep it clean.

Let me write the coordinates carefully.

ViewBox 0 0 500 520.

Sticks behind: place at (250,240). Stick group: shaft rectangle x=-8 to 8, y=-190 to 60 (upward), with blade at the bottom. Blade: path from (-8,45) to blade. Let me define the blade:
M 8,50 (top of shaft bottom) ... actually simpler: path "M -8,-190 h16 v235 q0,12 12,16 l60,20 -6,17 -68,-22 q-14,-5 -14,-20 z" — this makes the blade angle down-right. Hmm, the blade should curve. Let me try:

Stick: <path d="M -8 -190 L 8 -190 L 8 40 Q 8 55 22 60 L 85 82 L 79 99 L 14 76 Q -8 68 -8 45 Z" /> This makes a shaft with the blade pointing down-right.

Stick 1: transform="translate(250 235) rotate(15)" blade bottom-right.
Stick 2: transform="translate(250 235) rotate(-15) scale(-1,1)" blade bottom-left. But scale(-1,1) combined with rotate is fine.

Tape on shaft: add a rectangle of tape at the top of the shaft: rectangle x=-8 y=-190 w=16 h=18, fill accent color.

The owl covers the center, sticks peek out at the top and bottom.

Owl body path (classic owl silhouette):
M 250 120 (top of head, between the tufts) ... including ear tufts:
Let me make the head/body a single shape:

d="M 250 118
C 300 118 340 145 352 190 (right side of head)
... ear tuft on upper right: actually tufts point up from the corners of the head.

Alternative simpler silhouette: use the path:
Left tuft: point at (185,95), curving down to head.

Let me define the owl outline (navy):
Start from left tuft tip:
M 178 90
Q 195 120 200 135 (curve down toward head)
A head arc? This is getting complex. Use a combination: a circle-ish head with triangle tufts overlaid at the same color, and the body oval overlaid — since they're the same color, overlaps are fine.

Shapes (fill #14243f navy):
1. Left ear tuft: polygon "160,80 205,150 145,155"
2. Right ear tuft: polygon "340,80 295,150 355,155"
3. Head+body: path M 250 105 C 330 105 370 170 370 250 C 370 340 320 395 250 395 C 180 395 130 340 130 250 C 130 170 170 105 250 105 Z — egg-shaped.

Face: two facial disc circles, bright color #f4e9d0? Use path: circle cx=215 cy=200 r=52 and cx=285 cy=200 r=52, fill #e9dcc0, then overlapping shapes... just draw two circles.

Eyes: circle cx=215/285 cy=200 r=30 fill #ffffff; iris r=16 fill #f5a623; pupil r=8 fill #111; small highlight.

Eyebrows: angry angled lines? Add dark angled rectangles above eyes for a fierce look: rotated paths.

Beak: polygon "250,215 268,245 250,285 232,245" fill #f5a623, with a darker outline.

Wings: darker navy paths on both sides:
Left wing: M 140 230 Q 120 300 150 370 Q 180 395 200 380 ... draw the shape: path "M 138 240 Q 125 320 165 385 Q 195 400 205 385 Q 170 330 168 250 Z" fill #0e1b31.

Chest feathers: arcs in a light pattern: three scallop rows under the beak, fill #e9dcc0 or lighter. Path with repeated arcs. Could also just use a simple chest oval with a scalloped top: path.

Simplification: chest patch: path M 200 300 Q 250 270 300 300 L 300 360 Q 250 395 200 360 Z fill lighter; add scallop lines (three arcs) stroked.

Feet/talons gripping a stick? Wing holds the stick. Add talons: small orange shapes on the lower part of the wing overlapping the stick.

Banner: bottom ribbon: path M 90 400 L 410 400 L 425 430 L 410 460 L 90 460 L 75 430 Z fill #b3122f? Use red #c8102e with white text. Actually a chevron ribbon: center rectangle with notched ends.

Ribbon: M 80 405 L 420 405 L 405 435 L 420 465 L 80 465 L 95 435 Z fill #c8102e stroke #0e1b31.

Text: <text x="250" y="443" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="bold" font-size="30" fill="#ffffff" letter-spacing="2">OWAYO EULERS</text>

Add a circular ring behind the owl? No background was requested — transparent. Maybe just a thin ring around the emblem. Keep the ring: circle cx=250 cy=235 r=... maybe skip; sticks + owl + banner is enough.

Add stick blade tape? Fine.

Talon shapes: small orange claws at (185,380) and (315,380)? Feet at the bottom of the body: two feet: groups of three small rounded rectangles, fill #f5a623, at the bottom (y≈390).

Add outline stroke: navy stroke around the owl? The owl is navy on a transparent background; add a white/cream outer glow? Could add a stroke #e9dcc0 width 4 around the body path. Let me add a subtle stroke.

Draw order: sticks (behind), owl body, wings, face, etc., ribbon at the bottom.

Also maybe a stick held diagonally across the owl? The crossed sticks behind are enough.

Let me finalize the numbers and make sure the text fits: font-size 30, 13 characters with spaces "OWAYO EULERS" ≈ width ~ 13*20=260 + spacing 24 = 284 < ribbon width 340 (center 80-420). OK.

Top: stick tips at y = 235-190=45 with rotation; after rotate(15) shift of the tip: point (0,-190) rotated 15° → (49, -183.5)+235 → (299,51)... fine within viewBox.

Left blade: stick 2 rotate(-15) scale(-1,1): point (85,99) → scale gives (-85,99) → rotate -15°: x' = -85*cos(-15) - 99*... rotation matrix rotate(-15): (x cosθ + y sinθ?) rotate(a): (x cos a − y sin a, x sin a + y cos a). a=-15: cos=0.966, sin=-0.259. (-85,99) → x' = -85*0.966 − 99*(−0.259)= −82.1+25.6= −56.5; y' = −85*(−0.259)+99*0.966= 22+95.6=117.6 → point (250−56.5, 235+117.6)=(193.5, 352.6). Hmm, the blade ends at y~353, above the ribbon at 405. Good, blade is partially hidden behind the body (body extends to 395). The blade is mostly hidden behind the owl body! Because the blade extends at x -7..85, which is near the center. The shaft extends up from -190; the visible top part sticks out above the head (head top ~105). The shaft at y -190..60 in local coords is mostly covered by the body (body covers 130-370). The blade at local y 40-99 → global 275-334, inside the body. So the sticks are only visible above the head and below the body... the blade is hidden.

Fix: make the sticks longer and angled more outward, so the blades come out on both sides below the owl, like crossed sticks behind. Rotate more: rotate(35) and rotate(-35)? Then the blades extend outward-downward. Compute stick 1 at rotate(35): blade tip (85,99) → x'=85*0.819−99*0.574=69.6−56.8=12.8; y'=85*0.574+99*0.819=48.8+81.1=129.9 → (262.8, 364.9). Still behind the body (body extends to 395 at center, but at x 262 the body edge is... body extends to y ~390 near x262). Hmm.

Better: lengthen the shaft and place the blade far out: make the blade long and stick at a steeper angle so the blades show on the sides outside the body silhouette. Or classic design: sticks cross behind forming an X, with blades near the bottom-left and bottom-right outside the body. The body width at y=330 is roughly? Body path: at y 330, x from ~150 to 350? Body: egg shape rx ~120 at center, narrowing at bottom. At y=330 the half-width is probably 85 → 165..335.

Blade tip needs to be at x<160 or >340, y ~300-380. From center (250,235): need a vector of length ~120 with dx ~ -110, dy ~ 90. Stick: blade extends from the bottom of the shaft. Let the shaft end at local y=120, and the blade extends another 80 outward in the direction.

Alternative simpler visual: draw the sticks as explicit paths behind, without a transform group. Stick 1: shaft from (150,70) to (330,340)? Let me draw the crossed sticks with an explicit thick line (stroke) and a blade path.

Use a line with stroke-width 14, stroke #5a3825 (wood brown) with a round cap, plus a blade path at the end.

Stick A: line from (170,60) to (335,330), blade at (335,330) extending to the right: path M 335 330 q 30 35 70 40 q -5 -30 -40 -55 z? Let me draw the blade: from the shaft end, the blade curves horizontally to the right along the ice: path d="M 328 322 C 355 355 390 370 425 368 C 420 340 395 318 352 305 Z" fill wood color.

Stick B mirrored: line from (330,60) to (165,330), blade on the left: d="M 172 322 C 145 355 110 370 75 368 C 80 340 105 318 148 305 Z".

Blade tips at x 425 and 75, y ~368 — outside the body (body half-width ~120 at y 330 → 130..370; blade tips at 75/425 are well outside). The blades overlap the sides of the body a bit, which is fine (the sticks are behind). 

Top of shafts at (170,60) and (330,60): visible above/beside the head (head spans ~170-330 at y105). The top of the shafts at y=60 is above the top of the head at 105 — visible. Good. Add tape wraps near the top: small rectangles along the line direction; simpler: draw short thick strokes in a different color over the top part: e.g. stroke from (170,60) to (185,85) with width 14, color #c8102e. Compute direction: Stick A direction (165,270), normalized ~(0.52,0.85). Top segment length 30: (170+15.7, 60+25.6)=(185.7,85.6). OK.

Blade tape: skip.

Now the owl covers the middle of the X — good.

Add a hockey puck? Maybe a puck under the owl? Could add a puck at the bottom center above the ribbon: oval at (250, 385)? The body covers down to 395. Puck in front at the bottom: oval cx250 cy 388 rx 45 ry 12 dark color with a brighter top... would clutter. Skip or add small. Add a small puck under the owl in front of the ribbon: ellipse cx=250 cy=392 rx=42 ry=13 fill #111, top ellipse cy 386 fill #222, text? Skip. Actually ribbon is at 405; puck at 392 overlaps with the bottom of the body. Might be fine but skip to keep clean.

Feet: owl feet gripping: two talon shapes at (215,395) and (285,395), orange, small: three toes each. Path like "M 205 385 q 5 18 12 18 q 4 0 5 -14 ..." simpler: three small ellipses. Use:
<g fill="#f5a623">
 <ellipse cx="208" cy="398" rx="7" ry="12"/>
 <ellipse cx="222" cy="402" rx="7" ry="13"/>
 <ellipse cx="236" cy="398" rx="7" ry="12"/>
</g> and mirror at 264,278,292. But the ribbon is at 405... feet at y ~398 overlap the top of the ribbon 405. Move ribbon down: ribbon y 410-470, expand viewBox height to 530. Feet end at 410. OK, ribbon at y 412: M 80 412 L 420 412 L 405 442 L 420 472 L 80 472 L 95 442 Z. Text at y 449? Center between 412 and 472 → 442; baseline ~452. font-size 28.

viewBox 0 0 500 500. Ribbon 412-472 fits.

Facial details: add a V-shaped cream patch between the eyes? Two cream circles r 52 at (213,205),(287,205), overlapping in the middle — the overlap forms a facial disc. Then eyes on top.

Angry eyebrows: dark rectangles: path above each eye: M 175 165 L 240 185 L 236 200 L 172 178 Z fill navy — angled downward toward the center for a fierce look. Right mirrored: M 325 165 L 260 185 L 264 200 L 328 178 Z.

Beak between the eyes: polygon 250,220 265,245 250,280 235,245 fill #f5a623 stroke #c07a10.

Wings: darker navy shape overlapping the sides of the body:
Left: path d="M 145 240 C 125 300 135 355 170 392 C 185 400 195 392 190 380 C 168 340 160 290 165 250 Z" fill #0c1830.
Right mirrored: d="M 355 240 C 375 300 365 355 330 392 C 315 400 305 392 310 380 C 332 340 340 290 335 250 Z".

Chest: lighter belly with scallops: path d="M 195 300 Q 250 275 305 300 Q 315 345 300 375 Q 250 398 200 375 Q 185 345 195 300 Z" fill #e9dcc0. Scallops: stroke arcs:
<path d="M 205 320 q 11 12 22 0 q 11 -12 23 0 q 11 12 22 0 q 11 -12 23 0" ...> use stroke #c9b78d fill none. Add 3 rows at y 320, 342, 362, x starting 205..~305.

Ear tufts: navy triangles matching the body: left polygon "150,75 215,140 150,160"? Body head top at 105; tufts from around (180,110) on the head edge going up. polygon points "155,70 210,135 158,165" fill navy — check the overlap with the head circle area (head spans 130-370, top 105). The left edge of the head at y 150 is around x ~135. The triangle at x 155-210 overlaps the head. Good. Right: "345,70 290,135 342,165".

Body outline stroke: stroke="#e9dcc0" stroke-width="0"? For visibility on white background, cream strokes on navy shapes look good. Add cream stroke width 3 to the body path and tufts? Tuft stroke would create a line at the overlap with the body. Instead, use a darker navy outer silhouette? Keep it simple: no stroke; navy on white is fine. But "kein Hintergrund" — background unknown. Add a subtle cream outline around the whole owl by drawing a slightly larger navy shape with cream stroke behind? Simplify: give the body path a stroke #e9dcc0 width 4, and the tufts also get a stroke but overlaps are hidden since the body is drawn after the tufts (does the body cover the lower stroke of the tufts? The body is drawn after the tufts, so the lower parts of the tufts are covered by the body, but the body's stroke crosses the tufts). Hmm. Alternative: put the tufts after the body so the tuft shapes overlap the body's stroke; then the tuft's own stroke shows the full triangle including the lower edge crossing the head. Slight artifact.

Easiest: combine tufts and body into a single path! Create a combined outline path.

Body with integrated tufts, single path:
Start from top-center of head (250,112), go left along the top of the head to the base of the left tuft (205,128), then up to the tuft tip (155,70), then down the left side to the lower-left of the tuft (168,160) — wait, tuft outline: from top of head going up-outward to the tuft tip, then back down-inward? Classic owl: tufts point up-outward; outline: head curve → tuft: line outward-upward to the tip, line downward-outward to the side of the head, then along the side of the body to the bottom, up the right side, mirror tuft, close.

Path:
M 250 112
C 220 112 195 118 178 132 (top-left of head to the base of the tuft)
L 150 68 (up to the left tuft tip)
L 140 150? Hmm, from the tip go down along the outside to the side of the head: L 138 158? The tuft is a spike: outer edge goes up to the tip, inner edge comes back down to the head: but then the outline goes along the side of the body. The side of the head near the tuft at x ~140. Let me do this: after the tip (150,68), L 165 170 (inner edge of the tuft down to the side of the head/body), then the body: C 128 210 128 300 160 360 C 185 395 215 402 250 402 C 285 402 315 395 340 360 C 372 300 372 210 335 170 L 350 68 L 322 132 C 305 118 280 112 250 112 Z.

Verify: from the base of the tuft (178,132) to the tip (150,68): fine. Tip to (165,170): inner edge; then the body curve on the left side: from (165,170) C 128 210 128 300 160 360 — bulges outward to the left (x~128), good. Bottom: C 185 395 215 402 250 402, then right side mirrored: C 285 402 315 395 340 360 ... wait, the ordering of the right side: from bottom center (250,402) → C 285 402 315 395 340 360 (up along the lower-right), then C 372 300 372 210 335 170 (side of the head), then L 350 68 (right tuft tip), L 322 132 (inner edge back), then C 305 118 280 112 250 112 Z.

Single path, can add cream stroke width 4.

Then draw the facial circles inside, eyes, etc.

Face circles: cx 215/285, cy 205, r 50, fill #e9dcc0. They extend x 165..335, within the body's width (~130-370 at y205? body half-width ~120 at center y ~250; at 205 slightly narrower but ok).

Beak polygon from (250,225) down to (250,285).

Eyebrows overlap the top of the facial circles.

Feet below body bottom 402? Body bottom is 402, ribbon at 412. Feet cy ~398 hidden. Move feet to overlap the body: draw feet after the body, at cy 400, ry 12 → extends to 412 touching the ribbon. Fine — looks like they're perched on the ribbon. Good.

Feet x positions: 205,220,235 and 265,280,295.

Talon grip: fine.

Text on ribbon: font-size 27, letter-spacing 1.5, fill white, stroke navy 0.75? Add a slight stroke #14243f for contrast? White text on a red ribbon is fine.

Also maybe an arc text "EIS • OWL • ICE" at the top? Add small stars? Add two small sticks/pucks? Keep it as is.

Add a subtle ring: maybe skip.

Let me write the final SVG.

Colors:
- Navy: #14243f
- Dark navy wings: #0b1730
- Cream: #ead9b0? Use #ecd9a8
- Orange: #f39c1f
- Red ribbon: #c8102e
- Wood stick: #7a4a21
- Tape red #c8102e

Stick A: line x1=170 y1=58 x2=333 y2=328 stroke #7a4a21 width 14 linecap round. Blade: path M 327 318 C 352 352 388 370 428 369 C 424 338 396 314 350 302 Z fill #7a4a21. Tape: line x1=170 y1=58 x2=184 y2=81 stroke #c8102e width 14.
Stick B mirrored: line x1=330 y1=58 x2=167 y2=328; blade M 173 318 C 148 352 112 370 72 369 C 76 338 104 314 150 302 Z; tape line 330,58→316,81.

Check that the blade endpoints are clear of the ribbon (ribbon starts at y412, blade max y 370 fine) and within viewBox (72>0, 428<500 ✓).

Wing path endpoints at (145,240)... within the body's range.

Chest scallop rows: row y=325: path M 200 325 q 12.5 14 25 0 t 25 0 t 25 0 t 25 0 — 't' reflects, creating alternating waves; better to repeat q 12.5 -14 25 0? For scallops (downward bumps): use "q 12 12 24 0" repeated: d="M 202 322 q 12 13 24 0 q 12 13 24 0 q 12 13 24 0 q 12 13 24 0" — width 96, x 202 to 298. Chest spans 195-305, OK. Rows at y 322, 344, 364? Chest bottom ~378. Stroke #c9b183 width 3 fill none. Maybe 2 rows is enough: y 322 and 346. Add a 3rd at 366.

Also a small tuft of feathers on the head between the eyes? Skip.

Eye highlights: small white circles.

I think that's good. Maybe also a title/desc.

Text: <text ... font-family="'Arial Black', Arial, sans-serif">. Fine.

Let me write the code.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">
  <title>Owayo Eulers – Eishockey-Teamlogo</title>

  <!-- ===== Hintergrund: transparent (kein Hintergrund) ===== -->

  <!-- ===== Kreuzende Eishockeyschläger (hinter der Eule) ===== -->
  <g>
    <!-- Schläger links-oben nach rechts-unten -->
    <line x1="170" y1="58" x2="333" y2="328" stroke="#7a4a21" stroke-width="14" stroke-linecap="round"/>
    <path d="M 327 318 C 352 352 388 370 428 369 C 424 338 396 314 350 302 Z" fill="#7a4a21"/>
    <line x1="170" y1="58" x2="184" y2="81" stroke="#c8102e" stroke-width="14" stroke-linecap="round"/>

    <!-- Schläger rechts-oben nach links-unten -->
    <line x1="330" y1="58" x2="167" y2="328" stroke="#7a4a21" stroke-width="14" stroke-linecap="round"/>
    <path d="M 173 318 C 148 352 112 370 72 369 C 76 338 104 314 150 302 Z" fill="#7a4a21"/>
    <line x1="330" y1="58" x2="316" y2="81" stroke="#c8102e" stroke-width="14" stroke-linecap="round"/>
  </g>

  <!-- ===== Eule: Körper mit Ohrenschopf (eine Form) ===== -->
  <path d="M 250 112
           C 220 112 195 118 178 132
           L 150 68
           L 165 170
           C 128 210 128 300 160 360
           C 185 395 215 402 250 402
           C 285 402 315 395 340 360
           C 372 300 372 210 335 170
           L 350 68
           L 322 132
           C 305 118 280 112 250 112 Z"
        fill="#14243f" stroke="#ecd9a8" stroke-width="4" stroke-linejoin="round"/>

  <!-- Flügel -->
  <path d="M 148 240 C 128 300 138 355 172 392 C 187 400 197 392 192 380
           C 170 340 162 290 167 250 Z" fill="#0b1730"/>
  <path d="M 352 240 C 372 300 362 355 328 392 C 313 400 303 392 308 380
           C 330 340 338 290 333 250 Z" fill="#0b1730"/>

  <!-- Bauch mit Federspiel -->
  <path d="M 195 300 Q 250 275 305 300 Q 315 345 300 375 Q 250 398 200 375 Q 185 345 195 300 Z"
        fill="#ecd9a8"/>
  <g fill="none" stroke="#c9b183" stroke-width="3" stroke-linecap="round">
    <path d="M 202 322 q 12 13 24 0 q 12 13 24 0 q 12 13 24 0 q 12 13 24 0"/>
    <path d="M 202 344 q 12 13 24 0 q 12 13 24 0 q 12 13 24 0 q 12 13 24 0"/>
    <path d="M 208 366 q 11 12 22 0 q 11 12 22 0 q 11 12 22 0 q 11 12 22 0"/>
  </g>

  <!-- Gesichtsscheiben -->
  <circle cx="215" cy="205" r="50" fill="#ecd9a8"/>
  <circle cx="285" cy="205" r="50" fill="#ecd9a8"/>

  <!-- Augen -->
  <circle cx="215" cy="205" r="29" fill="#ffffff"/>
  <circle cx="285" cy="205" r="29" fill="#ffffff"/>
  <circle cx="215" cy="205" r="15" fill="#f39c1f"/>
  <circle cx="285" cy="205" r="15" fill="#f39c1f"/>
  <circle cx="215" cy="205" r="7.5" fill="#111111"/>
  <circle cx="285" cy="205" r="7.5" fill="#111111"/>
  <circle cx="220" cy="199" r="3.5" fill="#ffffff"/>
  <circle cx="290" cy="199" r="3.5" fill="#ffffff"/>

  <!-- wütende Augenbrauen -->
  <path d="M 172 163 L 240 184 L 236 200 L 168 178 Z" fill="#14243f"/>
  <path d="M 328 163 L 260 184 L 264 200 L 332 178 Z" fill="#14243f"/>

  <!-- Schnabel -->
  <polygon points="250,222 266,246 250,284 234,246" fill="#f39c1f" stroke="#b8770f" stroke-width="2" stroke-linejoin="round"/>

  <!-- Füße / Krallen -->
  <g fill="#f39c1f" stroke="#b8770f" stroke-width="1.5">
    <ellipse cx="205" cy="399" rx="7" ry="12"/>
    <ellipse cx="220" cy="403" rx="7" ry="13"/>
    <ellipse cx="235" cy="399" rx="7" ry="12"/>
    <ellipse cx="265" cy="399" rx="7" ry="12"/>
    <ellipse cx="280" cy="403" rx="7" ry="13"/>
    <ellipse cx="295" cy="399" rx="7" ry="12"/>
  </g>

  <!-- ===== Banner mit Teamname ===== -->
  <path d="M 80 412 L 420 412 L 405 442 L 420 472 L 80 472 L 95 442 Z"
        fill="#c8102e" stroke="#14243f" stroke-width="3" stroke-linejoin="round"/>
  <text x="250" y="451" text-anchor="middle"
        font-family="'Arial Black', Arial, Helvetica, sans-serif"
        font-weight="900" font-size="27" letter-spacing="1.5" fill="#ffffff">OWAYO EULERS</text>
</svg>
```
