# qwen4-35b-a3b-dflash - logo-owayo-eulers (2026-12-09T22:08:43)

## Antwort (42140 Tokens, 146.218 s, Ende: stop)

### Denkphase

The user wants an SVG logo for an ice hockey team called "Owayo Eulers" (the Eule/owl and hockey stick). No background, or a monochromatic background. Answer with exactly one complete SVG document inside a code block.

Let's design: an owl holding a hockey stick, hockey puck, team name "Owayo Eulers" placed as a banner or text below. Use vector shapes.

Let me make a reasonably nice SVG: a shield/circular badge? They said no background preferred. So just the owl + stick + text, transparent.

Draw the owl: body ellipse, head circle, ear tufts, big eyes (circles with pupils), beak triangle, wings, feet/talons gripping a hockey stick, hockey stick diagonal, puck. Text "OWAYO EULERS" in an arc or below.

Colors: dark navy, teal, white, orange beak.

Let me make coordinates in a 512x512 viewBox.

Owl centered around (256, 220). Hockey stick crossing diagonally behind/below. Puck near stick blade.

Let me plan:

- Hockey stick: shaft from (150, 90) to (360, 330)? Actually stick held diagonally. Let's have the stick going from top-left down to bottom-right, with blade at bottom-left. Classic: shaft from top-right (390,120) to bottom (200, 400), then blade curving to left (120, 410).

Simpler: draw stick as a rotated rounded rectangle via path, plus blade shape.

Owl body: ellipse cx=256 cy=250 rx=95 ry=110. Head merges — make a single owl shape: head circle cx=256 cy=170 r=85, body ellipse below. Use a path for a combined body shape: like a rounded pear.

Let me use a path for the owl body:

M 256 60 (top of head)... Let's just do shapes layered:
1. Ear tufts: two triangles at top.
2. Head: circle cx 256 cy 175 r 88.
3. Body: path from head down—ellipse cx 256 cy 285 rx 100 ry 105, overlapping.

Combine head+body same fill so seam invisible.

Facial disc: heart-ish shape lighter color: two overlapping circles or a path.

Eyes: white circles r=34 at (218,170) and (294,170), iris teal r=24, pupil dark r=12, highlight white r=6.

Beak: triangle/diamond at (256, 195) orange.

Wings: two shapes on sides, darker.

Belly: lighter ellipse with chevron pattern maybe simple.

Feet: talons on stick.

Stick: shaft dark with tape at top. Blade.

Puck: black ellipse at bottom near blade.

Text: "OWAYO" arched above? Or below: "OWAYO EULERS" in bold letters, maybe two-tone. Since no background, text at bottom in dark navy. Could put "OWAYO" above and "EULERS" below in an arc. Let's do arched text top "OWAYO" and arched bottom "EULERS"? That may complicate. Simpler: "OWAYO" arched on top, "EULERS" straight below? Hmm.

Let's do: arched text "OWAYO" above owl using textPath along an arc path, and "EULERS" straight below. Actually a common badge: team name arched on top, something at bottom. Let me put "OWAYO" top arc and "EULERS" bottom arc (reversed). Using textPath with a path defined; need to define paths inside <defs>.

Arc top: path from (60, 300) to (452, 300) curving up: M 70 290 A 200 200 0 0 1 442 290 — need center; let's compute: circle center (256, 330) radius 230: top arc. Points on circle at angle... A path "M 40 330 A 216 216 0 0 1 472 330" would be a semicircle from left to right passing over the top at y=114. That's too high maybe. Let's do a shallower arc: use path "M 46 250 A 260 260 0 0 1 466 250"? Chord length 420, radius 260 → sagitta = 260 - sqrt(260² -210²) = 260 - sqrt(67600-44100)= 260 - sqrt(23500)=260-153.3=106.7. Peak at y = 250-106.7 = 143. Hmm text along that arc peaks at 143, owl head top around y=60 (with tufts). Overlap. Let me scale owl smaller.

Maybe simpler and safer: put the name in a straight line below the emblem, in a strong condensed style using text with letter-spacing. Font family generic: 'Arial Black', Arial, sans-serif — allowed (no external resources; system fonts fine). Use bold text with stroke maybe.

I'll do: "OWAYO" big at bottom (y=455) in navy, and "EULERS" below smaller in teal with letterspacing. Or single line "OWAYO EULERS". Two lines looks more logo-ish.

Layout 512x512:
- Owl+stick emblem occupies y 40–360.
- Text: "OWAYO" at y=430 font-size 56 bold; "EULERS" at y=480 font-size 40 letter-spacing 8 teal.

Hmm, "Owayo Eulers" — Eulers means owls (Eulen, playful spelling). Maybe put "EULERS" first? Team name "Owayo Eulers". I'll do "OWAYO" larger top? Let's keep: line1 "OWAYO", line2 "EULERS".

Now the stick and owl: owl holding stick with wing/talon. Let me draw stick behind owl, blade at bottom-right pointing to puck.

Stick geometry: shaft from (350, 70) top-right down-left to (250, 300)? Typical held stick: shaft diagonal, blade at bottom. Let's do shaft as a thick line from (368, 95) to (238, 330), width 16, rounded. Blade: path from (238,330) going left: curve to (150, 355) then hook. Let's define blade:

M 250 315 L 262 340 L 175 385 Q 150 396 132 380 L 128 366 ... hmm complex. Let's simplify: blade as a rounded quadrilateral:

Points: top-left of blade near shaft bottom: (255, 318); the blade extends down-left. Actually a hockey stick blade is roughly perpendicular-ish to the shaft lying on ice. Since this is an emblem, let's have the blade at bottom horizontal-ish:

Shaft: from (380, 80) to (250, 320) — direction down-left.
Blade: from (250,320) continue to lower-left ending with a curl. Path:
M 268 306
L 300 356  (hmm)

Alternative approach: draw stick as one path outline with fill. Let's define shaft as a rotated rect using transform: <g transform="rotate(...)">. Easier: define a vertical rect and rotate it.

Stick shaft: <rect x="-9" y="0" width="18" height="270" rx="8" transform="translate(368 82) rotate(30)"/> — rotate 30° clockwise from vertical means direction: down and to the... rotate(30) rotates coordinate; a vertical rect going down will tilt so its bottom moves toward... rotate positive = clockwise in SVG (y down). A point (0,270) rotated 30° cw: x' = 0*cos30 - 270*sin30 = -135, y' = 0*sin30 + 270*cos30 = 233.8. So bottom goes left-down. Good: from (368,82) to (233, 316).

Then blade attached at bottom: after rotation the local bottom is at (233,316). Blade: draw in same rotated group? A blade perpendicular: at local coordinates, blade extends in local +x direction from y=270. Let's just draw blade separately in global coords.

Blade global: from point (233,316) go left-down slightly, ending at about (120, 352), with thickness ~26, and rounded/curled tip.

Blade path (fill):
M 250 300   (upper right, near shaft)
L 268 322   
C 250 340, 200 360, 150 372
C 130 377, 112 372, 108 358
C 105 346, 118 338, 138 334
C 180 326, 220 312, 250 300 Z

Hmm that's messy but could look okay as a blade shape. Let me instead make a cleaner blade: a rounded thick stroke path using stroke:

<path d="M 240 322 C 210 344 170 362 130 368" stroke="#..." stroke-width="26" stroke-linecap="round" fill="none"/>

That gives a nice simple blade. And add a lighter "tape" band on the shaft top.

Puck: at (110, 400)? Actually blade tip near (130,368); put puck at (95, 380) — but might collide with text. Let's place puck under blade: ellipse at (120, 392) rx 34 ry 12, dark, with top ellipse lighter. Hmm text "OWAYO" at y=430 top of glyphs ~ y=390. Conflict. Let me shift emblem up: stick/puck around y 340, text starting y 420.

Let me reconsider full layout:
- viewBox 0 0 512 512.
- Owl center x=256.
- Owl head circle: cx 250, cy 170, r 82.
- Ear tufts: triangles at (185,105) and (315,105) going up to (170,60) and (330,60).
- Body: path/ellipse cx 256 cy 250 rx 92 ry 100 — merged with head.
- Feet at y ~ 340-360.
- Stick shaft from (372, 60) to (240, 300); blade at (240,300) curving to (110, 348).
- Puck at (95, 368) small.
- Text baseline: OWAYO at y=420 (font-size 58), EULERS at y=470 (font-size 38).

Hmm, but wings should hold the stick. Let's put a wing over the shaft: wing on right side reaching toward stick around (300, 250).

Simplify: owl body with two wings; right wing crosses in front of the stick shaft, giving impression of holding it. Draw stick behind owl body, then wing on top of stick.

Order: stick (behind) → owl body → wings (front, right wing over stick) → talons gripping shaft? Talons on top of shaft at the point where wing meets.

Let me now write the SVG carefully.

Colors:
- Navy: #0B2545 (dark blue)
- Deeper navy: #071A33
- Teal/ice: #21C4C4 or #35C6E0
- Light: #E8F4F8
- Orange: #F2A33C / #E88B2E
- White: #FFFFFF

Design: owl body navy, belly light, facial disc light, eyes teal iris, beak orange, wings darker navy with teal edge, stick shaft dark navy with white/teal tape, blade navy with teal, puck navy/black.

