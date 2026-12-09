# inkling-2-mini - logo-owayo-eulers (2026-12-09T20:55:45)

## Antwort (9734 Tokens, 78.268 s, Ende: stop)

### Denkphase

The user wants a logo for an ice hockey team called "Owayo Eulers". The logo should contain an owl and ice hockey sticks. The team name is "Owayo Eulers". The background of the logo should be solid color, best it has no background at all.

I need to answer with exactly one complete SVG document in a code block. No external resources, no scripts.

Let me design an owl with crossed hockey sticks behind it. "Owayo Eulers" - Eulers suggests mathematics/Euler theme, maybe the owl has some mathematical elements (like π, or Euler's formula in eyes?). Owl with lightning? Let's do a stylized owl in a badge/circle, with two crossed hockey sticks behind it.

Design considerations:
- No background rectangle (transparent background). Maybe a circle badge? The user said background should be solid or none. I'll use no background — just the emblem. Maybe a subtle circle outline as badge design is acceptable as part of the logo, but "kein Hintergrund" suggests none. I'll avoid background rectangles; a circular ring could be considered part of logo design. I'll keep it minimal: owl + crossed hockey sticks + team name text? Text in SVG is fine (uses fonts, that's okay, no external resources). Team name "OWAYO EULERS" could be in text below. Fonts depend on viewer; using generic sans-serif is fine.

Let me craft the SVG:

Canvas 800x800. Center 400,380.

Crossed hockey sticks: two sticks crossing in X behind owl. Hockey stick shape: shaft (long narrow rectangle) with a curved blade at the end. I can draw each stick as a path.

Stick design (vertical, then rotate):
- Shaft: from y=120 to y=600, width ~14.
- Blade: curved hook at bottom: from (0,600) curving horizontally.

I'll define a group for a stick, then place two rotated copies (e.g., rotate(30) and rotate(-30) around center 400,400).

Stick path (centered at x=0, along vertical axis):
```
path d="M -7 -270 L 7 -270 L 7 180 Q 7 210 -8 218 L -70 228 Q -78 228 -78 220 L -78 206 Q -78 198 -70 198 L -7 188 Z"
```
Hmm, let me think more carefully. Simpler: shaft as a rounded rect from top to near the blade, blade as a curved shape.

Let me define stick in local coordinates centered at (400,400)? Easier: define stick group at origin with shaft along y-axis:

```
<g id="stick">
  <rect x="-6" y="-260" width="14" height="330" rx="7"/>
  <path d="M -6 70 L 8 70 L 8 118 Q 8 150 -18 154 L -64 158 Q -76 158 -76 152 L -76 132 Q -76 124 -66 124 L -6 122 Z"/>
</g>
```
Hmm, blade shape: hockey stick blade is a long flat-ish hook. Let me make: shaft down to y=60, then blade extends horizontally to the left from bottom of shaft: a curved band.

Path for blade:
```
M -7 60 
L 7 60 
L 7 96 
Q 7 120 -14 122 
L -66 122 
Q -78 122 -78 132 
L -78 138 
Q -78 146 -70 146 
L -14 146 
Q 7 146 7 122? 
```
This is getting messy. Let me simplify with a cleaner approach: draw the blade as a thick curved line using stroke:

```
<path d="M 0 60 L 0 118 Q 0 150 -34 150 L -72 150" stroke-width="26" fill="none" stroke-linecap="round"/>
```
With round linecap, that gives a hooked blade. Combined with shaft rect, looks like a hockey stick. The shaft rect: x=-8, y=-250, width=16, height=330 → bottom at y=80. Then blade path from y=80... Actually make shaft bottom at 120: height 370 → y from -250 to 120. Then blade path: M 0 80 L 0 110 Q 0 148 -40 148 L -78 148, stroke-width 26. The round cap at top of blade overlaps shaft nicely.

Then two sticks: one rotate(-28, 400, 400), other rotate(28, 400, 400)? Actually rotate around the owl center so sticks cross. Stick length spans from y=-250 to y=148 in local coords; if placed at translate(400,400), shaft top at 150, blade bottom at 548. Rotate ±28° around (400,400). Good.

Colors: hockey sticks in one color, owl in another. Nice combo: deep navy/black with gold/amber owl, on transparent. Maybe hockey sticks white/ice-blue with gold? Owl in warm amber/brown with gold accents. Let's do: sticks dark charcoal (#1f2430) with ice blue accents? Or sticks gold, owl navy? Owl black with gold eyes; sticks light gray/steel with ice-blue shafts.

Let me pick palette:
- Owl: #2b2f3a (dark slate) body with #f5c542 (gold) chest pattern, eyes white with gold irises.
- Sticks: #e8edf4 (ice white) with gold blades? Or sticks dark #1c1f26 with gold. Sticks behind owl: dark charcoal with cyan skate-like blade. I'll do sticks in soft ice-blue (#bfe3ff) shafts with navy blades? Hmm.

Maybe a classic sports logo look: dark navy circle ring as badge edge? User said no background; a ring is part of logo. "Der Hintergrund des Logos soll einfarbig sein, am besten besitzt das Logo gar keinen Hintergrund." — prefer no background at all. So no circle background. Just the emblem.

Text: "OWAYO EULERS" below, with maybe stars. Text in SVG using font-family="Georgia, serif" or sans-serif. Text is fine.

Owl design:
- Body: ellipse/teardrop. 
- Belly: lighter ellipse with feather arcs.
- Head: two ear tufts.
- Eyes: large circles (gold), white? Classic owl: big white eye disks, dark pupils, gold ring.
- Beak: small triangle.
- Wings: side shapes.
- Feet maybe hidden.

Let me construct owl centered at (400, 380).

Body: path like a rounded triangle/teardrop:
```
M 400 190 
C 470 190 520 260 520 360 
C 520 470 470 560 400 560 
C 330 560 280 470 280 360 
C 280 260 330 190 400 190 Z
```
Ear tufts: from head top sides: paths at (330,210) and (470,210) triangles:
```
M 315 225 L 300 150 L 360 190 Z (left)
M 485 225 L 500 150 L 440 190 Z (right)
```
Eyes: circles at (345,300) and (455,300), r=38 white/gold; pupils r=16 dark with small shine dot.
Beak: triangle at (400,350): path M 385 335 L 415 335 L 400 375 Z.
Belly: ellipse at (400,470) rx=70 ry=80 filled gold/cream, with feather scallops: rows of small arcs.
Wings: side ellipses rotated, darker shade: left wing ellipse at (285,420) rotate(20), right at (515,420) rotate(-20).
Talons at bottom: small feet at (360,565) and (440,565): little triangles/lines.

Text: "OWAYO EULERS" at y=640-700, letter-spaced, fill gold or navy. Also maybe "EST. 2024" or "EST.EULER"—keep simple: "OWAYO EULERS" and a small line "EST. EULER" maybe not. Just name. Maybe add small stars either side of text. Keep tasteful.