Let me write:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-labelledby="title desc">
<title id="title">Owayo Eulers</title>
<desc id="desc">Eishockey-Logo: Eule mit Eishockeyschläger</desc>
...
```

Body composition:

Ear tufts (behind head): 
left: M 190 120 L 168 52 L 232 96 Z
right: M 322 120 L 344 52 L 280 96 Z
Fill navy darker #071A33.

Head: circle cx=256 cy=168 r=84 fill #0B2545.
Body: path — let's use ellipse cx 256 cy 262 rx 96 ry 104? That would go to y=366. Then feet below. Maybe body ellipse cy=255, ry=100 → bottom 355. Feet at 350-375. Hmm, then blade/puck at y ~ 340 would overlap feet. Let's make the stick lower and blade further left-down, with puck at (95, 355).

Actually maybe simplify: no feet visible; owl sits with talons on the stick? A common mascot: owl perched holding stick with wing/talon. Let's have talons gripping the shaft where the shaft passes in front of the body at lower area? Let's do: shaft passes diagonally in front of the owl's belly from upper-right to lower-left, and a wing/talon grips it at around (270, 250).

Hmm — better composition: stick behind the owl, owl in front, blade sticking out to the lower left, shaft sticking out upper right. Talons: two small claws visible at bottom of body gripping nothing... Instead, let the shaft pass in FRONT of the owl at the belly and add a talon over it. Let's do:

1. Stick shaft (drawn after body, in front) from (372,55) to (238, 300).
2. Blade continues.
3. Talon: small claw shapes drawn over the shaft at (300, 210)-ish? The shaft at parameter: from (372,55) direction (-134,245) normalized. At t=0.6: (372-80, 55+147) = (292, 202). A talon gripping there overlaps the belly region (body spans x 160-352, y 155-355). (292,202) is within body — good, right wing area. So draw a wing/talon over shaft at that point.

Actually let's put the shaft lower so it crosses the lower belly: from (360,120) to (230, 330)? Then top of shaft at y=120 is beside the head (head right edge x=340 at cy=168). Shaft at (360,120) is outside head. Fine — stick behind/beside head going up-right.

Let's define shaft: rect rotated. Use path with stroke:
<line x1="366" y1="72" x2="236" y2="326" stroke width 20 linecap round /> plus tape band near top.

Blade: <path d="M 240 318 C 214 344 176 362 132 368" stroke-width 28 linecap round> — but the junction: shaft bottom at (236,326), blade start (240,318) — ok, overlap.

Hmm, blade should connect smoothly. Let me make one continuous path for the whole stick with stroke:
d = "M 372 66 L 244 322 C 220 356 180 372 130 374"
stroke #0B2545, width 22, linecap round, linejoin round, fill none.

Wait blade should be thicker/flatter than shaft. Use two paths: shaft (width 20) and blade (width 30) with slightly different color? Keep same dark navy, and add a teal accent stripe on shaft.

Blade tip near (130,374). Puck: place at (96, 396)? That's near text. Let's place puck at bottom-left around (100, 386) — text "OWAYO" baseline 420, cap height for 58px font ~ 42 → top at 378. Collision. 

Option: Move text to be smaller and lower, or place puck to the left of blade tip higher up: puck at (85, 340) floating? Pucks sit on ice; in a logo, a puck next to blade is nice. Let's place puck just right of blade tip slightly under: (108, 384)? Still conflicts.

Alternative: Put the name above and below the emblem in arcs? Or place text at bottom and skip the puck (not required — only owl and stick required). Requirement: owl and hockey stick. A puck is optional. I could include a small puck tucked at left of the blade at (100, 352) with rx 26 ry 9 — top of glyphs... Let me set text lower: OWAYO baseline y=442, EULERS baseline y=486, with viewBox height 512. Font size 54 → top of caps ≈ 442-39=403. Puck at (100, 355) ry 10 → bottom 368. OK, gap of 35px. 

But then the emblem: blade at y up to 374 (with stroke width 30 → bottom edge 389). Hmm blade bottom edge ~389 vs text top 403 — tight but okay-ish. Let's raise the stick: shaft from (376,58) to (250,300), blade from (252,296) curving to (120, 336) with width 28 → bottom edge ~350. Puck at (95, 340) rx 26 ry 9 → spans y 331-349, x 69-121. Blade tip at (120,336). Nice, puck next to blade tip. Good.

Now the shaft top at (376,58): near top-right corner, fine. Add tape near top: a few teal bands. Actually tape is usually at blade. Let's add tape at blade: draw teal bands along blade? Simpler: draw the blade in a lighter color? Let's make shaft navy with a teal stripe along its length (inner line width 6, teal), and blade navy with white tape wraps (2-3 short lines). Nice detail.

Now owl details:

Head circle cx 256 cy 168 r 84 → spans y 84–252, x 172–340.
Body: let's use a path that flares from the head into a rounded body:
M 256 84 (top) ... too complex. Use ellipse: cx 256, cy 268, rx 98, ry 102 → spans y 166–370, x 158–354. Head bottom 252 overlaps body top 166. Combined silhouette: nice pear/egg shape. Bottom at y=370 — that's below the blade region... blade is at left, from (252,296) to (120,336); body bottom at 370 near x=256. Feet/talons at bottom y ~360-385. Text top at 403. Fine.

Hmm, but is the body too big relative? Let's shrink slightly: body ellipse cx 256 cy 262 rx 94 ry 96 → y 166–358, x 162–350.

Feet: two talon shapes at (222, 355) and (290, 355) pointing down, orange, each with 3 toes. Draw as small paths. Maybe better: owl perched on nothing → feet gripping a small ice line? Let's give talons holding a puck? Or just standing on talons over a subtle ice line? Since no background, floating feet is okay-ish but looks odd. Alternative: owl's talons grip the hockey stick shaft — that's the classic. Let's do that: the shaft crosses in front of the body diagonally, and talons grip it.

Rework: shaft from upper right (392, 96) down to lower left through body: passes through belly around (280, 250)? Let's compute a line from (392, 80) to (150, 350): direction (-242, 270). At y=260: t = (260-80)/270 = 0.667 → x = 392 - 161 = 231. So point (231,260) — center-left of belly. Then blade would extend left-down beyond (150,350)... blade from (150,350) to (60, 380)? Getting wide. Hmm.

Alternatively the classic mascot: owl holding stick in front, one wing raised holding the shaft, stick behind the owl with blade at bottom. I think simplest attractive: stick diagonal in front, with a talon gripping.

Let me choose: shaft line from (398, 74) to (176, 344) — then blade continues from (176,344) leftwards-up? Blade typically extends horizontally. Let's make the blade from (176,344) curving to (76, 372)? Puck then at (48, 380)? Too close to edge.

Simplify: I'll go with stick behind the owl, blade lower-left, no puck (or puck optional at left). And add a talon gripping the shaft where it emerges in front? If stick is behind, talon can't grip it... but visually we can draw the shaft passing behind the body and a talon at the visible part lower right, near the body edge, gripping it. Hmm.

Cleanest: Stick in FRONT of the lower belly, talon gripping at crossing point. Let's finalize:

Shaft: from (400, 70) to (196, 356)? slope: dx=-204, dy=286. Blade from (196,356) to left: curve to (110, 380) then tip curving up? Actually blade of hockey stick lies along ice; in a tilted emblem it's fine for blade to be roughly horizontal: from (196,356) go left and slightly down: "C 170 372, 130 382, 96 380". Width 28 → bottom edge ~394. Text top at 403 — tight. Let's reduce: blade to (100, 366): path "M 200 348 C 176 366 142 376 108 374". Bottom edge ~388. Text top 403. OK.

And the shaft crosses the belly around: line from (400,70) to (200,348): at y=250: t=(250-70)/278=0.647 → x=400-200*0.647=270.6. So (271,250) — right-center of belly. Talon grips there. Good, right wing region.

Actually, to make it read well, maybe put the wing (right wing) over the shaft near (280,240) and a small talon at (275, 255).

Let me reconsider a simpler, cleaner design to reduce risk: The owl holds the stick with its right wing; the stick goes from lower-left to upper-right behind the owl's head, blade near bottom left, and the owl's left wing rests on top of the shaft. I'll just draw:

Order:
1. Ear tufts (dark)
2. Head circle + body ellipse (navy) 
3. Belly (light) ellipse
4. Facial disc (light) - heart shape
5. Eyes
6. Beak
7. Wings (left wing on body side, right wing... )
8. Stick shaft (in front of body? ) 

Let's put the stick in front of everything except the gripping talon and wing tip. Hmm, the shaft crossing over the belly would cover the belly pattern; that's normal in mascots.

Decision: Draw stick AFTER body/wings but BEFORE the talon & beak/eyes (eyes are up top, unaffected).

Shaft: rotated rect using a group transform for precision:
<g transform="translate(400 70) rotate(-35.5)">? Let's compute angle: direction (-200, 278) → the angle from vertical: atan(200/278)=35.7°, and it tilts to the left going down → that's a rotation of -35.7°? Let's check: rotate(θ) maps (0,L) to (-L sinθ, L cosθ). We want (-L sinθ, L cosθ) ∝ (-200, 278): sinθ = 200/L, cosθ = 278/L, L=342.5 → θ = 35.7°. So rotate(35.7) with translate(400,70) and rect from (−w/2, 0) to (w/2, 342). Good, matches earlier calc (positive rotate goes down-left, as computed earlier: yes (0,270) rotated 30 → (-135, 234), down-left. ✓).

So: <g transform="translate(400 70) rotate(35.7)"><rect x="-11" y="0" width="22" height="345" rx="10" fill="#0B2545"/></g> plus a teal stripe rect x=-3.5 width 7 height 300 fill teal? And tape bands near blade.

Simpler: just use a <path> stroke line for shaft: <path d="M 400 70 L 200 348" stroke="#0B2545" stroke-width="22" stroke-linecap="round" fill="none"/>. Then a teal accent line inside: same path with stroke-width 6, stroke #35C6E0, but shorter (from top). Actually accent along entire shaft length looks like a stripe—fine.

Tape on shaft near top (grip tape): draw 3 short perpendicular lines. Perpendicular direction to shaft: shaft direction (-200,278)/342 = (-0.584, 0.812). Perp = (0.812, 0.584). Tape lines at points along the shaft near top: P(t) = (400 - 200t, 70 + 278t). t=0.08: (384, 92); t=0.16: (368, 114); t=0.24: (352, 137). Each tape line: from P - perp*11 to P + perp*11 → e.g., (384 - 8.9, 92 - 6.4) to (384+8.9, 92+6.4) → (375,86) to (393,98). Use stroke white/light width 6.

Hmm, maybe tape at the blade instead (blade tape) — typical goalie/stick. Let's add white tape wraps on the blade: along blade path draw short light lines. Could be fiddly. I'll add 3 tape bands on the upper shaft (grip) — easier and looks good.

Blade: <path d="M 206 340 C 186 362 152 376 112 374" stroke="#0B2545" stroke-width="30" stroke-linecap="round" fill="none"/>. Hmm the shaft ends at (200,348); blade start (206,340) with width 30 covers the junction. Good.

Puck: near (78, 388)? Blade tip at (112,374) with round cap radius 15 → extends to about x=97, y=376. Puck at (70, 392): ellipse rx 26 ry 9 → x 44–96, y 383–401. Text top ~403. Tight. Maybe skip the puck, or place the puck above-left of blade tip: at (86, 348) floating — like the owl about to slap it. Floating puck in a logo without ice looks weird, but as an element it's okay if positioned as if on the blade. Alternatively, the puck sits on the blade — place puck centered on the blade curve? Actually let's place the puck so the blade is behind it and it looks like the blade is pushing the puck: puck at (96, 360) rx 24 ry 10, drawn over the blade tip region. Blade tip center (112,374). Puck center (92, 366) would overlap the blade cap. Hmm.

Let's just include a puck at lower-left at (78, 386) and move the text down / make the emblem slightly smaller. Actually I could reduce the whole emblem scale using a group transform scale(0.94) around center... Let me instead adjust: text lines at y=452 (OWAYO, 52px) and y=496 (EULERS, 32px). viewBox 512 → EULERS baseline 496 with descender... fine (E, L, R, S no descenders). OWAYO caps top = 452 - 37 = 415. Puck bottom 395. Gap 20. Acceptable.

Hmm, but bottom margin: EULERS baseline 496, only 16px from bottom edge. Let's tighten emblem upward and text: OWAYO baseline 438 (size 54, cap top ~400), EULERS baseline 480 (size 30, letterspacing 10). Bottom margin 32. Then puck bottom must be < 395. Puck at (78,380) ry 9 → bottom 389. OK.

Let's also consider adding a subtle "ice" swoosh under the blade — a teal curved stroke suggesting speed. Could be nice: a light teal swoosh arc under the emblem from left to right. Maybe skip to keep clean. Actually a small teal arc under the blade adds motion. I'll add two short teal speed lines near the blade/puck.

Now owl facial features:

Facial disc: heart-shaped owl face. Let's do: a light shape covering the face: path
M 256 118 
C 300 118, 330 145, 330 178
C 330 212, 296 236, 256 236
C 216 236, 182 212, 182 178
C 182 145, 212 118, 256 118 Z
That's basically an ellipse-ish. Better: two overlapping circles for owl facial disc look: circle (222,175) r 46 and circle (290,175) r 46 filled light, plus a middle bridge. With same fill, union looks like a peanut/heart. Add a downward point? Let's do a path:

M 256 128
C 286 128 318 140 326 168
C 334 196 316 226 288 236
C 272 242 262 246 256 252
C 250 246 240 242 224 236
C 196 226 178 196 186 168
C 194 140 226 128 256 128 Z

That gives a heart-ish face with a slight point at bottom center. Good enough. Fill #E8F4F8.

Eyes: centers (222, 176) and (290, 176). White circles r=32? Face width from 186 to 326 = 140; two eyes r 30 at x 222 and 290 → spans 192–320. Good.
- Outer white circle r=30 fill #FFFFFF with navy stroke 3.
- Iris: circle r=19 fill teal #2FB8C6 or gradient. Let's use solid #1BA9B5 with a darker ring.
- Pupil r=10 fill #071A33.
- Highlight: circle r=5 at (-8,-8) offset white.

Also add eyelid/brow: navy arcs above eyes for a determined look: path arcs above each eye, thicker on inner sides → angry/determined mascot look. E.g., left brow: M 190 150 Q 222 138 254 156 stroke navy width 9 — but that crosses the face center. Let's do brows as filled triangles/paths above each eye:
Left brow: M 190 152 L 250 168 L 250 148 L 192 132 Z? Getting complicated. Simpler: draw two navy shapes overlapping the top of the eye circles:
<path d="M 192 158 Q 222 140 252 158 L 252 146 Q 222 128 192 146 Z"/> — hmm.

Maybe simpler: give the eyes a slightly angled top by drawing navy "eyelid" shapes as circles clipped... Let's just skip heavy brows, but add a thin navy ring stroke on eyes plus small angry brow lines:
Left brow: <path d="M 188 154 Q 216 136 250 150" stroke="#071A33" stroke-width="8" fill="none" stroke-linecap="round"/>
Right brow: <path d="M 324 154 Q 296 136 262 150" .../>
These slant downward toward the center? For determined/angry: inner ends lower. Left brow from outer (188,154) to inner (250,150) with control (216,136) — arch upward. For angry look, the inner end should be lower than outer: left brow: M 186 142 Q 218 138 252 158 → outer higher... let's do left brow: outer (186,140) → inner (252,158), so it slopes down to the right (toward center) = angry left eye. Right brow mirrored: outer (326,140) → inner (260,158). But then both brows meet in the middle at y=158, forming a "V" — that's the classic angry brow. But it would cover the top of the eyes (eyes top at y=146). The brows at y ~140-158 would overlap the eye circles' upper part. That's fine if drawn after eyes — gives angry squint. Let's make brows a bit higher: left brow M 184 132 Q 220 132 254 154; right M 328 132 Q 292 132 258 154. Hmm the V vertex at (256,154) is right at the beak top area. Beak at y 190ish. Fine.

Actually the facial disc top is at y=128, so brows at y 132-154 are inside the disc. Good.

Beak: orange diamond/kite: 
M 256 186 L 276 210 L 256 244 L 236 210 Z — a kite shape. Or a triangle pointing down: M 238 196 L 274 196 L 256 236 Z with rounded. Let's do: <path d="M 256 190 L 278 212 L 256 248 L 234 212 Z" fill="#F2A33C"/> plus a darker lower part? Simple two-tone: upper kite lighter orange, lower darker. Let's do:
<path d="M 234 206 L 256 190 L 278 206 L 256 246 Z" fill="#F0A238"/>
<path d="M 240 214 L 256 246 L 272 214 Z" fill="#D8811F"/> maybe not needed. Keep single with a subtle darker line.

Belly: light ellipse cx 256 cy 288 rx 62 ry 68 fill #E8F4F8, plus chevron scallops in teal (a few arcs) for feather pattern. Chevrons: paths like M 210 260 Q 256 280 302 260 stroke teal width 5 fill none — a few of these descending. But the stick crosses the belly diagonally... the stick drawn after belly will cover parts. OK.

Let's limit to 3 chevron rows.

Wings: 
Left wing: <path d="M 168 214 C 150 250 150 300 172 344 C 186 330 196 300 196 268 C 196 240 186 222 168 214 Z" fill="#071A33"/> Something along the left body edge. Body ellipse spans x 162–350 at y=262. Left wing should hug the left edge: from (176, 210) down to (180, 350).

Let me define left wing path:
M 178 206
C 156 246 152 300 172 348
C 188 340 200 316 204 286
C 208 254 200 222 178 206 Z

Right wing (holding stick): from (334, 206) down to (330, 300) and the tip crossing toward the stick:
M 334 206
C 356 244 358 292 336 330
C 322 318 312 292 310 262
C 308 234 316 214 334 206 Z

Then the talon gripping the shaft: draw after the stick. Shaft passes at (271,250)-ish. The right wing inner edge is around x=310-336. The shaft at y=250 is x=271, which is inside the belly region (belly spans x 194–318 at cy 288... at y=250 the belly ellipse: (y-288)/68 = -0.559 → x offset = 62*sqrt(1-0.312)=62*0.829=51.4 → x from 205 to 307). So shaft at (271,250) crosses the belly right portion, near the wing's inner edge (310). Hmm, the shaft at y=210: t=(210-70)/278=0.5036 → x=400-200*0.5036=299. At y=290: t=0.791→ x=242. So the shaft goes from (299,210) to (242,290) — crossing the belly diagonally. The right wing occupies x 308-358, so the shaft is just inside the wing at the top. A talon over the shaft at around (295, 225)? Let's put the talon at the point where the shaft exits near the wing: at (296, 222) draw a talon/claw shape gripping the shaft — orange claws wrapping over the shaft.

Simpler and cleaner: Have the wing tip wrap around the shaft. Draw the right wing so it extends toward the shaft and ends in a "hand" that overlaps the shaft, then draw 2-3 claw lines on the shaft.

Let me define the right wing to reach the shaft:
M 336 208 C 358 244 356 288 334 322 C 320 312 308 288 302 258 C 296 232 310 206 336 208 Z — inner edge near x=302-310.

Shaft at y=258: x = 400-200*((258-70)/278)=400-200*0.676=264.8. Distance from wing inner edge (305) to shaft (265) = 40px gap. To connect, extend the wing toward the shaft: add a "forearm" from wing to shaft point (270,245). Or simply move the shaft so it passes closer/through the wing. Let's shift the shaft line: from (410, 66) to (210, 350)? At y=250: t=(250-66)/284=0.648 → x=410-200*0.648=280. Still not at 305.

Alternatively, make the shaft more vertical: from (350,60) to (230, 360): direction (-120,300). At y=250: t=0.633 → x=350-76=274. Hmm.

Easier: draw a talon explicitly at the shaft, connected to the wing by drawing the wing to reach down-left to the shaft. Let me just draw a gripping talon (orange, three claws) on the shaft at (272, 252) with a small dark "arm" connecting to the body — visually it will read as the owl's foot/talon gripping the stick. Actually owls grip with feet; a talon on the shaft coming from the belly bottom looks natural: foot at (270,250) is mid-belly though. 

New approach — much simpler and clean: The stick is held diagonally BEHIND the owl, and in front of the body, a WING overlaps the shaft near the middle-right, so it looks like the wing holds it. To achieve overlap, position the shaft to pass behind the wing's inner region: shaft from (392, 78) to (176, 356) → direction (-216, 278). At y=260: t=0.655 → x=392-141=251. Hmm, still left of the wing inner edge.

The issue: the shaft passes near the center, wing inner edge at ~305. So make the shaft pass through x≈315 at the wing's height. Shaft line: choose points (420, 60) and (250, 380): direction (-170, 320). At y=250: t=(190)/320=0.594 → x=420-101=319. ✓. At y=290: t=0.719 → x=420-122=298. So the shaft goes from (420,60) top-right (a bit near the edge) to (250,380) bottom, then blade continues left from (250,380)... but 380 is close to the text.

Alternatively keep the shaft more to the right and shorter at the bottom: shaft from (415, 70) to (275, 355), then blade from (275,355) leftward to (150, 385)? Blade lower area again.

Hmm. Let me reconsider the layout entirely: maybe make the emblem smaller/higher and dedicate more space to text, or place the text in an arc so bottom space is used differently.

Alternative layout: owl in center, stick diagonal behind forming an X-ish cross, name in a straight line at bottom. Let me reduce the owl size: head r=70, body ellipse rx 80 ry 82, centered (256, 240). Emblem occupies y 60–340. Text: OWAYO baseline 400 (size 56), EULERS baseline 448 (size 34). Bottom margin 64 — too much. Let's do OWAYO at 420 and EULERS at 468, bottom margin 44. Or add a small tagline. Or use viewBox 0 0 512 480? Let's keep 512x512 with:
- Emblem: y 40–350
- OWAYO baseline y=418, size 56 → cap top ~378
- EULERS baseline y=466, size 32, letter-spacing 8.
Bottom margin 46. Slightly bottom-heavy whitespace; fine, or shift everything down by 8. Let's shift text down a bit: OWAYO 424, EULERS 470.

Now owl smaller: head circle cx 256 cy 160 r 72 (y 88–232). Body ellipse cx 256 cy 232 rx 82 ry 86 (y 146–318, x 174–338). Ear tufts above head at y 40-100.

Shaft: from (386, 62) to (222, 316)? direction (-164, 254). At y=240: t=(178)/254=0.70 → x=386-115=271. Wing inner edge: body right edge at 338; wing occupies roughly x 300-338 at mid-height. Shaft at 271 is inside the body. So still need the wing to overlap the shaft.

OK let's accept: the shaft passes in FRONT of the belly, and I'll draw the right wing/talon over it. To make it look intentional: draw the shaft in front of the body, then draw the wing (which sits on the body's right side) extending from the shoulder (330, 200) down-left across the shaft to (270, 265), ending with claws gripping the shaft. That reads as "wing reaching across the body to hold the stick". Hmm, that's actually a common mascot pose (wing folded but hand at the stick). Might look odd.

Alternative: place the shaft so that it's gripped at the BOTTOM: the owl's feet/talons at the bottom of the body grip the shaft where it passes horizontally near the bottom? A stick lying... 

Simplest robust approach that looks good: stick behind the owl, blade at the bottom-left, shaft rising behind the head to the upper-right, and the owl's talons visible at the bottom of the body (just decorative, standing pose), plus the blade appearing to come out from behind. No gripping needed. Many logos have mascot behind stick like that. Add a small puck at the blade. This avoids the awkward overlap problem.

But even nicer: the shaft in front, with talons at the bottom of the body gripping the shaft where it crosses near the bottom of the body. Let's do: shaft from (392, 70) to (200, 340). At y=300: t=(230)/270=0.852 → x=392-140=252. At y=318 (body bottom): t=0.918 → x=237. Body bottom center is (256,318). Feet are at the body bottom around y 310-330, x 225-290. The shaft passes (237,318) — that's near the left foot. Then the blade would continue from (200,340) to the left: blade from (200,340) curving to (100, 366). Puck at (72, 378)? Getting close to text at 378 cap top. Hmm.

Let me make the blade go up-left instead? No.

Decision: Keep it simple and clean:
- Stick behind the owl: shaft from (378, 58) at top-right down to (232, 300) bottom, hidden behind the body's lower-right? Actually if the shaft is behind the body, the bottom part would be hidden by the body (body bottom at 318, at y=300 body spans x ~ ...). Let's have the shaft emerge below the body: shaft visible from (378,58) to (250, 330) then the blade from (250,330) sweeping left to (120, 366). The body (bottom 318) hides only a small part. Actually the shaft would be visible crossing in front of/behind? If drawn before the body, the body covers the overlapping part, so the shaft appears to pass behind the owl — good and natural.

Shaft: <path d="M 386 56 L 252 332" ...>. Hmm at y=232 (head center) the shaft x = 386 - 134*((232-56)/276) = 386 - 134*0.6377 = 386-85.5=300. Head spans x 184–328 at cy 160; at y=232 head bottom, the head circle at y=232 is just the bottom point. Body at y=232 spans x 174–338. So the shaft at (300,232) is inside the body → hidden. Good; it emerges from behind the body's right side around where? The body boundary: ellipse (x-256)²/82² + (y-232)²/86² = 1. Shaft param: x=386-134t, y=56+276t. Find intersection: (130-134t)²/6724 + (56+276t-232)²/7396 = 1 → (130-134t)²/6724 + (276t-176)²/7396 = 1.
Try t=0.8: (130-107.2)=22.8 → 519.8/6724=0.0773; (220.8-176)=44.8 → 2007/7396=0.2714 → sum 0.349 <1 (inside). t=0.6: (130-80.4)=49.6→2460/6724=0.366; (165.6-176)=-10.4→108/7396=0.0146 → 0.38 (inside). t=0.95: (130-127.3)=2.7→0.001; (262.2-176)=86.2→7430/7396=1.005 → ~1 (on boundary). So the shaft exits the body at t≈0.95 → (259, 318). So the shaft is hidden from where it enters the body until y≈318. Where does it enter? t=0.45: (130-60.3)=69.7→4858/6724=0.722; (124.2-176)=-51.8→2683/7396=0.363 → 1.085 >1 outside. t=0.5: (63)²=3969/6724=0.59; (138-176=-38)²=1444/7396=0.195 → 0.785 inside. So entry at t≈0.47 → (323, 186). So the shaft is visible from (386,56) to (323,186) — that's a nice diagonal segment behind the head's right side — then hidden, then emerges at (259,318) going to the blade. 

Hmm, the hidden middle part makes it look like the stick is behind the owl — that's fine and natural! But it might look disconnected. Actually that's exactly how mascots hold sticks: the stick goes behind the body. But then it doesn't look held... It reads fine as "stick behind owl".

Better: draw the shaft in front from the top-right down to the body, then a talon grips it, then it continues below the body to the blade. That means the shaft passes in front of the body — with a talon at the top part. Let's do this:

Shaft in front: from (386, 56) to (252, 332) — crosses in front of the body/belly. Then draw a talon (orange claws) over the shaft at the point where it crosses the lower belly, around (280, 270)? And the wing above it. Actually the foot connects from the body bottom... 

You know what, let me do the classic: OWL HOLDS STICK WITH WING, stick drawn IN FRONT, and a simple "wing-hand" over it. Let me place the shaft so it exits at the owl's right side at wing height:

Shaft from (398, 72) to (246, 344). Where does it cross the wing area? The right wing: I'll design the wing as a shape from the shoulder (322, 190) sweeping down-right then the "hand" at (300, 275)? Hmm.

Let me try yet another composition that avoids overlap entirely and looks clean & professional:

**Composition**: The owl is perched/standing; the hockey stick is behind it, tilted, with the blade crossing at the bottom-left in front (drawn in front of nothing important). The stick's shaft appears at the upper-right of the owl's head and at the lower-left below the owl's body (blade). The owl stands on the ice line? No line (no background). Talons at bottom.

Actually the "disconnected shaft" concern is minor; visually a stick behind an animal is very common (e.g., a stick crossed behind a mascot). And it reads clearly.

But wait — the requirement mentions owl AND stick. Fine.

Even better idea: make the shaft pass in FRONT of the owl's lower body diagonally and the blade at the bottom left, with the owl's LEFT wing (viewer's left) resting on top... ugh.

Let me go with a compromise that I'm confident looks good: stick drawn in front of the body but positioned so it crosses the lower-left of the body (below the belly, over the legs), with two talons gripping it. Feet gripping a stick is natural for an owl holding a stick with its feet? No, owls hold with feet — yes! Owls grip things with their talons. So: the stick is held diagonally by the owl's talons at the bottom of the body. Talons wrap over the shaft. That's natural and easy: draw shaft in front of the body's lower portion, then draw talons over the shaft at 2 points (left foot at (232,300)? and right foot at (295, 275)?). The shaft passes at y=300 → x=280; y=275 → x=292. Hmm, the shaft is a straight line so the two talons would be along it. Let's have both talons on the shaft: left talon at (272, 282) and right talon at (300, 240)? They'd both be on the shaft, spaced apart along the shaft. But the feet should come from the body which is above-left... The body's bottom is at y=318, x 174–338. The shaft crosses the body region between (323,186) and (259,318) — a long diagonal. Talons at (300,240) and (275,290) would be "on" the body — plausible: feet at the body's lower-right, gripping the shaft in front of the body. But the legs would be hidden behind... since the shaft is in front of the body and talons in front of the shaft, the legs are behind the shaft — okay, we can draw small leg shapes from the body to the talons.

Honestly this is getting complicated. Let me simplify the final design:

**Final design decision**: 
- Owl body/head centered.
- Hockey stick drawn BEHIND the owl, diagonal from top-right to bottom-left, with the blade at the bottom-left in front of nothing (blade drawn on top anyway since it's below the body).
- A puck at the blade's tip.
- Talons at the bottom of the body (small, orange, decorative, standing on nothing—actually let's have the talons grip the stick's shaft where it emerges below the body! The shaft emerges at (259, 318) which is right at the body's bottom center. So the feet can be drawn gripping the shaft there! 

That works beautifully: the shaft emerges right below the body's bottom, and the talons wrap over the shaft at (255, 325). The owl looks like it's perched on the stick. Hmm, perching on a stick shaft is odd but visually it will look like the owl holds the stick with its feet — that's a common mascot motif (holding the stick with talons).

Hmm, wait. If the shaft goes behind the body and emerges at the bottom, the feet gripping it there looks like the owl sits on the stick. Slightly odd but acceptable. Alternatively skip the feet entirely and have the owl's belly/feathers end in a smooth rounded bottom — like a "floating" emblem. Many logos do show talons though.

Let me just include two talons at the bottom of the body at (228, 322) and (285, 322), pointing down, not gripping anything, standing on... nothing. Then the shaft passes behind. Hmm, feet in the air.

OK FINAL: I'll draw the stick in FRONT of the owl's lower belly, diagonally, with the blade sweeping to the lower-left, and I'll draw a talon (foot) over the shaft near where it crosses the body's lower area. The foot will be a simple orange shape with 3 toes wrapping the shaft, plus a short leg connecting up-left into the body. It'll read as the owl gripping the stick. Let me place: shaft from (392, 66) to (238, 336). The foot grips at the point (295, 240)? Let's find: t for y=240: (240-66)/270 = 0.644 → x = 392 - 154*0.644 = 392 - 99.2 = 292.8. So grip point ≈ (293, 240). The body at y=240 spans: (240-232)=8 → dx = 82*sqrt(1-(8/86)²)=82*0.9956=81.6 → x from 174 to 338. So (293,240) is inside the body, right-of-center. A foot at (293,240) with a leg going up? The legs come from the body's bottom, not the middle-right. Visually it might look like a foot sprouting from the belly. Hmm, but with the wing above it... 

Alternatively, place the grip point lower: at y=300, x = 392-154*0.867=258.5 → (258,300). That's near the body's bottom center (256,318). Feet there = natural! The foot at (258, 300) gripping the shaft, with the leg from the body just above. Actually the body bottom is at 318 and the shaft crosses the body bottom edge around... shaft at y=318: x=392-154*0.933=248. So at the bottom edge the shaft is at x=248. Feet gripping at (250, 305) — right at the body's bottom. 

So: shaft in front, from (392,66) to (238,336) — wait but then the shaft covers the belly. The belly is at cx 256 cy ~250 rx 60 ry 60 → spans y 190-310, x 196-316. The shaft crosses it from (320,190)?? let's compute: at y=190, x=392-154*0.459=321. At y=310: x=392-154*0.904=253. So the shaft crosses the belly's right portion diagonally from (321,190) to (253,310). It would cut across the belly. In many mascot logos that's fine (the stick is in front of the mascot's chest).

Then the foot grips the shaft at (253, 300) near the belly's bottom-left... and the leg would be hidden behind the shaft. Draw a talon over the shaft there: orange claws.

Hmm, I worry about visual clarity. Let me step back and pick the SIMPLEST thing that will definitely look decent:

**Simplest good design**: Owl facing forward, symmetric, with a hockey stick crossing BEHIND it diagonally (upper-right), and the blade visible at the bottom-left in front of the ice area, plus a puck. The owl has both wings slightly out. Talons at the bottom, and the blade passes just below/behind the talons so it looks like the owl stands on/near the stick. Actually if the blade sweeps under the owl's feet, it looks like the stick is on the ice and the owl stands on it — that's fine and even stylish? Meh.

Let me just do: stick behind, blade at lower left, and talons at the bottom of the body — and place the blade so it passes right at the level of the talons, appearing to be held/gripped implicitly. Actually if the shaft is behind and the blade emerges at the lower left going toward the viewer's left, and the talons are at the body's bottom overlapping the shaft region, it reads as "owl holding the stick with talons" if the talons are drawn OVER the shaft. But the shaft is behind... I can draw the shaft behind the body but then draw a talon over it at the point where the shaft is visible (below the body). Since the shaft is behind the body, the talon over it just needs to be at the visible portion. But then the leg is hidden behind the body — that's fine! The leg comes out of the body's bottom, and the talon grips the shaft slightly below/behind. Visually consistent.

Wait, but the shaft is behind the body, so at the point below the body the shaft is "in front of nothing" — a talon drawn there in front of the shaft looks like it grips it. Perfect, no contradiction. The only oddity is depth ambiguity but nobody will notice.

So plan:
1. Ear tufts (behind head)
2. Head + body (navy)
3. Belly (light) with chevrons
4. Facial disc, eyes, brows, beak
5. Wings (left and right) on the body's sides
6. Stick shaft — wait, it must be behind the body, so draw it BEFORE step 2. Order: tufts, shaft, head, body... but then the shaft's top part (upper right) would be behind the head — fine.

Order: 
a) Stick shaft (behind) 
b) Ear tufts
c) Head circle
d) Body ellipse
e) Belly
f) Chevrons
g) Wings
h) Face disc, eyes, brows, beak
i) Talons (over the shaft at the bottom, drawn after body)
j) Blade + puck (in front, lower-left)
k) Text

Wait, the blade connects to the shaft bottom. If the shaft goes from (392,60) to (250,330) behind the body, and the body's bottom is at 318 with the shaft exiting around x≈255... The blade then continues from around (250,330) to the left: blade path from (255, 328) curving left-down to (120, 360). Drawn in front. Good — the blade emerges from behind the owl's lower-left. Hmm, but the shaft's visible portion between the body exit (255,318) and the blade start — it's basically nothing, so the blade will look like it starts right at the body's bottom-left. Fine.

Actually, I want the stick to be clearly visible as a stick: the upper-right segment from (392,60) to about (320,190) is visible (behind the head's right side) — a decent length. And the lower-left blade. Good. But a viewer may wonder where the middle is. It's fine — that's how "stick behind mascot" logos look.

Hmm, alternatively, make the shaft pass on the RIGHT side of the owl only (not crossing the body) — i.e., a more vertical shaft on the right of the head, with the blade at the bottom right... but the blade at the bottom-right is fine too. Let's consider: shaft from (400, 90) to (350, 330) (nearly vertical, slightly left-leaning as it goes down), positioned to the right of the owl, with the blade at the bottom sweeping left under the owl to (150, 370)? Then the blade passes under the owl — again overlapping.

I'll go with the diagonal behind. Let me finalize coordinates with the smaller owl.

**Coordinates (final)**

viewBox 0 0 512 512.

Owl:
- Head: circle cx=256 cy=158 r=72 (x 184–328, y 86–230)
- Body: ellipse cx=256 cy=236 rx=84 ry=88 (x 172–340, y 148–324)
- Ear tufts: left triangle: (200,110) → (172,54) → (238,92); right: (312,110) → (340,54) → (274,92). Fill dark navy #061A33.
- Belly: ellipse cx=256 cy=252 rx=58 ry=62 (x 198–314, y 190–314) fill #E9F5FA.
- Chevrons: 3 rows of scallops in teal #7FD8E4 or navy? Let's use a soft teal #9FE3EC? On a light belly, teal chevrons: rows at y=228, 252, 276: paths "M 214 228 Q 235 244 256 228 Q 277 244 298 228" stroke #7CCFE0 width 5 fill none. Adjust widths to fit the belly ellipse. Let's define chevrons as small V shapes:
  Row1 (y≈225): M 218 222 L 237 238 L 256 222 L 275 238 L 294 222 — stroke teal 5, fill none, linejoin round, linecap round.
  Hmm at y=222, the belly half-width = 58*sqrt(1-((222-252)/62)²) = 58*sqrt(1-0.234)=58*0.875=50.8 → x 205–307. So chevrons from 218 to 294 fit. ✓
  Row2 (y≈250): belly half-width at 250 ≈ 58*0.9998=58 → x 198–314. Use 212–300: M 212 248 L 234 264 L 256 248 L 278 264 L 300 248.
  Row3 (y≈276): half-width = 58*sqrt(1-(24/62)²)=58*0.923=53.5 → x 202–310. Use 220–292: M 220 274 L 238 290 L 256 274 L 274 290 L 292 274.
  Good, but the stick may cross... the stick is behind, so the chevrons are on top of the belly and the stick is hidden — fine.

- Facial disc: path (light #E9F5FA):
M 256 118
C 288 118 318 132 324 158
C 330 186 312 210 286 220
C 272 226 262 232 256 240
C 250 232 240 226 226 220
C 200 210 182 186 188 158
C 194 132 224 118 256 118 Z
Check within head circle (cx256 cy158 r72 → x 184-328, y 86-230). Our disc spans x 184–328ish, y 118–240 — the bottom point (256,240) is outside the head circle (head bottom at 230). Slight overflow into the body — that's fine since the body is there too (body top 148, so at x=256 the body extends down). Actually the disc bottom point at y=240 would be over the body which is navy — fine, it just looks like the face extends down. Maybe pull it to y=232. Let's set the bottom point to (256, 234).

- Eyes: centers (224, 162) and (288, 162), radius 28 white with navy stroke 3.5; iris r=17 fill #1EA7B8 (teal); pupil r=9 #061A33; highlight circle r=4.5 at (cx-7, cy-7) white.
Eye circles: x 196–252 and 260–316 → within the face disc (188–324) ✓. Gap between eyes: 252 to 260 = 8px. Good.

- Brows (angry/determined): 
Left: M 190 138 Q 222 132 254 152 (stroke #061A33, width 9, linecap round)
Right: M 322 138 Q 290 132 258 152
Hmm these will cover the top of the eye circles (top at y=134). The brows pass through y≈132-152 crossing over the eyes' upper portions → gives a determined squint. Good. But they'd also cut into the face disc top (disc top 118). Fine.

Actually, with brows drawn in navy over white eyes, plus the disc, it should look fierce. Let me adjust so the brows sit right at the eyes' top: left brow from (192,140) to (252,156); control (222,134). Right brow from (320,140) to (260,156), control (290,134).

- Beak: M 256 178 L 278 202 L 256 236 L 234 202 Z fill #F2A63C. Plus a darker bottom triangle: M 240 210 L 256 236 L 272 210 Z fill #DB8420? Let's do the beak as two parts: upper kite #F5AE45 and a subtle darker line. Keep it simple: single fill #F0A238 with a navy outline? No outline. Add a small darker shade: path M 256 178 L 278 202 L 256 236 L 234 202 Z fill #F0A238, then a highlight: M 256 184 L 268 202 L 256 214 Z fill #F8C56B? Might be overkill. Simple two-tone:
upper: M 234 202 L 256 178 L 278 202 L 256 212 Z fill #F5AE45
lower: M 234 202 L 278 202 L 256 236 Z fill #E08A22
That gives a nice beak with a horizontal split. 

- Wings:
Left wing: M 186 190 C 162 226 158 278 176 322 C 192 312 202 286 204 256 C 206 226 198 200 186 190 Z
Check: body left edge at y=256 is x=172; our wing spans x 158–204 → sticks out to 158, slightly beyond the body (172) — good, wings stick out a bit.
Right wing (mirror): M 326 190 C 350 226 354 278 336 322 C 320 312 310 286 308 256 C 306 226 314 200 326 190 Z

- Talons: at the bottom of the body, two feet. Body bottom (256,324). Feet at (228, 320) and (284, 320). Each foot: orange shape with 3 toes:
Foot: <path d="M 228 312 q -14 14 -18 22 q 8 6 18 2 q 4 8 12 6 q 8 -2 10 -10 q 6 6 12 2 q 4 -4 0 -12 q -6 -12 -18 -16 Z"/> Hmm, hand-crafting talons is tricky. Simpler: three rounded "toe" capsules radiating from a small ankle:
<g fill="#F0A238">
 <rect x="-4" y="0" width="8" height="20" rx="4" transform="translate(224 316) rotate(-25)"/>
 ... 
</g>
Let's do: ankle circle at (226, 314) r 7; toes as capsules from the ankle: 
toe1: rotate -35°, toe2: rotate 0 (straight down, slightly), toe3: rotate 30°. Each toe: <rect x="-4.5" y="-2" width="9" height="24" rx="4.5" transform="translate(226 314) rotate(-35)"/> etc. That gives a nice claw-ish foot (like a fan of toes). Add a small dark claw tip? Keep simple.

Actually a simpler stylized foot: a path with 3 pointed toes:
M 226 310 L 214 332 L 222 330 L 226 340 L 232 330 L 240 334 L 236 310 Z — hmm.

Let's use the fan-of-capsules approach; it reads as toes.

Feet positions: left foot ankle (226, 312), right foot ankle (286, 312). Toes pointing down.

Hmm, but the blade will be around y 330-370 near x 120-255. The left foot toes reach y≈336 at x≈214-238, which might overlap the blade if the blade passes there. The blade: from (250, 326) curving to (120, 358) with stroke width 28 → its top edge around y=312 near x=250... That would cover the feet! Let's move the blade lower/further left: blade path "M 244 340 C 220 360 180 372 132 372" — hmm then bottom edge ~386, close to text (cap top ~378 if baseline 418 with size 56).

Let me re-plan vertical space:
- Emblem bottom: blade around y 340-370, puck at y ~360-390 on the left.
- Text: OWAYO baseline y=436 (size 54, cap top ≈ 398), EULERS baseline y=482 (size 30).
Bottom margin: 30. OK.

So the blade's lowest edge should be ≤ 390. Blade path: "M 246 336 C 224 356 188 366 140 364" with stroke-width 26, linecap round → the bottom edge near x=140 is 364+13=377 ✓, and near the start 336+13=349 ✓. 

And the shaft: from (392, 60) to (250, 330) — wait, we want the shaft behind the body and the blade in front starting where the shaft ends. Let's make the shaft end at (250, 332) and the blade start at (246, 336) so they connect smoothly. But the shaft's lower part from where it exits the body (~255, 318) to (250,332) is short. So effectively the blade emerges from the owl's lower-right... hmm, the blade should emerge from behind the owl. The shaft direction: from (392,60) down-left to (250,332). At the body's bottom (y=324): x = 392 - 142*((324-60)/272) = 392 - 142*0.9706 = 392-137.8 = 254. So the shaft exits the body at (254, 324) — bottom center — and the blade goes left from there. That looks like the stick comes from behind the owl's bottom and sweeps left. Good.

Hmm, but then the feet at (226,312) and (286,312) are above the exit point and the shaft is hidden behind the body between... The shaft is only visible above (upper right) and the blade below-left. The feet would be on top of the body's bottom — nothing to grip. So the feet are just decorative. That's fine! Owl standing, stick behind. Let me maybe drop the feet or keep them as small talons at the body bottom — I'll keep them; they add character.

Hmm, actually, maybe better: let the stick's shaft pass in front and have the talons grip it, and place the grip point at (254, 320) — exactly at the body's bottom — so the feet (drawn over the shaft) grip it. Then the shaft would be drawn in FRONT of the body from (392,60) down to (250,330), crossing the belly. Then the feet at (226,312) and (286,312)... the shaft at y=312 is at x=258 — between the feet. Hmm, feet gripping a shaft that passes between them - looks like the owl is standing with feet apart around the stick. Actually that could look decent: the stick passes down between/in front of the feet.

I think the "behind" version is safer visually (no crossing the belly). Let's do behind, and the feet just rest at the bottom. Actually — even better: let the blade pass UNDER the feet, and draw the feet over the blade near x=200-250, so it looks like the owl stands on the stick's blade? The blade at x=224 is at y≈356 (from the curve). Feet at y≈336 (toe tips). Gap of 20. Not touching.

Fine: stick behind, feet at the body bottom, blade sweeping lower-left, puck at the blade tip area. Let's finalize and make sure the feet don't collide with the blade: blade top edge at x=226 → the blade curve at x=226: from "M 246 336 C 224 356 188 366 140 364", at t small near the start x≈246→... the curve near the start goes down-left; at x=226 y≈348; top edge = 348-13=335. Feet toes reach y≈336 at x≈214-238. Marginal overlap at the left foot. Let me shift the feet up slightly (ankles at y=306) and/or move the blade down a bit. Let's set the blade: "M 248 342 C 226 360 188 370 140 368" and feet ankles at (228,306) & (284,306) with toes reaching ~330. Blade top edge near x=228 ≈ 358-13=345. Good, 15px gap.

Hmm, actually let me reconsider: maybe drop the feet entirely for a cleaner look? Owls in logos usually have visible talons. Keep them.

Puck: at the blade tip (140,368) → puck to the left: ellipse cx=104 cy=364? The blade tip's round cap extends to x=127. Puck: cx=96, cy=356, rx=28, ry=11, fill #061A33, with a top ellipse (cx 96, cy 350, rx 28 ry 11) fill #12324F? Let's draw the puck as: side (rect-ish) + top ellipse:
<path d="M 68 350 L 68 362 A 28 11 0 0 0 124 362 L 124 350 Z" fill="#0B2545"/> plus <ellipse cx="96" cy="350" rx="28" ry="11" fill="#1B4467"/>. Hmm, keep simpler: just an ellipse with a darker inner ellipse outline:
<ellipse cx="96" cy="358" rx="28" ry="11" fill="#061A33"/>
<ellipse cx="96" cy="354" rx="28" ry="11" fill="#123A5C"/>
<ellipse cx="96" cy="354" rx="18" ry="6.5" fill="#0B2545"/> maybe too much. Two ellipses suffice.

Check the puck's left edge: 96-28=68 ✓ within canvas.

Speed lines: two short teal strokes to the left of the puck? Or below the blade. Let's add two small teal dashes near the blade tip suggesting motion: <path d="M 150 386 L 190 378" ...>? Might clutter. Skip, or add subtle ones on the right of the puck. I'll skip.

Stick details:
- Shaft: <path d="M 392 60 L 250 330" stroke="#0B2545" stroke-width="22" stroke-linecap="round" fill="none"/> — drawn first (behind).
- Grip tape near the top: perpendicular marks. Shaft direction: (250-392, 330-60) = (-142, 270), length = sqrt(20164+72900)= sqrt(93064)=305. Unit: (-0.4656, 0.8852). Perp: (0.8852, 0.4656). Points along: t=0.06 → (392-8.5, 60+16.2)=(383.5,76.2); t=0.14 → (372.1, 97.8); t=0.22 → (360.7, 119.4).
Tape lines: from P - perp*12 to P + perp*12: 
t1: (383.5-10.6, 76.2-5.6)=(372.9,70.6) to (394.1, 81.8)
t2: (361.5, 92.2) to (382.7, 103.4)
t3: (350.1, 113.8) to (371.3, 125)
Draw as stroke #E9F5FA width 6, linecap butt? Use round.
Hmm, but the shaft's top is at (392,60) with round cap → extends ~11 beyond. Tape at t=0.06 might be near the cap. Let's use t=0.08, 0.16, 0.24 → points: (380.6, 81.6), (369.3, 103.2), (357.9, 124.8). Tape lines computed similarly. Fine.

Actually, is the top of the shaft visible clearly? From (392,60) down to where it goes behind the head/body at ~(323,186)... let's check where the shaft enters the owl silhouette. The head circle: (x-256)²+(y-158)²=72². Shaft points: at t=0.4: (335.2, 168) → distance from (256,158) = sqrt(79.2²+10²)=79.8 > 72 → outside. t=0.45: (328.1, 181.5) → sqrt(72.1²+23.5²)=75.8 → outside. t=0.5: (321, 195) → sqrt(65²+37²)=74.8 → outside. t=0.55: (313.9,208.5) → sqrt(57.9²+50.5²)=76.8 outside. Body ellipse: (x-256)²/84² + (y-236)²/88² =1. t=0.5: (65/84)²+( -41/88)² = 0.6+0.217=0.817 <1 → inside! So the shaft enters the body around t≈0.47: (325.2, 187): ((69.2)/84)²=0.679; ((187-236)/88)²=(−49/88)²=0.31 → 0.989 ≈ 1. So the shaft disappears behind the owl at (325,187). Visible shaft segment: (392,60) → (325,187): length ~145. Good, that's a decent visible portion including the tape at t=0.08-0.24 → (380,82) to (358,125) ✓ all visible.

Then it re-emerges at the bottom around (254,324) as computed (body bottom at x=254: check (x-256)²/84²+(y-236)²/88=1 → at x=254: (2/84)²≈0 → y = 236+88 = 324 ✓). Then the blade from (248,342).

So between (254,324) and (248,342) there's a short shaft segment visible. Good, connects to the blade. Actually let me draw the shaft all the way to (250, 336) and have the blade start at (248, 340) — smooth.

Wait: I need the blade to look like a blade (wider, flat). Draw the blade with stroke-width 26 and the shaft 22. Also add a lighter teal accent line on the shaft? Since the shaft is partially hidden, a teal stripe from (388,68) to (330,180) would be visible only there. Let's instead add a teal "tape" or a colored band. Alternatively make the whole stick a lighter color (e.g., teal/cyan) for contrast against the dark owl? A cyan stick would pop nicely: shaft #2FBBD1 with dark outline? But the stick is behind the dark owl, so a bright stick reads well. Hmm, but the blade in bright cyan at the bottom-left with the puck dark — nice contrast. Let's make the stick bright: shaft fill #35C7DE (bright ice blue) with a darker navy outline (stroke around) — implementing an outline on a stroked path is harder. Alternative: draw the shaft as a path with stroke navy width 26 (outline) then the same path with stroke bright width 20 on top → gives an outlined stick. Same for the blade: navy width 30 then bright width 24. That works nicely!

Colors:
- Bright stick: #3FD0E0 or #2CC5DC. With navy outline #061A33.
- Tape: white #EAF6FA bands across the shaft.

Let me use:
Stick outline: shaft "M 392 60 L 250 336" stroke #061A33 width 26 linecap round; inner stroke #2FC8DE width 18.
Blade outline: "M 250 336 C 226 360 188 372 138 368" stroke #061A33 width 32 linecap round; inner: same path stroke #2FC8DE width 24.

Hmm, the blade inner should probably be the same bright color; and maybe add white tape wraps at the blade tip. Let's add 3 short navy/white tape lines across the blade near the tip. Might be fiddly; skip tape on blade, keep tape on the shaft grip (white bands).

Also maybe add a teal stripe on the shaft... the bright cyan shaft already pops.

Now the owl: navy body #0B2545, head same, tufts darker #061A33, wings #061A33 (slightly darker than the body? or lighter?). Let's do body #103159? Let me define:
- Body/head: #0E2A4E (navy)
- Wings/tufts: #071B34 (darker navy)
- Belly/face: #EAF4F9 (off-white ice)
- Eyes white #FFFFFF, iris #2FC8DE (matching the stick), pupil #061A33, highlight #FFFFFF
- Beak: #F5A93C / #DE8720
- Talons: #F5A93C with darker #DE8720 outline? Just solid #F0A03A.
- Text "OWAYO": #0E2A4E; "EULERS": #2FC8DE? Hmm, better: OWAYO in navy, EULERS in navy with the teal? Let's do "OWAYO" navy #0E2A4E bold, and "EULERS" in teal #1FA8BF (slightly darker teal for legibility on white bg). Since the logo may be placed on any background, teal text may be low-contrast on white... #1795A8 is okay. Let's use #0E2A4E for both and make "EULERS" slightly smaller with letter-spacing, plus maybe a teal accent bar? Hmm. I'll do OWAYO navy and EULERS teal-dark #14849B.

Font: font-family="Arial Black, Arial, Helvetica, sans-serif" font-weight="bold"/900. Add textLength? Not necessary but could help consistency. Actually using textLength with lengthAdjust="spacingAndGlyphs" could ensure fit. Let's estimate: "OWAYO" at font-size 56 bold Arial → 5 chars, avg width ~0.72em = 40px → 200px. Fits fine within 512. "EULERS" 6 chars at size 30 with letter-spacing 8 → 6*22+5*8=172. Fine.

Use text-anchor="middle" x=256.

Maybe add a subtle divider: two small teal stars or a line between? Let's add a small hockey-stick/puck divider? Keep it clean.

Let me also consider adding "1974" or nothing. No.

Now, one more consideration: "Der Hintergrund des Logos soll einfarbig sein, am besten besitzt das Logo gar keinen Hintergrund." → No background (transparent). So no background rect. Good. I'll mention it in the answer? The answer should be "genau ein vollständiges SVG-Dokument in einem Codeblock" — exactly one complete SVG document in one code block. Can I add text outside the code block? "Antworte mit genau einem vollständigen SVG-Dokument in einem Codeblock" — I should probably just output the code block, maybe with a very short intro. Safer: output ONLY the code block. I'll output just the SVG in a code block (maybe one short sentence before is risky but probably fine). I'll include just the code block to be safe. Hmm, a brief sentence is usually acceptable. The instruction says answer with exactly one complete SVG document in a codeblock — I'll output only the code block.

Now write the SVG carefully with all elements.

Let me write it:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-labelledby="ttl dsc">
  <title id="ttl">Owayo Eulers</title>
  <desc id="dsc">Eishockey-Logo: eine Eule hält einen Eishockeyschläger, darunter der Schriftzug OWAYO EULERS.</desc>

  <!-- Schläger (hinter der Eule) -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M392 60 L250 336" stroke="#061B34" stroke-width="27"/>
    <path d="M392 60 L250 336" stroke="#2FC8DE" stroke-width="19"/>
    <!-- Griffband -->
    <g stroke="#EAF6FA" stroke-width="7" stroke-linecap="butt">
      <path d="M370 82 L391 93"/>
      <path d="M358.7 103.6 L379.9 114.8"/>
      <path d="M347.4 125.2 L368.6 136.4"/>
    </g>
  </g>
  ...
```

Wait — the tape lines computed earlier: at t=0.08 point (380.6, 81.6); perp*12 → offset (10.6, 5.6). So from (370.0, 76.0) to (391.2, 87.2). Let me recompute: (380.6-10.6, 81.6-5.6) = (370.0, 76.0); (380.6+10.6, 81.6+5.6) = (391.2, 87.2). ✓
t=0.16: (369.3, 103.2) → (358.7, 97.6) to (379.9, 108.8).
t=0.24: (357.9, 124.8) → (347.3, 119.2) to (368.5, 130.4).

Good, use those.

Then the blade group (drawn later, in front of everything except maybe nothing):
Actually the blade is at the bottom-left, outside the owl's body (the body's left edge is x=172, bottom y=324). The blade spans x 138–250, y ~336–372. The left foot at x≈214-240, y up to 332. So draw the blade before the feet? If the blade is drawn after the feet, the blade's top edge (345 near x=228) won't reach the feet (332). Fine either way. I'll draw the blade after the body but before the text; and the feet before the blade. Order doesn't matter much.

Full order:
1. defs (none needed)
2. Stick shaft group (behind)
3. Ear tufts
4. Head circle
5. Body ellipse
6. Belly ellipse
7. Belly chevrons
8. Wings
9. Feet/talons
10. Blade (outline + fill)
11. Puck
12. Facial disc
13. Eyes (white, iris, pupil, highlight)
14. Brows
15. Beak
16. Text