Since background is transparent, use colors that pop: dark navy owl (#232a38), gold belly (#f2b73a), white eyes. Sticks: ice blue (#d9ecff) with gold blades? Hockey sticks often black/white. Let's do stick shafts in #c7d2e0 (silver) with dark navy blades. Or gold shafts with dark blades. I'll do: shaft stroke #f4f7fb (white-ish), blade stroke #f2b73a (gold). Add darker outline? Could add stroke="#1a1e27" width to give definition. Sticks behind owl so outlines matter less.

Also, maybe add a subtle ice puck at bottom? Not asked. Could add small puck under owl for hockey flair. Keep minimal but nice: a puck at bottom center above text? Might clutter. I'll add small puck: rounded rect ellipse at (400,610)? The text is there. Skip puck, or include tiny puck between owl and text — small shape. Let's include a small hockey puck above the text line as a divider? Actually put a tiny puck at bottom center below text? Hmm. Keep clean: name + two small stars.

Let me also think about the sticks' rotation: sticks crossed behind owl. Stick length ~410, rotated ±30°. Top tips at y≈150 and bottom blades at y≈560 area, crossing behind owl body which spans 190–560. Owl body covers the cross. Blade ends visible at bottom sides: after rotation ±30°, the blade (local bottom, y≈150) swings to x offset: for rotate(30°) around (400,400): point (400,548) → offset from center (0,148) rotated 30°: x' = -sin30*148? Rotation of vector (0,148) by 30°: (0*cos30 - 148*sin30, 0*sin30 + 148*cos30) = (-74, 128) → new point (326, 528). Blade extends horizontally to local x=-78 → after rotation moves further. Fine, visible below-left. Similarly other stick. Good — crossed under owl with blades peeking at bottom. Shaft tops at (400,150) rotated: vector (0,-250) rotated 30° → (125? compute: x' = 0*cos30 - (-250)*sin30 = 125, y' = 0*sin30 + (-250)*cos30 = -216.5) → (525, 183.5). Visible at top right. 

Owl drawn over sticks fully covers center. Good.

Text: two lines? "OWAYO" big, "EULERS" smaller? Or one line "OWAYO EULERS". Font size ~46, letter-spacing 6. Width check: 13 chars * (46*0.6+6) ≈ 13*33.6 ≈ 437px. Fits in 800 width. Good. y=665.

Stars: small 4-point sparkle at (250,655) and (550,655).

Also maybe add subtle math motif: "e" or π in owl chest? The name Eulers — maybe belly feathers with a π symbol? Could be cute: put "π" small on belly? Might look odd. Alternatively small Euler spiral? Keep belly feather scallops.

Owl belly feather arcs: rows of scallops: e.g., 3 rows each with 3-4 small arc paths (semi-circles). I'll draw with paths like "M x y a 10 10 0 0 1 20 0" (arc). Simplify: small chevron arcs.

Let me write coordinates concretely.

SVG structure:
```
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">
  <defs>
    <g id="stick"> ... </g>
  </defs>
  <use href="#stick" transform="translate(400 400) rotate(-30)"/>
  <use href="#stick" transform="translate(400 400) rotate(30)"/>
  owl group
  text
</svg>
```
Note: use href works in modern browsers; for safety include xlink:href? xlink deprecated but safe to add both? xmlns:xlink... "No external resources" — using internal defs fine. I'll use href (SVG2) — widely supported. Could also just duplicate the group to avoid xlink issues entirely. Safer: draw sticks as two explicit groups. Slightly more verbose but robust. I'll duplicate.

Stick local design (origin at center where it'll be translated, shaft vertical):
```
<g>
  <rect x="-9" y="-255" width="18" height="345" rx="9" fill="#eef3f8" stroke="#15202e" stroke-width="4"/>
  <path d="M 0 78 L 0 118 Q 0 150 -38 150 L -80 150" fill="none" stroke="#f2b73a" stroke-width="30" stroke-linecap="round"/>
  <path d="M 0 78 L 0 118 Q 0 150 -38 150 L -80 150" fill="none" stroke="#15202e" stroke-width="34" stroke-linecap="round" opacity? 
```
Hmm, to give outline, draw dark thicker stroke first, then gold thinner:
```
<path d="M 0 78 L 0 120 Q 0 150 -36 150 L -78 150" stroke="#15202e" stroke-width="32" fill="none" stroke-linecap="round"/>
<path d="M 0 78 L 0 120 Q 0 150 -36 150 L -78 150" stroke="#f2b73a" stroke-width="22" fill="none" stroke-linecap="round"/>
```
Shaft with outline: dark rect x=-13 y=-255 width=26 height=340 rx=13 fill dark; inner rect x=-8 y=-255... simpler: rect dark x=-11 y=-255 width=22 height=235 rx=11 (from -255 to -20), plus white rect x=-8 y=-255 width=16 height=235? Then blade overlaps bottom. Shaft from -255 down to 90: height 345. Dark outline: <rect x="-13" y="-255" width="26" height="350" rx="13" fill="#15202e"/>; inner: <rect x="-9" y="-252" width="18" height="344" rx="9" fill="#eef3f8"/>. Then blade at bottom overlaps. Blade vertical span from y=78 to 150; shaft ends 95 — good overlap.

Top of stick: add a small knob? Round cap is fine (rx gives rounded top).

Owl details:
Body path: 
```
M 400 176
C 318 176 268 258 268 368
C 268 482 326 566 400 566
C 474 566 532 482 532 368
C 532 258 482 176 400 176 Z
```
Fill #232a38, stroke #0f1420? Add subtle outline #141a26 width 5? Maybe stroke "#141a26" width 4.

Ear tufts: 
left: M 308 236 L 288 148 L 366 192 Z fill #232a38 stroke same. 
right: M 492 236 L 512 148 L 434 192 Z.
Draw tufts before body so body overlaps tuft bottoms. Good.

Eyes: 
left: circle cx=350 cy=300 r=44 fill #f4f7fb; right cx=450 cy=300 r=44. Add inner gold ring: circle r=34 fill #f2b73a; pupil circle r=19 fill #141a26; highlight circle cx=344 cy=293 r=6 fill #fff.
Maybe angry fierce brow: a dark chevron above eyes? Cute-ish. Add brow: path M 312 262 L 388 282 stroke dark width 8? Might look aggressive, hockey-like. Let's add subtle brows: left brow path M 312 264 Q 352 246 388 262 L 388 274 Q 352 258 312 276 Z fill #141a26? Eh, could mess up. Skip brows; keep charming owl.

Beak: path M 384 348 L 416 348 L 400 386 Z fill #f2b73a stroke #141a26 width 4 linejoin round.

Belly: path/ellipse: ellipse cx=400 cy=470 rx=72 ry=86 fill #f4f7fb? or gold #f2b73a. Choose warm cream #f6c453? Belly with feather pattern: fill #f2b73a, then scallop arcs darker #d9961f.

Let's do belly ellipse fill #f2b73a stroke #141a26 width 4. Feathers: rows:
row1 y=430: arcs at x=360,400,440: path "M 350 432 q 10 12 20 0" etc. Simpler scallops: three paths: M352 430 q11 13 22 0; M391 436? Let me just place small arcs:
```
<path d="M 352 428 q 12 14 24 0 M 388 428 q 12 14 24 0 M 424 428 q 12 14 24 0" stroke="#b97a12" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M 344 462 q 12 14 24 0 M 380 470 q 12 14 24 0 M 416 470 q 12 14 24 0 M 400? ...
```
I'll do two rows of three arcs and one row of two arcs:
row y=428: x=352, 391, 430? arcs width 24: "M 350 428 q 12 14 24 0", "M 386 428 q 12 14 24 0" → hmm overlapping? 350+24=374, next at 386 — gap 12. Fine. Center arc at 391? Let me place: x=346, 378, 410 (three arcs, spacing 32). 
row2 y=462: x=358, 390, 418? spacing 32: 358,390,422 → 422+24=446 ok within rx 72 (spans 328–472 at center y=470; at y=462 fine).
row3 y=496: x=372, 404 (two arcs). 
Chevron pattern fine.

Wings: 
left: path M 286 350 C 250 400 252 480 296 528 C 318 486 322 420 286 350 Z? Maybe simpler: ellipse rotated: <ellipse cx="284" cy="440" rx="34" ry="88" transform="rotate(18 284 440)" fill="#1b2130" stroke="#11161f" stroke-width="4"/>. Left wing rotate(18) makes it lean outward at bottom? rotate positive = clockwise; bottom moves right? For left wing, want bottom outward (to left) → counterclockwise → rotate(-18)? Left wing at x=284, ellipse vertical; rotate(-18): top moves left? Rotation -18° about (284,440): point below center (0,88) goes to (sin(-18)*88? vector (0,88) rotated by -18°: x' = 0*cos(-18) - 88*sin(-18) = 88*sin(18) = 27.2? Hmm sin(-18)=-0.309; x' = 0 - 88*(-0.309) = +27.2 → bottom moves right (toward body). Not outward. rotate(18): x' = 0 - 88*sin(18) = -27.2 → bottom moves left/outward. Good: left wing rotate(18 284 440). Right wing rotate(-18 516 440).

Wing feather lines: add a couple of small arcs on wing: path M 268 410 q 18 26 6 56 stroke lighter width 5? Optional; add one curve each.

Tail/feet: small talons at bottom: two feet at (368,560) and (432,560): groups of 3 small triangles: path "M 358 556 l 6 16 l 6 -16 z" etc. Simpler: little zigzag: <path d="M 356 556 L 364 576 L 372 556 L 380 576 L 388 556" ? Hmm. Cute: three-toe feet:
```
<path d="M 356 556 L 362 580 L 368 556 L 376 580 L 382 556" stroke... 
```
Alternatively simple: ellipse feet? Keep: for each foot, path "M -14 0 L -14 18 M 0 0 L 0 20 M 14 0 L 14 18" stroke width 6 linecap round, plus small base line. Let's do foot group:
```
<g stroke="#f2b73a" stroke-width="7" stroke-linecap="round">
  <line x1="-13" y1="556" x2="-19" y2="582"/>
  <line x1="0" y1="556" x2="0" y2="584"/>
  <line x1="13" y1="556" x2="19" y2="582"/>
</g>
<g transform="translate(432 0)"> same </g>
```
Feet at y≈556–584 below body bottom (566) — body bottom 566, feet start 556 overlapping. Good; feet gold (toes). Body bottom at 566; feet lines from 556 to 584. 

Text: 
```
<text x="400" y="700" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="800" font-size="44" letter-spacing="8" fill="#232a38">OWAYO EULERS</text>
```
Eye-color dark navy for text. Maybe fill #f2b73a with dark stroke? On transparent, dark navy text reads well. Use navy #1f2733. Letter-spacing 6. Width: 13 chars incl space, avg char width ~26px + 6 spacing → 13*32 = 416 + fits. Font-size 42 to be safe.

Add small stars: 4-point star path at (255,688) and (545,688):
star path: M 0 -14 Q 3 -3 14 0 Q 3 3 0 14 Q -3 3 -14 0 Q -3 -3 0 -14 Z fill #f2b73a.
Place via translate.

Maybe also small "EST." line above main text? Skip. Add divider line under text? Fine without.

Also maybe a small puck: ellipse at (400,?) no.

Check sticks visible above owl: shaft tops at y≈150 with tips x≈525 (right) and x≈275 (left) after rotation ±30? Earlier computed top tips rotated by ±30 → (525,183) for +30 rotation (right stick top right). And left stick top at (275,183). Owl tuft tips at y=148 around x=288-300 and 500-512 — tufts may cover stick tops region partially. Sticks at 275,183 and 525,183 — tufts at left x≈288-366 (top 148-236) and right x≈434-512. Stick tips at x=275 (left) and x=525 (right) — just outside tufts. Good visibility.

Everything transparent background. 

Let me also add subtle "ice" shine: two small white crossing lines on blades? Skip.

Write final SVG with tidy formatting. Add <title> for accessibility.

One more consideration: letter-spacing adds trailing space after last char in some renderers making text appear slightly off-center; acceptable. Could add textLength to force fit: textLength="560" lengthAdjust="spacingAndGlyphs"? That guarantees width. Use textLength="600"? With font-size 42, natural width ~470. Setting textLength="560" stretches. I'll set textLength="600" maybe too wide; choose 540. Hmm, risk: font availability differences; textLength ensures consistent layout regardless of font. I'll include textLength="560" lengthAdjust="spacingAndGlyphs" and letter-spacing="4". Good.

Also add a subtle banner? No.

Double-check arcs for belly within ellipse bounds (cy=470, ry=86 → vertical span 384–556; arcs at y=428 (ok), 462 (ok), 496 (ok)). Horizontal: at y=496, half-width = 72*sqrt(1-((496-470)/86)^2) = 72*sqrt(1-(26/86)^2)=72*sqrt(1-0.0917)=72*0.952=68.6 → x range 331–469. Arcs at x=372..436 (372+24=396? wait row3 x=372 and 404: arc spans 372–396 and 404–428; fine).
Row1 y=428: dy=-42, half-width=72*sqrt(1-(42/86)^2)=72*sqrt(1-0.238)=72*0.873=62.8 → range 337–463. Arcs at 346–370, 378–402, 410–434. Good.
Row2 y=462: dy=-8, half-width≈71.7 → fine. Arcs at 358–382, 390–414, 422–446. Good.

Feather arc color: #c77f1a width 5, round cap.

Body outline: stroke #0f141d width 5.
Tuit: fill #232a38 stroke #0f141d width 5 linejoin round.

Eye: gold ring circle r=34 fill #f2b73a stroke #0f141d width 4; outer white r=45 fill #f6f8fb stroke #0f141d width 4. Pupil r=18 fill #141a26; highlight circle cx=xc-7 cy=cy-7 r=6 white.

Beak stroke #0f141d width 4 linejoin round fill #f2b73a.

Wings: fill #1c2331 stroke #0f141d width 4. Wing inner arc: path stroke #2e3a4f width 5 fill none: e.g., left: M 272 408 Q 300 440 282 486. Right mirrored: M 528 408 Q 500 440 518 486.

Feet stroke color gold, linecap round. Also small base line connecting? Add <line x1="-16" y1="554" x2="16" y2="554">? That would look like a band — fine.

Text color: #1f2733. Maybe add slight gold underline flourish: line under text: <line x1="180" y1="722" x2="620" y2="722" stroke="#f2b73a" stroke-width="4" stroke-linecap="round"/>? Could add. With stars at sides instead. I'll do both stars at sides of the text, plus nothing else. Actually add underline line too — looks badge-like. Put stars at (150,685) & (650,685)? Stars y=center of text (~686). Star size 16. Then underline at y=718? Text y=700 baseline, underline 726. Canvas 800 → nice margin. Fine.

Stars may collide with underline? Stars at text level, line below — ok.

Let me now write the final code. Also ensure no external resources: no images, no fonts loaded externally. font-family generic — fine.

Final check on stick coordinates: blade stroke width 32 with linecap round at ends — cap extends 16 beyond endpoints; blade end at x=-78 → extends to -94. After ±30 rotation, blades visible near bottom. Good.

Stick shafts: dark rect x=-13 width 26 → 13 each side; inner rect x=-9 width 18. Top rounded rx=13/9. Shaft bottom at y=95 (height 350 from -255 → 95). Blade from y=78. Good.

Order: sticks first (behind), then owl tufts, wings? wings behind body? Wings should be at sides slightly behind body: draw wings first, then body, then belly, face, etc. Order:
1. sticks
2. wings (left/right)
3. ear tufts
4. body
5. feet (after body, so they overlay bottom edge)
6. belly ellipse + feathers
7. eyes, beak
8. text, stars, underline

Wings at x 284 with rx 34 → spans 250–318; body left edge ~268 at widest. Wing drawn before body → body overlaps inner part of wing, wing sticks out at sides. Good.

Ear tufts drawn before body so bottoms tucked.

Feet after body: feet lines from y=556 (over body bottom 566) — lines drawn over body fill; feet gold over dark navy body — visible. Good.

Text y: font-size 42; stars at y=686 center ~ text middle (baseline 700 → middle ~685). Good.

Write it.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">
  <title>Owayo Eulers – Eishockey-Logo: Eule mit gekreuzten Schlägern</title>

  <!-- Gewellte Eishockeyschläger (gekreuzt, dahinter) -->
  <g transform="translate(400 400) rotate(-30)">
    <rect x="-13" y="-255" width="26" height="350" rx="13" fill="#15202e"/>
    <rect x="-9" y="-252" width="18" height="346" rx="9" fill="#eef3f8"/>
    <path d="M 0 78 L 0 120 Q 0 150 -36 150 L -78 150" fill="none" stroke="#15202e" stroke-width="32" stroke-linecap="round"/>
    <path d="M 0 78 L 0 120 Q 0 150 -36 150 L -78 150" fill="none" stroke="#f2b73a" stroke-width="21" stroke-linecap="round"/>
  </g>
  <g transform="translate(400 400) rotate(30)">
    <rect x="-13" y="-255" width="26" height="350" rx="13" fill="#15202e"/>
    <rect x="-9" y="-252" width="18" height="346" rx="9" fill="#eef3f8"/>
    <path d="M 0 78 L 0 120 Q 0 150 -36 150 L -78 150" fill="none" stroke="#15202e" stroke-width="32" stroke-linecap="round"/>
    <path d="M 0 78 L 0 120 Q 0 150 -36 150 L -78 150" fill="none" stroke="#f2b73a" stroke-width="21" stroke-linecap="round"/>
  </g>

  <!-- Flügel -->
  <ellipse cx="284" cy="440" rx="34" ry="88" transform="rotate(18 284 440)" fill="#1c2331" stroke="#0f141d" stroke-width="4"/>
  <ellipse cx="516" cy="440" rx="34" ry="88" transform="rotate(-18 516 440)" fill="#1c2331" stroke="#0f141d" stroke-width="4"/>
  <path d="M 272 408 Q 300 440 282 486" fill="none" stroke="#2e3a4f" stroke-width="5" stroke-linecap="round"/>
  <path d="M 528 408 Q 500 440 518 486" fill="none" stroke="#2e3a4f" stroke-width="5" stroke-linecap="round"/>

  <!-- Ohrenfedern -->
  <path d="M 308 236 L 288 148 L 366 192 Z" fill="#232a38" stroke="#0f141d" stroke-width="5" stroke-linejoin="round"/>
  <path d="M 492 236 L 512 148 L 434 192 Z" fill="#232a38" stroke="#0f141d" stroke-width="5" stroke-linejoin="round"/>

  <!-- Körper -->
  <path d="M 400 176 C 318 176 268 258 268 368 C 268 482 326 566 400 566 C 474 566 532 482 532 368 C 532 258 482 176 400 176 Z"
        fill="#232a38" stroke="#0f141d" stroke-width="5"/>

  <!-- Füße / Krallen -->
  <g transform="translate(368 0)" stroke="#f2b73a" stroke-width="7" stroke-linecap="round">
    <line x1="-13" y1="556" x2="-19" y2="582"/>
    <line x1="0" y1="556" x2="0" y2="584"/>
    <line x1="13" y1="556" x2="19" y2="582"/>
  </g>
  <g transform="translate(432 0)" stroke="#f2b73a" stroke-width="7" stroke-linecap="round">
    <line x1="-13" y1="556" x2="-19" y2="582"/>
    <line x1="0" y1="556" x2="0" y2="584"/>
    <line x1="13" y1="556" x2="19" y2="582"/>
  </g>

  <!-- Bauch -->
  <ellipse cx="400" cy="470" rx="72" ry="86" fill="#f2b73a" stroke="#0f141d" stroke-width="4"/>
  <g fill="none" stroke="#b97a12" stroke-width="5" stroke-linecap="round">
    <path d="M 346 428 q 12 14 24 0"/>
    <path d="M 378 428 q 12 14 24 0"/>
    <path d="M 410 428 q 12 14 24 0"/>
    <path d="M 358 462 q 12 14 24 0"/>
    <path d="M 390 462 q 12 14 24 0"/>
    <path d="M 422 462 q 12 14 24 0"/>
    <path d="M 372 496 q 12 14 24 0"/>
    <path d="M 404 496 q 12 14 24 0"/>
  </g>

  <!-- Augen -->
  <circle cx="350" cy="300" r="45" fill="#f6f8fb" stroke="#0f141d" stroke-width="4"/>
  <circle cx="450" cy="300" r="45" fill="#f6f8fb" stroke="#0f141d" stroke-width="4"/>
  <circle cx="350" cy="300" r="34" fill="#f2b73a" stroke="#0f141d" stroke-width="4"/>
  <circle cx="450" cy="300" r="34" fill="#f2b73a" stroke="#0f141d" stroke-width="4"/>
  <circle cx="350" cy="300" r="18" fill="#141a26"/>
  <circle cx="450" cy="300" r="18" fill="#141a26"/>
  <circle cx="343" cy="292" r="6" fill="#ffffff"/>
  <circle cx="443" cy="292" r="6" fill="#ffffff"/>

  <!-- Schnabel -->
  <path d="M 384 348 L 416 348 L 400 388 Z" fill="#f2b73a" stroke="#0f141d" stroke-width="4" stroke-linejoin="round"/>

  <!-- Name -->
  <text x="400" y="700" text-anchor="middle" font-family="Arial, Helvetica, sans-serif"
        font-weight="800" font-size="42" letter-spacing="4" textLength="560" lengthAdjust="spacingAndGlyphs"
        fill="#1f2733">OWAYO EULERS</text>

  <!-- Dekoration -->
  <line x1="180" y1="726" x2="620" y2="726" stroke="#f2b73a" stroke-width="4" stroke-linecap="round"/>
  <path d="M 0 -15 Q 3 -3 15 0 Q 3 3 0 15 Q -3 3 -15 0 Q -3 -3 0 -15 Z" transform="translate(160 692)" fill="#f2b73a" stroke="#0f141d" stroke-width="2"/>
  <path d="M 0 -15 Q 3 -3 15 0 Q 3 3 0 15 Q -3 3 -15 0 Q -3 -3 0 -15 Z" transform="translate(640 692)" fill="#f2b73a" stroke="#0f141d" stroke-width="2"/>
</svg>
```