Wait, the feet should be behind the body? Feet at the body's bottom edge — draw them after the body so they're visible (they extend below y=324). The ankle part overlapping the body is fine (orange over navy at the very bottom edge). Let's put the ankles at y=316 so they slightly overlap the body's bottom, and toes extend to ~340. Hmm, earlier I said toes reach 330-336 and the blade top edge near x=228 is ~345. Let's make toes reach y=338 max. Blade top edge: blade outline path "M 250 336 C 226 360 188 372 138 368" with stroke-width 32 → half-width 16. At the start point (250,336) the top edge is y=320 — that's above the feet! Uh oh: near x=250, the blade outline top edge = 336-16 = 320, and the body bottom at x=250 is ~324. So the blade would cover the body's bottom center and possibly the feet region... The feet at x=228 and 284: at x=228 the blade curve... let's evaluate the cubic at t=0.25: 
P0=(250,336), P1=(226,360), P2=(188,372), P3=(138,368).
B(t) = (1-t)³P0 + 3(1-t)²t P1 + 3(1-t)t² P2 + t³ P3.
t=0.25: (0.75)³=0.4219; 3*(0.5625)(0.25)=0.4219; 3*(0.75)(0.0625)=0.1406; 0.0156.
x = 0.4219*250 + 0.4219*226 + 0.1406*188 + 0.0156*138 = 105.5+95.3+26.4+2.2 = 229.4
y = 0.4219*336 + 0.4219*360 + 0.1406*372 + 0.0156*368 = 141.8+151.9+52.3+5.7 = 351.7
So at x=229 the blade centerline is y=351.7, top edge = 351.7-16 = 335.7. The left foot toes reach y≈338 at x 214-240 → slight overlap. Hmm. 

Let me lower the blade: change to "M 252 344 C 228 366 190 378 140 374". Then at x≈229: y≈359.7 → top edge 343.7. Feet toes to 338 → 6px gap. Tight but OK. Or shorten the toes.

Alternatively, put the blade lower and reduce text size. Let me restructure the vertical layout to give more room:

Emblem: owl from y=40 (tufts) to y=330 (body bottom) + feet to 340.
Blade: from (252,348) curving to (138, 382) with width 30 → bottom edge at x=138: 382+15=397. 
Puck: at (96, 372) rx 28 ry 11 → y 361-383, x 68-124. Hmm the puck would be near the blade tip (138,382) — place the puck slightly left and up: (94, 366). Bottom 377.
Text: OWAYO baseline 448 (size 54 → cap top 410); EULERS baseline 492 (size 30). Bottom margin 20. Hmm, a bit tight at the bottom.

Alternative: put the team name to the RIGHT of the owl? No, bottom is standard.

Let me compress the emblem a bit: scale the owl to be a bit smaller and higher. Owl: head cy=150 r=68; body cy=226 rx=80 ry=84 → bottom y=310. Feet to ~326. Blade from (250,332) to (136, 364), width 30 → bottom edge 379 at the tip. Puck (94, 352) ry 11 → 341-363.
Text: OWAYO baseline 432 (size 56, cap top 392); EULERS baseline 476 (size 30, letter-spacing 8). Bottom margin 36. Gap blade-bottom(379) to text-top(392) = 13. OK.

Hmm, the blade tip at x=136 and the text "OWAYO" spanning roughly x 156-356 (200 wide centered) — the blade is at x<250 and y 332-379, the text top at 392. Fine, no overlap.

Let me recompute the owl geometry with head cy=150 r=68 (x 188-324, y 82-218) and body cx=256 cy=226 rx=80 ry=84 (x 176-336, y 142-310).

Shaft: from (388, 56) to (252, 322)? Let's recompute where it enters/exits. Direction: (-136, 266), length 299. Unit (-0.4548, 0.8896).
- Head circle: (x-256)²+(y-150)² = 68². 
- Body: (x-256)²/6400 + (y-226)²/7056 = 1.
t=0.45: x=388-61.2=326.8, y=56+119.7=175.7. Body: (70.8)²/6400=0.783; (175.7-226)²=2530/7056=0.359 → 1.14 >1 outside. 
t=0.5: x=320, y=189. (64)²/6400=0.64; (37)²/7056=0.194 → 0.834 inside. So enters between t=0.45 and 0.5, around t=0.47: x=324, y=181: (68)²/6400=0.722; (45)²/7056=0.287 → 1.009 ≈ boundary. So the shaft is hidden from (324,181).
- Exit at the bottom: at x=254, body: (2)²/6400≈0 → y=226+84=310. Shaft at y=310: t=(310-56)/266=0.955 → x=388-129.9=258.1. Body at x=258: (2)²/6400 ≈ 0 → y max 310. So the shaft exits around (256, 309). ✓ (Close enough; the shaft passes right through the body's bottom.)

Shaft end: (250, 332) — blade start. Path: "M 388 56 L 252 328". Then the blade "M 252 328 C 230 352 192 364 140 362" with width 30.
Let's check the blade bottom edge near the tip: at (140,362) the round cap → bottom 377 ✓.

Tape on the shaft: points at t=0.08: (388-10.9, 56+21.3) = (377.1, 77.3); t=0.16: (366.2, 98.6); t=0.24: (355.3, 119.8). Perp unit = (0.8896, 0.4548); times 11 → (9.8, 5.0).
Tape1: (367.3, 72.3) → (386.9, 82.3)
Tape2: (356.4, 93.6) → (376.0, 103.6)
Tape3: (345.5, 114.8) → (365.1, 124.8)
Check visibility: the shaft is hidden from t≈0.47 onward; all tape points at t≤0.24 are visible ✓. But wait — is the head covering any of it? Head circle right edge at y=120: (x-256)² = 68² - (120-150)² = 4624-900=3724 → x = 256+61 = 317. Tape3 at x≈355 > 317 ✓ visible.

Now the ear tufts: head top at y=82. Tufts: left triangle (202,102) → (176,44) → (238,84); right (310,102) → (336,44) → (274,84). Hmm, the tufts should be at the head's upper sides. Head circle at y=102: (x-256)²=4624-(150-102=48)²=4624-2304=2320 → x=256±48.2 → 208 and 304. So tuft bases near (208,102) and (304,102). Let's use:
Left tuft: M 208 104 L 180 42 L 244 82 Z
Right tuft: M 304 104 L 332 42 L 268 82 Z
These triangles stick out above the head ✓. Draw before the head so they blend.

Belly: ellipse cx=256 cy=240 rx=54 ry=58 → x 202-310, y 182-298.
Facial disc: within the head (188-324, 82-218). Let's define:
M 256 108
C 286 108 314 122 320 148
C 326 176 308 198 284 208
C 270 214 262 220 256 228
C 250 220 242 214 228 208
C 204 198 186 176 192 148
C 198 122 226 108 256 108 Z
Bottom point (256,228) extends below the head circle (bottom 218) into the body — the body at x=256 extends to y=310, so it's fine (the light shape just continues onto the body a bit). Actually that might look like a long light chin. Let me pull the bottom point to (256, 220).

Hmm, the disc's lower part overlapping the body could look odd — a light "chest" connecting to the belly (which is at y 182-298, light too). Actually the disc bottom at 220 and the belly top at 182 → they overlap and merge into one light shape from the face down to the belly. That's actually fine/nice (owl's white face flowing into a white belly). But the navy between them? The disc and belly overlap in the region y 182-220, x 202-310... the disc at y=200 spans roughly x 190-322 (wider than the belly). So they merge into a big light region covering most of the front. That's typical for owls actually (facial disc + belly). Might be too much light. Let me shrink the disc a bit and keep the belly smaller so there's a navy band between them? Owls often have a dark band between the face and belly. Let's keep the disc bottom at (256, 214) and the belly top at y=182... they still overlap (belly top 182 < 214). Hmm. Let me move the belly down: cy=246 ry=54 → y 192-300. And the disc bottom point at 212. Still overlapping at x around 256 where the disc's bottom region is narrow (the disc at y=200 spans maybe x 200-312). The belly at y=200: half-width = 54*sqrt(1-(46/54)²)=54*sqrt(1-0.725)=54*0.524=28.3 → x 228-284. And the disc at y=200 includes that region (since the disc is light there). So they connect. 

Is that bad? Visually it becomes a light "bib" from the face down through the chest — that's actually a common owl-mascot look (white face + white chest). Fine. But then the chevrons on the belly and the shape... Let me instead make the belly narrower so it's clearly a chest patch: rx=46, cy=248, ry=56 → x 210-302, y 192-304. The disc bottom (256,212) with the disc's lower sides at y=195: the disc spans maybe x 196-316 at y=195. So the disc is wider than the belly at that height → they connect. OK, accept. Or I could add a navy separation... nah, accept it, it will look like a light front. Actually, hmm, wait: if the face disc and belly merge into one large light area, the owl's navy will only be at the sides (wings) and top. That could look nice actually — like a white-faced owl with a white chest, navy wings and back. Yes, that's a good look. Let's go with it but keep the belly chevrons subtle in teal.

Actually, let me reduce the disc so the classic look is preserved: I'll make the disc a "heart" that ends at y=205, and the belly starting at y=200 with rx 44. They'll slightly merge. Fine.

Eyes: centers (226, 154) and (286, 154), r=26.
- White circle r=26 fill #FFFFFF, stroke #061B34 width 4.
- Iris r=15.5 fill #2FC8DE.
- Pupil r=8 fill #061B34.
- Highlight: circle cx=226-8=218, cy=146, r=4.5 fill #FFFFFF. Same for right: (278,146).
Eyes span x 200-252 and 260-312 ✓ inside the disc (192-320) ✓. Gap 8px between the eyes.

Brows: left: M 196 132 Q 224 126 254 148 ; right: M 316 132 Q 288 126 258 148. Stroke #061B34 width 9, linecap round.
Hmm, at y=148 the inner ends are at x=254 and 258, y=148 → they nearly meet at the center above the beak (beak top at ~y=168?). Let's set the beak: M 256 168 L 276 190 L 256 218 L 236 190 Z. Beak top at 168, brows' inner ends at 148. OK, 20px gap ✓.

Wait, the eyes' centers are at y=154 and the brows' inner ends at y=148 — the brows would be just above the eye centers, covering the upper half of the eyes' inner sides. That's the angry look ✓. But the eyes' tops are at y=128 and the brows start at y=132 at the outer edge... the brow curve from (196,132) with control (224,126) to (254,148): at the outer part it's above the eye (eye top 128) — it will overlap the eye's upper-left region. Fine.

Hmm, actually with r=26 eyes and the disc, plus brows, this should look fierce/determined. 

Beak colors: upper #F5AE45, lower #E08A22.
Beak path: M 256 166 L 278 190 L 256 220 L 234 190 Z
- Upper part: M 234 190 L 256 166 L 278 190 L 256 200 Z fill #F5AE45
- Lower part: M 234 190 L 278 190 L 256 220 Z fill #DE8A22
Good.

Wings: 
Body ellipse: cx256 cy226 rx80 ry84 → left edge x=176 at y=226.
Left wing: M 190 178 C 166 212 162 262 180 306 C 196 296 206 270 208 242 C 210 214 202 188 190 178 Z
Right wing (mirror about x=256): M 322 178 C 346 212 350 262 332 306 C 316 296 306 270 304 242 C 302 214 310 188 322 178 Z

Feet: ankles at (232, 306) and (280, 306). Body bottom at x=232: (24)²/6400=0.09 → y = 226+84*sqrt(0.91)=226+80.1=306.1 ✓ perfect, the ankles are right at the body's bottom edge.

Foot toes (fan of 3 capsules), left foot:
<g fill="#F2A33C">
  <circle cx="232" cy="304" r="9"/>  (ankle)
  <rect ... rotated capsules from (232,304)>
</g>
Capsule: <rect x="-5" y="-4" width="10" height="26" rx="5" transform="translate(232 304) rotate(-32)"/> — this creates a capsule from the ankle pointing down-left rotated. Let me define a toe as a capsule starting at the ankle and extending 26px: rect x=-5, y=-3, width=10, height=27, rx=5, with transform translate(ankle) rotate(θ) where θ ∈ {-30, 0, 30}. With rotate(-30), the capsule points down-left; rotate(0) straight down; rotate(30) down-right.

Hmm, but rotate(30) on a rect extending downward: point (0,27) → (-27 sin30, 27 cos30) = (-13.5, 23.4) → down-LEFT. Wait, positive rotation in SVG is clockwise: (x,y) → (x cosθ - y sinθ, x sinθ + y cosθ). For (0,27) with θ=30: (0*0.866 - 27*0.5, 0*0.5+27*0.866) = (-13.5, 23.4) → down-left. And θ=-30 → (13.5, 23.4) → down-right. OK so signs are flipped but symmetric anyway. Toes extend to y ≈ 304+23.4 = 327 ✓ (below the body bottom 310). 

So each foot: ankle circle + 3 toes at θ = -28, 0, 28. Total width ~ 27+10. Toes' bottom at ~327+5=332. Blade top edge near x=232: blade path "M 252 328 C 230 352 192 364 140 362" with width 30 → half 15. At x≈232 (t≈0.22): compute t=0.2: 
(0.8)³=0.512; 3(0.64)(0.2)=0.384; 3(0.8)(0.04)=0.096; 0.008.
x = 0.512*252 + 0.384*230 + 0.096*192 + 0.008*140 = 129+88.3+18.4+1.1 = 236.8
y = 0.512*328 + 0.384*352 + 0.096*364 + 0.008*362 = 167.9+135.2+34.9+2.9 = 340.9
Top edge = 340.9-15 = 325.9 at x=237. And the toes reach y=332 at x≈219-245. So the toes overlap the blade by ~6px. Since the blade is drawn AFTER the feet, the blade covers the toe tips — that actually looks like the owl's feet are behind the stick, i.e., standing behind it. Acceptable? It might look like the feet are cut off. 

Better: raise the feet or lower the blade. Let me lower the blade start: "M 254 336 C 232 358 194 370 142 368". At x≈237: t=0.2 → y = 0.512*336+0.384*358+0.096*370+0.008*368 = 172+137.5+35.5+2.9=347.9; top edge=332.9. Toes bottom 332 → just barely no overlap ✓ (0.9px). Also the shaft end should connect: shaft "M 388 56 L 254 336". Recompute the shaft direction: (-134, 280), length 310.7. Exit point at the body bottom: at y=310: t=(310-56)/280=0.907 → x=388-121.5=266.5. Body at x=266.5: (10.5)²/6400=0.017 → y max = 226+84*0.991=309.3. So the shaft is inside the body until y≈309 at x≈266. Then it emerges and goes to (254,336) ✓ visible segment from (266,309) to (254,336) — short but connects to the blade ✓.

Blade bottom edge at the tip: 368+15=383. Text cap top at ~392 (baseline 432, size 56 → cap height ≈ 0.72*56 = 40 → top = 392) ✓ 9px gap. OK.

Puck: to the left of the blade tip. Blade tip at (142,368) with a round cap → extends to x≈127. Puck center at (94, 362), rx 28, ry 11 → x 66-122, y 351-373. Gap from the blade tip cap (127) = 5px. Good, the puck sits just left of the blade, as if the blade is about to touch it. Hmm, or place the puck so the blade appears to be pushing it: puck center (100, 364) rx 27 ry 11 → right edge 127 touching the blade cap exactly. Nice — looks like the blade is on the puck? Actually the blade tip overlapping the puck would be better. Let's place the puck center at (108, 366) rx 26 ry 10.5 and draw the puck BEFORE the blade so the blade tip overlaps it slightly → looks like the blade is behind/on the puck. Hmm, the blade would cover part of the puck. Let's do: puck first, then blade over it. Puck at (106, 366): spans x 80-132, y 355-377. The blade tip cap covers x 127-157 at y~368. So the blade covers the puck's right edge slightly ✓ looks like the stick is behind/at the puck. Good enough.

Actually simpler: put the puck clearly to the left, not overlapping: center (92, 364), rx 26 → x 66-118; blade tip cap starts at ~127 → 9px gap. That's clean. I'll do a slight overlap for style: center (96,364), rx 27 → 69-123, gap 4. Fine.

Puck rendering:
<g>
 <ellipse cx="96" cy="368" rx="27" ry="11" fill="#061B34"/>
 <ellipse cx="96" cy="363" rx="27" ry="11" fill="#123A5E"/>
 <ellipse cx="96" cy="363" rx="17" ry="6.5" fill="#0E2A4E"/>  (inner ring)
</g>
Hmm, three ellipses might look muddy. Two is enough: bottom dark, top slightly lighter with a thin darker ring? Let's do:
<ellipse cx="96" cy="367" rx="27" ry="11" fill="#0A2038"/>  (side)
<ellipse cx="96" cy="361" rx="27" ry="11" fill="#1B4467"/> (top)
<ellipse cx="96" cy="361" rx="16" ry="6" fill="#0A2038" opacity="0.35"/> (inner marking) — maybe skip.

Keep 2 ellipses.

Text:
<text x="256" y="432" text-anchor="middle" font-family="'Arial Black', 'Arial Bold', Arial, Helvetica, sans-serif" font-weight="900" font-size="56" letter-spacing="2" fill="#0E2A4E">OWAYO</text>

Hmm, single quotes inside a double-quoted attribute are fine.

<text x="256" y="476" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="30" letter-spacing="9" fill="#1B93A8">EULERS</text>

Note: with letter-spacing and text-anchor=middle, the trailing letter-space shifts the text slightly left of center... Actually the trailing space is included in the advance width in most renderers, making the text appear shifted left by half the letter-spacing (4.5px). Minor. I can compensate with x=260. Let's set x="260" for EULERS. Meh, I'll use x=260.

Maybe add a small teal accent: two short horizontal lines flanking "EULERS"? Let's add: <path d="M 60 466 H 108" ...> Hmm, the EULERS text spans about 172px wide → x from 170 to 342. Flanking lines from x=90 to 150 and 362 to 422 at y=468, stroke teal width 4. That could look nice but may clutter. I'll skip; keep clean.

Actually, maybe a nicer touch: a thin teal underline beneath OWAYO? Skip.

Let me double check the belly chevrons' coordinates with the new belly (cx256, cy248, rx44, ry56 → x 212-300, y 192-304):
Row1 at y=232: half-width = 44*sqrt(1-(16/56)²)=44*sqrt(1-0.0816)=44*0.958=42.2 → x 214-298. Chevron: M 220 228 L 238 242 L 256 228 L 274 242 L 292 228. Stroke #7FD3E3? Let's use a teal #56C4D8, width 5, opacity maybe 0.9. Hmm, on a light belly, use a soft teal #6FCBDC.
Row2 at y=258: half-width = 44*sqrt(1-(10/56)²)=44*0.984=43.3 → M 218 254 L 237 268 L 256 254 L 275 268 L 294 254.
Row3 at y=284: half-width = 44*sqrt(1-(36/56)²)=44*sqrt(1-0.413)=44*0.766=33.7 → x 222-290: M 226 280 L 241 293 L 256 280 L 271 293 L 286 280.
Good. Stroke linecap round, linejoin round, fill none, width 5.

Hmm, wait: the belly is quite narrow (88 wide). Combined with the face disc merging, the front is light. OK.

Now, is the stick's visible upper-right segment too disconnected? It goes from (388,56) to about (324,181) — about 148px of visible cyan stick behind the owl's right shoulder, then it disappears. And the blade appears at the bottom left. I think it reads fine.

Hmm, one more consideration: maybe add a subtle dark outline around the whole owl silhouette so it holds together on a white background? The navy shape on white is fine without an outline.

Let me also double check the facial disc coordinates vs the head circle (cx256 cy150 r68 → x 188-324, y 82-218):
Disc: top at y=108 (inside ✓ since the head top is 82), sides at x=192 and 320 at y≈148 — the head at y=148 spans x 188-324 ✓ (the disc is just inside). Good.
Disc bottom point (256, 212) — the head bottom is 218, so the disc's bottom point is inside the head ✓. But then the disc doesn't merge with the belly! The disc ends at 212, the belly starts at 192 → they overlap in y 192-212 ✓ so they DO merge (the belly's top region at y 192-212 is light and the disc's lower region is light, and they overlap around x 228-284). Actually wait: at y=200, the disc spans... the disc path: at y=200 the lower curve is between (284,208)→(256,212) region and the left mirror. Let's see, the disc's bottom tip is at (256,212) and the sides come down to (284,208)/(228,208) with control points (308,198)... Actually the disc's boundary at y=200: on the right side, the curve from (320,148) via C to (284,208): roughly x≈300 at y=200. So the disc at y=200 spans about x 212-300. The belly at y=200 spans x≈228-284 (computed: half-width = 44*sqrt(1-(48/56)²)=44*sqrt(1-0.735)=44*0.515=22.7 → x 233-279). So both are light in the overlapping region → they merge into a continuous light shape ✓. Between y=212 (disc tip) and the belly, everything is light around the center. So the owl's front is one big light region from the face down to the belly — like a white chest. Fine, looks good.

Hmm, but is it too much light? The navy frame: head sides, wings, top. It's fine.

Let me now also verify the eyes are within the disc: eyes at (226,154) r26 → x 200-252; the disc at y=154 spans about x 192-320 ✓.

Let me write out the final SVG.

Also add a subtle teal "collar" or shoulder accent? Not needed.

One more element: maybe add small teal feather accents on the wings (2 short lines). Let's add on the left wing: <path d="M 186 210 C 176 236 176 268 186 292" stroke="#2FC8DE" stroke-width="4" fill="none" opacity="0.8"/> — an accent line following the wing's inner edge. Similarly mirrored on the right: M 326 210 C 336 236 336 268 326 292. Nice subtle detail. Let's include.

Wait, the wings are darker navy (#071B34) on a navy body (#0E2A4E) — subtle. Maybe make the wings a bit lighter than the body instead, or add a teal edge. Let's make: body/head #0E2A4E, wings #071B34 with a teal accent line ✓.

Let me finalize the colors:
- #0E2A4E navy (body, head, text)
- #071B34 dark navy (tufts, wings, outlines, brows, pupils)
- #EAF4F9 ice white (belly, face disc)
- #FFFFFF white (eye whites, highlights, tape)
- #2FC8DE bright cyan (stick, irises)
- #56C4D8 / #6FCBDC soft teal (chevrons)
- #F5AE45 / #DE8A22 orange (beak, talons)
- #1B4467 / #0A2038 puck

Text "EULERS" color: #1B93A8 (readable teal).

Let me write the code.

Also, should I add a slight "no background" note in a comment? I could add a comment <!-- Kein Hintergrund: transparent -->. Fine.

Final check on the text font: 'Arial Black' may not exist everywhere; fallback Arial with font-weight 900. Use font-family="Arial Black, Arial, Helvetica, sans-serif" — unquoted names with spaces are OK in SVG attribute values? Technically CSS font-family with unquoted multi-word names is allowed if each identifier is a valid identifier sequence; "Arial Black" unquoted is acceptable per CSS (font-family allows unquoted strings composed of identifiers). Safer to quote: font-family="'Arial Black', Arial, Helvetica, sans-serif". Single quotes inside a double-quoted XML attribute are valid.

Let me write the document.

Also consider adding `<style>` — no need.

Let me assemble:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-labelledby="owTitle owDesc">
  <title id="owTitle">Owayo Eulers – Eishockey-Logo</title>
  <desc id="owDesc">Eule mit Eishockeyschläger und Puck, darunter der Schriftzug OWAYO EULERS. Transparenter Hintergrund.</desc>

  <!-- ================= SCHLÄGER (hinter der Eule) ================= -->
  <g fill="none" stroke-linecap="round">
    <path d="M388 56 L254 336" stroke="#071B34" stroke-width="28"/>
    <path d="M388 56 L254 336" stroke="#2FC8DE" stroke-width="19"/>
    <g stroke="#EAF4F9" stroke-width="7">
      <path d="M367.3 72.3 L386.9 82.3"/>
      <path d="M356.4 93.6 L376 103.6"/>
      <path d="M345.5 114.8 L365.1 124.8"/>
    </g>
  </g>

  <!-- ================= OHREN / FEDERHÖRNER ================= -->
  <g fill="#071B34">
    <path d="M208 104 L180 42 L244 84 Z"/>
    <path d="M304 104 L332 42 L268 84 Z"/>
  </g>

  <!-- ================= KÖRPER + KOPF ================= -->
  <circle cx="256" cy="150" r="68" fill="#0E2A4E"/>
  <ellipse cx="256" cy="226" rx="80" ry="84" fill="#0E2A4E"/>

  <!-- Bauch -->
  <ellipse cx="256" cy="248" rx="44" ry="56" fill="#EAF4F9"/>
  <g fill="none" stroke="#6FCBDC" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M220 228 L238 242 L256 228 L274 242 L292 228"/>
    <path d="M218 254 L237 268 L256 254 L275 268 L294 254"/>
    <path d="M226 280 L241 293 L256 280 L271 293 L286 280"/>
  </g>

  <!-- Flügel -->
  <g fill="#071B34">
    <path d="M190 178 C166 212 162 262 180 306 C196 296 206 270 208 242 C210 214 202 188 190 178 Z"/>
    <path d="M322 178 C346 212 350 262 332 306 C316 296 306 270 304 242 C302 214 310 188 322 178 Z"/>
  </g>
  <g fill="none" stroke="#2FC8DE" stroke-width="4" stroke-linecap="round" opacity="0.75">
    <path d="M188 206 C177 234 177 270 186 296"/>
    <path d="M324 206 C335 234 335 270 326 296"/>
  </g>

  <!-- Füße -->
  <g fill="#F2A33C">
    <circle cx="232" cy="304" r="10"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(232 304) rotate(-28)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(232 304)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(232 304) rotate(28)"/>
    <circle cx="280" cy="304" r="10"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(280 304) rotate(-28)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(280 304)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(280 304) rotate(28)"/>
  </g>
```

Hmm, the toes rotate(-28) etc. — with rect y from -3 to 24, rotating around the ankle. The toe tips: (0,24) rotated -28 → (24 sin28, 24 cos28) = (11.3, 21.2) → down-right; rotate(28) → (-11.3, 21.2) down-left. So the fan spans x from 232-11 to 232+11 ✓ and down to y≈328 ✓.

Continue:

```
  <!-- PUCK -->
  <g>
    <ellipse cx="96" cy="368" rx="27" ry="11" fill="#0A2038"/>
    <ellipse cx="96" cy="362" rx="27" ry="11" fill="#1B4467"/>
  </g>

  <!-- KNKAVE / SCHLÄGERBLATT (vor dem Körper) -->
  <g fill="none" stroke-linecap="round">
    <path d="M254 336 C232 358 194 370 142 368" stroke="#071B34" stroke-width="31"/>
    <path d="M254 336 C232 358 194 370 142 368" stroke="#2FC8DE" stroke-width="22"/>
  </g>
```

Hmm wait, the blade should connect to the shaft: the shaft ends at (254,336) and the blade starts there ✓.

But note the blade's dark outline width 31 vs the shaft's 28 — a slight step, fine.

Tape on the blade tip? Let's add white tape bands near the blade tip for detail:
Perpendicular to the blade at the tip: the blade direction near the end is roughly from (194,370)→(142,368) i.e., mostly horizontal-left, so the perp is vertical. Tape bands: vertical short lines at x=170, 182, 194 across the blade (height ~22). 
<path d="M176 358 L176 378" ...>? The blade centerline at x≈176: let's compute t: the cubic P0(254,336) P1(232,358) P2(194,370) P3(142,368). At t=0.6: 
(0.4)³=0.064; 3(0.16)(0.6)=0.288; 3(0.4)(0.36)=0.432; 0.216.
x=0.064*254+0.288*232+0.432*194+0.216*142 = 16.3+66.8+83.8+30.7=197.6
y=0.064*336+0.288*358+0.432*370+0.216*368=21.5+103.1+159.8+79.5=363.9
At t=0.75: (0.25)³=0.0156; 3(0.0625)(0.75)=0.1406; 3(0.25)(0.5625)=0.4219; 0.4219.
x=0.0156*254+0.1406*232+0.4219*194+0.4219*142=4+32.6+81.8+59.9=178.3
y=0.0156*336+0.1406*358+0.4219*370+0.4219*368=5.2+50.3+156.1+155.3=366.9
At t=0.9: (0.1)³=0.001;3(0.01)(0.9)=0.027;3(0.1)(0.81)=0.243;0.729.
x=0.001*254+0.027*232+0.243*194+0.729*142=0.25+6.3+47.1+103.5=157.2
y=0.001*336+0.027*358+0.243*370+0.729*368=0.34+9.7+89.9+268.3=368.2

Tape bands at t=0.6 (197.6,363.9), t=0.75 (178.3,366.9), t=0.9 (157.2,368.2). Perp direction: at t=0.6 the tangent ≈ derivative; roughly the blade direction is leftward and slightly down. Perp ≈ (small, ±1) mostly vertical, tilted. For simplicity, draw tape as short segments tilted: at (197.6,363.9): from (196,354) to (199,374) — nearly vertical, half-length 10 (blade half-width 11). Let's just draw them as vertical-ish lines with width 6:
<path d="M198 354 L196 374"/>
<path d="M179 357 L177 377"/>
<path d="M158 358 L156 378"/>
Stroke #EAF4F9 width 6, linecap butt (to stay inside the blade) — with butt caps and the blade's inner stroke width 22 (half 11), a line of half-length 10 stays inside ✓.

Hmm, the blade's inner cyan region: half-width 11, and the tape lines extend ±10 vertically from the centerline — but the blade is tilted, so the perpendicular half-width in the vertical direction is 11/cos(angle). Near the tip the blade is nearly horizontal → the vertical extent is ~11 ✓. Near the start (254,336) the blade is more vertical. Our tapes are at t≥0.6 where it's fairly horizontal ✓.

That's a nice detail. But careful: the tape at t=0.9 (157,368) is close to the tip (142,368) whose round cap extends to x≈131 (half-width 11 + ...). Actually the round cap adds radius 15.5 (outer stroke 31) → the tip's outer boundary reaches x=142-15.5=126.5, and the inner cyan reaches 142-11=131. The tape at x=156-158 is fine ✓.

Then the puck at cx=96: the blade's outer tip boundary is at x≈126.5 → gap of 126.5-123 = 3.5px from the puck's right edge (96+27=123) ✓ good.

Now the face, eyes, brows, beak:

```
  <!-- Gesichtsscheibe -->
  <path d="M256 108 C286 108 314 122 320 148 C326 176 308 198 284 208 C270 214 262 220 256 212 C250 220 242 214 228 208 C204 198 186 176 192 148 C198 122 226 108 256 108 Z" fill="#EAF4F9"/>
```
Hmm, the bottom-center: I wrote "C270 214 262 220 256 212" then "C250 220 242 214 228 208" — this creates a notch/dip at the center. Let me simplify: make the disc bottom a smooth point:
M 256 108
C 288 108 316 122 322 148
C 328 178 306 202 280 210
C 270 213 260 216 256 220
C 252 216 242 213 232 210
C 206 202 184 178 190 148
C 196 122 224 108 256 108 Z
Bottom tip at (256,220) ✓.

Eyes:
```
  <g>
    <circle cx="226" cy="154" r="26" fill="#FFFFFF" stroke="#071B34" stroke-width="4"/>
    <circle cx="286" cy="154" r="26" fill="#FFFFFF" stroke="#071B34" stroke-width="4"/>
    <circle cx="226" cy="154" r="15" fill="#2FC8DE"/>
    <circle cx="286" cy="154" r="15" fill="#2FC8DE"/>
    <circle cx="226" cy="154" r="7.5" fill="#071B34"/>
    <circle cx="286" cy="154" r="7.5" fill="#071B34"/>
    <circle cx="220" cy="147" r="4" fill="#FFFFFF"/>
    <circle cx="280" cy="147" r="4" fill="#FFFFFF"/>
  </g>
```
Hmm, the highlight at (220,147) overlaps the pupil (r 7.5 centered 226,154 → the pupil spans 218.5-233.5, 146.5-161.5). The highlight at (220,147) r4 spans 216-224, 143-151 → partially over the pupil and iris. It's a typical highlight. Maybe move to (221,148) r 3.5. Fine.

Brows:
```
  <g fill="none" stroke="#071B34" stroke-width="9" stroke-linecap="round">
    <path d="M194 130 Q222 124 254 148"/>
    <path d="M318 130 Q290 124 258 148"/>
  </g>
```
Hmm, the brows will overlap the eyes' tops (eyes top y=128). At x=226 the left brow: the quadratic from (194,130) control (222,124) to (254,148): at t=0.5 → point = 0.25*(194,130)+0.5*(222,124)+0.25*(254,148) = (48.5+111+63.5, 32.5+62+37) = (223, 131.5). So the brow passes over (223,131.5), which is inside the eye circle (center (226,154) r26 → the top is at 128). So the brow covers the eye's top sliver with a 9px-wide stroke → the eye's visible white starts ~y=136. That gives the fierce squint ✓.

Beak:
```
  <path d="M234 190 L256 166 L278 190 L256 200 Z" fill="#F5AE45"/>
  <path d="M234 190 L278 190 L256 220 Z" fill="#DE8A22"/>
```
Hmm, the upper beak shape: a quad from (234,190) up to (256,166) to (278,190) to (256,200). Good.

Text:
```
  <text x="256" y="432" text-anchor="middle" font-family="'Arial Black', 'Arial Bold', Arial, Helvetica, sans-serif" font-weight="900" font-size="56" letter-spacing="2" fill="#0E2A4E">OWAYO</text>
  <text x="260" y="476" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="30" letter-spacing="9" fill="#1B93A8">EULERS</text>
```

Maybe also add small teal accent dots/stars beside EULERS? Let's add two small cyan diamonds at the sides:
<path d="M118 466 l10 -8 l10 8 l-10 8 z" fill="#2FC8DE"/> Hmm. The EULERS text width: 6 chars * ~0.62*30 = 112 + letter-spacing 9*6=54 → ~166 → spans x from ~173 to 339 (with x=260 center, roughly 177-343). Accent marks at x≈140 and 372, y≈466:
<circle cx="146" cy="466" r="5" fill="#2FC8DE"/> and <circle cx="374" cy="466" r="5" fill="#2FC8DE"/>. That's a nice touch. But if the font renders wider, the dots might collide. Let's place them further: 130 and 382. EULERS half-width ~83 → edges at 177 and 343 → dots at 140 and 380 give ~37px clearance ✓.

Hmm, but if 'Arial Black' isn't available, the fallback Arial bold would render "OWAYO" at ~5*0.72*56=202px — fine either way.

Let me double check that the OWAYO text doesn't collide with the blade: OWAYO baseline 432, cap top ≈ 432-40=392. The blade's lowest point: the outer stroke at the tip (142,368) + 15.5 → 383.5, and along the curve the lowest outer edge is around y=370+15.5=385.5 near x=190. Text top at 392 → 6px clearance. Tight but OK. Let me move the text down slightly: OWAYO baseline 436, EULERS baseline 480, dots at y=470. Bottom margin 32 ✓.

Also check: does the puck (bottom edge 368+11=379) conflict with the text? The text's cap top is 396, and the puck is at x 69-123 where the text "OWAYO" starts around x=155 → no conflict anyway ✓.

Now let me double-check the wing accent lines are inside the wings: left wing path spans x 162-210ish, y 178-306. The accent "M188 206 C177 234 177 270 186 296" — stays within ✓ roughly.

One issue: the wings are drawn after the body but the left wing's outer edge (x=162) vs the body's left edge (176) — the wing sticks out 14px ✓ good.

Another check: the ear tufts — the left tuft triangle (208,104),(180,42),(244,84). Is this a sensible tuft shape? The base from (208,104) to (244,84) lies on the head's upper-left, and the tip at (180,42) points up-left ✓. The right tuft mirrored: (304,104),(332,42),(268,84) ✓.

Now, the head circle is drawn after the tufts, so the tuft bases get covered ✓.

Let me also verify the stick's top: (388,56) with an outline width 28 and round cap → the topmost point ≈ 56-14 = 42 ✓ within the canvas, and x up to 388+14=402 ✓.

Let me assemble the final SVG and double check syntax.

Also, I might add a subtle "shadow" — no, keep it flat.

One more consideration: The requirement said the background should be monochromatic, preferably none. I'll keep it transparent and mention in the <desc>.

Let me write the final answer.

Final SVG:

I'll organize with comments. Let me write it out fully and carefully check each path.

Also note: for the `<rect>` with transform translate+rotate in the feet, the rect coordinates are local. Fine.

Let me write:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-labelledby="owTitel owBeschreibung">
  <title id="owTitel">Owayo Eulers – Eishockey-Logo</title>
  <desc id="owBeschreibung">Flaches Logo einer Eule mit Eishockeyschläger und Puck, darunter der Schriftzug OWAYO EULERS. Kein Hintergrund (transparent).</desc>

  <!-- Schläger: Schaft hinter der Eule -->
  <g fill="none" stroke-linecap="round">
    <path d="M388 56 L254 336" stroke="#071B34" stroke-width="28"/>
    <path d="M388 56 L254 336" stroke="#2FC8DE" stroke-width="19"/>
    <g stroke="#EAF4F9" stroke-width="7" stroke-linecap="butt">
      <path d="M367.3 72.3 L386.9 82.3"/>
      <path d="M356.4 93.6 L376 103.6"/>
      <path d="M345.5 114.8 L365.1 124.8"/>
    </g>
  </g>
  ...
```

I think we're good. Let me write the complete final document.

Double-check the blade group is drawn after the feet and puck.

Also the puck: should it be drawn before the blade? Yes, I said puck then blade. Order: feet → puck → blade.

Let me finalize.

One last visual sanity check on proportions: head r=68 at cy=150; body rx=80 ry=84 at cy=226. The body is wider than the head ✓ (owl-like). Total owl width 176-336 = 160; height from the tuft tips (42) to the feet (330) ≈ 288. The stick extends from (388,56) to the blade tip (142,368) → diagonally across the composition ✓ nice.

Text at 436/480. Total composition height 42-490. Balanced ✓.

Write it out.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-labelledby="owTitel owBeschreibung">
  <title id="owTitel">Owayo Eulers – Eishockey-Logo</title>
  <desc id="owBeschreibung">Flaches Logo: eine Eule mit Eishockeyschläger und Puck, darunter der Schriftzug OWAYO EULERS. Kein Hintergrund (vollständig transparent).</desc>

  <!-- ================= SCHLÄGER (Schaft hinter der Eule) ================= -->
  <g fill="none" stroke-linecap="round">
    <path d="M388 56 L254 336" stroke="#071B34" stroke-width="28"/>
    <path d="M388 56 L254 336" stroke="#2FC8DE" stroke-width="19"/>
    <!-- Griffband -->
    <g stroke="#EAF4F9" stroke-width="7" stroke-linecap="butt">
      <path d="M367.3 72.3 L386.9 82.3"/>
      <path d="M356.4 93.6 L376 103.6"/>
      <path d="M345.5 114.8 L365.1 124.8"/>
    </g>
  </g>

  <!-- ================= FEDERHÖRNER ================= -->
  <g fill="#071B34">
    <path d="M208 104 L180 42 L244 84 Z"/>
    <path d="M304 104 L332 42 L268 84 Z"/>
  </g>

  <!-- ================= KOPF UND KÖRPER ================= -->
  <circle cx="256" cy="150" r="68" fill="#0E2A4E"/>
  <ellipse cx="256" cy="226" rx="80" ry="84" fill="#0E2A4E"/>

  <!-- Brust -->
  <ellipse cx="256" cy="248" rx="44" ry="56" fill="#EAF4F9"/>
  <g fill="none" stroke="#6FCBDC" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M220 228 L238 242 L256 228 L274 242 L292 228"/>
    <path d="M218 254 L237 268 L256 254 L275 268 L294 254"/>
    <path d="M226 280 L241 293 L256 280 L271 293 L286 280"/>
  </g>

  <!-- ================= FLÜGEL ================= -->
  <g fill="#071B34">
    <path d="M190 178 C166 212 162 262 180 306 C196 296 206 270 208 242 C210 214 202 188 190 178 Z"/>
    <path d="M322 178 C346 212 350 262 332 306 C316 296 306 270 304 242 C302 214 310 188 322 178 Z"/>
  </g>
  <g fill="none" stroke="#2FC8DE" stroke-width="4" stroke-linecap="round" opacity="0.7">
    <path d="M188 206 C177 234 177 270 186 296"/>
    <path d="M324 206 C335 234 335 270 326 296"/>
  </g>

  <!-- ================= FÜSSE / KRALLEN ================= -->
  <g fill="#F2A33C">
    <circle cx="232" cy="304" r="10"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(232 304) rotate(-28)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(232 304)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(232 304) rotate(28)"/>
    <circle cx="280" cy="304" r="10"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(280 304) rotate(-28)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(280 304)"/>
    <rect x="-5" y="-3" width="10" height="27" rx="5" transform="translate(280 304) rotate(28)"/>
  </g>

  <!-- ================= PUCK ================= -->
  <g>
    <ellipse cx="96" cy="368" rx="27" ry="11" fill="#0A2038"/>
    <ellipse cx="96" cy="362" rx="27" ry="11" fill="#1B4467"/>
  </g>

  <!-- ================= SCHLÄGERBLATT (vor dem Körper) ================= -->
  <g fill="none" stroke-linecap="round">
    <path d="M254 336 C232 358 194 370 142 368" stroke="#071B34" stroke-width="31"/>
    <path d="M254 336 C232 358 194 370 142 368" stroke="#2FC8DE" stroke-width="22"/>
    <g stroke="#EAF4F9" stroke-width="6" stroke-linecap="butt">
      <path d="M198 354 L196 374"/>
      <path d="M179 357 L177 377"/>
      <path d="M158 358 L156 378"/>
    </g>
  </g>

  <!-- ================= GESICHT ================= -->
  <path d="M256 108 C288 108 316 122 322 148 C328 178 306 202 280 210 C270 213 260 216 256 220 C252 216 242 213 232 210 C206 202 184 178 190 148 C196 122 224 108 256 108 Z" fill="#EAF4F9"/>

  <!-- Augen -->
  <g>
    <circle cx="226" cy="154" r="26" fill="#FFFFFF" stroke="#071B34" stroke-width="4"/>
    <circle cx="286" cy="154" r="26" fill="#FFFFFF" stroke="#071B34" stroke-width="4"/>
    <circle cx="226" cy="154" r="15" fill="#2FC8DE"/>
    <circle cx="286" cy="154" r="15" fill="#2FC8DE"/>
    <circle cx="226" cy="154" r="7.5" fill="#071B34"/>
    <circle cx="286" cy="154" r="7.5" fill="#071B34"/>
    <circle cx="220" cy="147" r="3.6" fill="#FFFFFF"/>
    <circle cx="280" cy="147" r="3.6" fill="#FFFFFF"/>
  </g>

  <!-- Entschlossene Augenbrauen -->
  <g fill="none" stroke="#071B34" stroke-width="9" stroke-linecap="round">
    <path d="M194 130 Q222 124 254 148"/>
    <path d="M318 130 Q290 124 258 148"/>
  </g>

  <!-- Schnabel -->
  <path d="M234 190 L256 166 L278 190 L256 200 Z" fill="#F5AE45"/>
  <path d="M234 190 L278 190 L256 220 Z" fill="#DE8A22"/>

  <!-- ================= SCHRIFTZUG ================= -->
  <text x="256" y="436" text-anchor="middle" font-family="'Arial Black', Arial, Helvetica, sans-serif" font-weight="900" font-size="56" letter-spacing="2" fill="#0E2A4E">OWAYO</text>
  <text x="260" y="480" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="30" letter-spacing="9" fill="#1B93A8">EULERS</text>
  <circle cx="140" cy="470" r="5" fill="#2FC8DE"/>
  <circle cx="380" cy="470" r="5" fill="#2FC8DE"/>
</svg>
```
