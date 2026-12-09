# qwen4-35b-a3b-dflash - logo-owayo-eulers (2026-12-09T22:11:09)

## Antwort (27285 Tokens, 99.673 s, Ende: stop)

### Denkphase

The user wants a logo for an ice hockey team "Owayo Eulers" with an owl and hockey sticks. Solid color background or preferably no background (transparent). I'll create an SVG with owl holding two crossed hockey sticks, team name text.

Let me design:
- Circular badge? They said background one-color, preferably no background. So transparent background, but maybe a subtle crest shape? To be safe: no background rect at all (transparent), just the logo elements with a slight outline.

Let me build an owl: body ellipse, head circle, ear tufts, big eyes with rings, beak (diamond), wings, feet/talons, crossed hockey sticks behind, and a banner with "OWAYO EULERS".

Colors: team colors — maybe deep teal/navy and orange? Let's use dark navy (#0E2A47), teal (#1FA2A6)? Hmm. Let's do navy #10233F, ice blue #7FD4E8, orange accent #F2A33C, white.

Design coordinates: viewBox 0 0 600 600.

Crossed hockey sticks: two sticks crossing behind the owl, forming an X. Each stick: shaft (rotated rect) plus blade at bottom. Use paths.

Let me define stick as a group in local coordinates: shaft from (0,-200) to (0,60) width 14, then blade curving. Then transform rotate.

Simpler: draw stick shape path in local coords with origin at top of shaft:
Shaft: M -7 -210 L 7 -210 L 7 40 L 40 60 ... hmm blade should be at bottom going sideways.

Let's do: blade path: from (7, 20) curving to (70, 70) then down/back. Classic hockey stick: shaft vertical, then bends and blade extends horizontally.

Path for a stick (local, origin top-center of shaft):
M -8,-200 L 8,-200 L 8,25 C 8,40 12,50 26,58 L 62,78 L 54,95 L 16,74 C 2,66 -8,52 -8,30 Z

Hmm that's a rough blade. Let's make it nicer: The stick outline: outer edge from shaft down and curve to blade tip, blade bottom edge, back to shaft.

Actually a common approach: draw shaft as a rect, then blade as a separate rotated shape.

Stick group:
- Shaft: rect x=-8 y=-210 width=16 height=230 (so from -210 to 20), rx=4.
- Blade: path M 8,10 L 8,44 ... Let's think: blade extends to the right from bottom of shaft. Shape: 
M -8,14 L -8,44 L 78,86 L 92,58 ... 

Let me instead construct blade as a quadrilateral with rounded ends:
Points: (-8, 12) → (92, 62) → (92, 88) → (-8, 46)? That's a slanted bar. Actually a hockey blade is roughly horizontal at the bottom, angled slightly. Let's do:

Blade path: M -8,16 C -8,34 -2,44 14,52 L 76,84 C 86,89 96,85 100,76 L 100,66 C 100,58 95,52 86,48 L 24,18 C 8,10 -8,4 -8,16 Z — messy.

Alternative: use a simple approach: shaft rect rotated, and blade as a thick rounded rect (with slight curve) placed at bottom, rotated to be nearly horizontal. Use stroke-based drawing instead! Much easier:

Draw stick as a polyline with stroke-width 14, stroke-linecap round, and a blade as a curved path with stroke. E.g.:

<g stroke="#..." stroke-width="16" fill="none" stroke-linecap="round">
  <path d="M 0,-200 L 0,40"/>  <!-- shaft -->
  <path d="M 0,40 Q 4,66 30,78 L 80,100"/> <!-- curved shaft to blade -->
</g>

Actually classic: shaft straight, then blade perpendicular. Let me use:
Shaft: M 0,-205 L 0,45 (vertical)
Blade: M -2,45 Q -2,70 24,82 L 92,112? Hmm the blade should be near horizontal. Let's do blade: from bottom of shaft, blade extends to the right and slightly down: M 0,45 L 0,45 ... use a path: "M -1,40 C -1,62 8,72 26,80 L 88,106" with stroke-width 16, linecap round, and blade thicker.

Simpler and cleaner: blade as a separate path with round caps:
<path d="M 0,40 L 0,40" no.

Let me define: 
Shaft: line from (0,-200) to (0,40), stroke 15.
Blade: path "M 0,40 Q 0,60 20,70 L 80,98" stroke 18.

Hmm the bend: the shaft goes down to y=40 then curves right. Blade lies along direction ~26 degrees below horizontal. That looks like a stick held diagonally. Fine.

Since sticks are crossed in an X behind the owl, each stick is rotated ±25° about the center.

Let me place owl centered around (300, 300) with body. Sticks crossing behind: stick group centered at (300,290) with rotation -28 and +28, shaft from y=-230 to y=+60 relative. That means stick tops at y=60 (above) and blades near y=290+60=350 region. Blades crossing at bottom center — behind the owl body. Hmm, blades would be hidden behind the owl. Better: make sticks crossed with tops visible above the owl's head and blades visible at the sides bottom. Like crossed sticks behind a mascot: tops (shaft ends) peek above shoulders, blades at bottom sides.

Let's set crossing point at around (300, 330). Stick 1: rotate -22°, stick 2: rotate +22°. Shaft length 300 going up from crossing. Blade at the bottom, extending outward.

Design: 
Stick A: transform="rotate(-24 300 330)" then shaft from (300, 60) to (300, 330), blade curving right at bottom: from (300,330) curving to (390, 385)... but after rotation, blade goes right-down. Actually for a classic crossed sticks look, the blades are at bottom and point outward-left and outward-right respectively, near the bottom of the badge. Let's make blades extend outward.

Actually simpler and very common in logos: two sticks crossed forming an X with blades at the top-ish? No — crossed hockey sticks logo: two sticks forming X, blades at bottom left and bottom right, tops of shafts at top-left and top-right. Hmm, real crossed-sticks logos typically show the sticks crossed like an X with the blades near the bottom crossing... Let me just do: two sticks, each with shaft going from upper area down to lower-center where blade extends outward horizontally-ish. So an X shape with blades at the bottom pointing outward. That reads well.

Let me define stick in a group with a transform that includes rotation:

Stick (mirrored for left/right):
Right stick: 
<g transform="translate(300,300) rotate(20)">
  shaft: rect x=-9 y=-250 w=18 h=250 (from y=-250 to 0) — top at (300, 300-250 rotated)
  Then blade: path from (0,0) going right-down: M 0,-8 ... 
</g>

Hmm, let me think in unrotated local coordinates where the stick's shaft is vertical along x=0 from y=-250 (top) to y=0 (bottom), then blade goes from (0,0) rightward: path "M 0,0 C 0,14 6,22 20,28 L 86,56" with round cap stroke 18. Then rotate the whole group by, say, 18° for the right stick — wait rotating by positive angle rotates clockwise in SVG. So the shaft top moves right. For a right stick whose top should be at top-right... Actually with X crossing, one stick's top-left to bottom-right and the other top-right to bottom-left.

Let's define:
Stick L (top-left to bottom-right): rotate +20°, positioned so shaft top is up-left.
Hmm: if shaft is vertical from (0,-250) to (0,0) and we rotate by +20° about origin, the top point (0,-250) goes to (sin20*250... ) rotate by θ: (x,y) → (x cosθ - y sinθ, x sinθ + y cosθ). For (0,-250), θ=20°: x' = 0*0.94 - (-250)(0.342) = 85.5, y' = 0 + (-250)(0.94) = -235. So top goes to the right. So rotate +20 puts top at top-right, bottom at origin. That's the "left-bottom to right-top" stick.

For a nice X with blades at the bottom, the blade of each stick should point away from the center-ish downward outward. Let's put the crossing near the bottom and blades near bottom pointing outward left/right — actually then the blades would overlap the crossing region.

Alternative cleaner: Put the two sticks crossed higher up, with blades at the bottom-left and bottom-right pointing outward-down, forming a "V" of blades at the bottom. That's typical of a crest: crossed sticks behind the mascot with blades visible at the lower left and lower right.

So: crossing point around (300, 250)? and blades at around (180, 400) and (420, 400). Hmm but then the shafts extend beyond the blades upward.

Let me define one stick fully in local coords with origin at crossing:
- Shaft: from (0, -220) to (0, 60) [top to bottom]
- Blade: starts at bottom (0,60), curves outward. For right-pointing stick: path "M 0,55 C 0,80 10,92 30,100 L 100,128" stroke 20 round caps, blade slightly thicker.

Then place:
- Stick 1: transform="translate(300,240) rotate(-18)" → shaft top goes to left-ish, blade points... rotate -18 about origin: blade extends to the right and down, rotated counterclockwise → points right-up? rotate(-18): (x,y) → (x cos18 + y sin18, -x sin18 + y cos18). Blade point (100,128): x' = 95 + 39.6 = 134.6, y' = -30.9 + 121.7 = 90.8. So blade tip at (300+134.6, 240+90.8) = (434.6, 330.8). And shaft top (0,-220): x' = 0 + (-220)(0.309)= -68, y' = -209 → (232, 31). Good: stick from top-left (232,31) down through crossing to blade tip at right (435,331). Hmm blade tip at y=331 is not "bottom" enough but okay.

- Stick 2: mirror: transform="translate(300,240) scale(-1,1) rotate(-18)" gives mirror image: shaft top at (368,31), blade tip at (165,331). 

So the sticks form an X with tops at top (y≈31) and blades at lower left/right (y≈331). Then the owl sits in front, centered ~ (300, 330)? The owl body would cover the crossing. Let's position the owl centered around (300, 320) with radius ~130, covering the crossing region (300,240)... The blades' tips at (435,331) and (165,331) would be outside the owl if owl radius < 135. Hmm, blades partly hidden. It's fine—stick tips visible at both sides.

Maybe better: make the sticks bigger so more of them is visible: shafts longer, blades further out. Let's use viewBox 0 0 600 640 and owl centered (300, 330).

Let me reconsider the overall composition:
- Owl body: ellipse center (300, 340), rx 115, ry 130.
- Head: circle center (300, 240), r 100? Overlapping body. Ear tufts at top.
- Eyes: two big circles at (262, 240) and (338, 240), r 38, white with navy rings and pupils; plus orange? Owl eyes typically big yellow/orange irises.
- Beak: diamond/triangle at (300, 268).
- Wings: on sides.
- Feet/talons: at bottom (300, 470) gripping? Maybe owl standing with talons on... nothing. Maybe just feet.
- Banner below with "OWAYO EULERS" text at y≈560. Or text arched. Simpler: straight banner ribbon.

Since text needs to be readable, use a path-free approach: horizontal ribbon banner with text "OWAYO EULERS". Font: use generic families with sans-serif fallback: font-family="Verdana, Geneva, sans-serif" with font-weight bold. Since SVG text rendering depends on system fonts, that's acceptable. But to be safest for "no external resources", using system fonts is fine (not external). Alternatively convert to paths — too laborious. Use text with letter-spacing.

Let me now write the SVG carefully.

Colors:
- Navy: #12263A (dark)
- Deep navy outline: #0A1A28
- Ice blue: #6FD3E8? Let's use secondary #E86A33 (orange) for beak/eyes/talons.
- Owl body: navy #16324F with lighter belly #E9F4FA? 
- Accent: #F5A623 (gold/amber).

Let me pick: Primary dark navy #0F2540, mid blue #1B4B73, ice #CFE8F3, accent amber #F2A63B, blade of sticks: light steel #DCE6EE with navy outline, shaft navy.

Layering order:
1. Sticks (behind)
2. Owl body+wings
3. Head, tufts, facial disc, eyes, beak
4. Banner with text
Maybe a subtle circular ring? They said background one-color preferably none. So no background. I'll skip a ring, or add a thin ring? Keep it clean: no background shape.

Let me write the stick path more carefully as filled shapes rather than strokes? Strokes are easier and fine. But I want an outline (navy stroke around stick). I can achieve that by drawing a thicker navy stroke path underneath and a lighter stroke on top. Good technique.

Stick definition (local coords, origin at crossing point):
- Shaft: path d="M 0,-250 L 0,55"
- Blade: path d="M 0,45 C 0,75 12,90 34,100 L 112,132"

Hmm, blade direction: from (34,100) to (112,132), direction slope ~ 22°. Blade should be relatively straight and long. Let's define blade as: start (0,50) → curve to (26, 92) → straight to (120, 130). Total blade length ~ sqrt(94²+38²) ≈ 101. OK.

Draw:
Underlay (outline): stroke-width 26, color #0B1B2B, fill none, linecap round, linejoin round.
Overlay (fill): stroke-width 18, color #D7E3EC for blade, and shaft color navy? A stick shaft is often colored (team color) with a blade tape. Let's do: shaft overlay navy #143A5E? Actually let's make the whole stick light wood/steel: overlay #E3EBF1 with navy outline, and add a small "tape" detail near blade in amber? Hmm, maybe simpler: shaft navy with ice-blue outline... 

Let's do: outline navy #0B1B2B width 26, fill #C9D8E4 width 17 for both shaft and blade. Then add a grip detail: two small amber bands near the top of the shaft. Nice.

Add amber accent: maybe a wrap of tape near blade in amber. I'll add small rounded rect rotated along the shaft near the top: at y=-150 to -110, x -10..10 amber. Actually grip tape typically near the top of shaft (hands). Let's add two amber bands at y≈-170 and -150.

Now the owl. Let me draw with paths.

Head + body as one shape (classic owl silhouette): 
Body: path M 300,150 ... Let me build:
- Ear tufts: two triangular tufts on top of head.
- Head: circle-ish.
- Body: rounded, wider at bottom.

Simplest robust approach: 
1. Draw body ellipse: cx=300 cy=360 rx=120 ry=125.
2. Draw head: path with tufts: 
   M 300,120 
   Actually build head as: circle center (300,245) r 105, plus tufts as triangles: left tuft path M 215,175 L 205,120 L 260,160 Z ... need to be careful the tufts blend with head.

Alternative: single path for head+tufts:
M 300,140  (top center dip? no, owls have a dip between tufts)
Let's define head outline with tufts:
Start at left tuft tip: (196,118)
→ curve down-right to head left side: (196,118) C (200,160) (196,190) (200,215)... 

Hmm. Let me use a cleaner geometric approach: 
- Head circle: cx 300, cy 250, r 108.
- Left tuft: polygon points: (222,178) (200,112) (272,164) — a triangle whose base lies inside the head circle. Check that base points are inside circle: (222,178): distance from (300,250) = sqrt(78²+72²)= sqrt(6084+5184)= sqrt(11268)=106.2 < 108 ✓ (just inside). (272,164): dist = sqrt(28²+86²)= sqrt(784+7396)= sqrt(8180)=90.4 ✓ inside. Tip (200,112): dist = sqrt(100²+138²)=170 ✓ outside. Good.
- Right tuft mirrored: (378,178) (400,112) (328,164).

Tufts drawn as a path with slight curve for a feathered look:
Left tuft: M 272,160 Q 240,130 202,110 Q 214,152 224,182 Q 250,168 272,160 Z — eh, let's keep triangles with slight curves:
M 224,184 C 214,152 206,130 200,108 C 226,126 252,146 276,160 Z
This creates a curved triangle. Fine.

Actually a nicer look: tufts pointing up and slightly outward.

Body: ellipse cx 300 cy 372 rx 118 ry 122. Head circle overlaps body top (head bottom at y=358, body top at y=250). Good overlap.

Wings: on each side of body: path e.g. left wing: M 200,300 C 168,340 160,400 176,452 C 196,470 216,460 220,430 ... Let's define wing as a shape along the body edge:
Left wing: M 214,286 C 176,320 158,380 170,444 C 176,472 200,486 216,470 C 200,420 200,340 226,300 Z — needs care.

Maybe simpler: wings as arcs with a few feather lines. Let me define:
Left wing: M 226,282 C 186,318 164,382 178,448 Q 184,478 208,470 Q 216,410 232,360 Q 240,320 250,296 Z

Hmm, this is getting complicated; I'd better design a simpler stylized owl with clear shapes:

Composition plan (front-facing owl, "chibi" style):
- Body: rounded shape (like a rounded trapezoid/egg).
- Head merged with body (one big blob) — typical mascot: big head, smaller body. Let's do:
  - Head: circle (300,235) r 112.
  - Body: path — egg shape below: M 300,300 with width... Let's use ellipse cx 300, cy 385, rx 112, ry 110 → bottom at 495.
  - Belly patch: ellipse cx 300, cy 400, rx 68, ry 78, light color with scalloped feather edges? Simple ellipse plus some chevrons.
- Wings: two curved shapes on left and right of body, darker.
- Facial disc: two overlapping circles or a heart-shaped disc around the eyes in lighter color.
- Eyes: big, r 34 white sclera, iris amber r 22, pupil navy r 11, highlight white dot. Plus heavy navy ring around eye.
- Beak: amber diamond: M 300,262 L 320,290 L 300,330 L 280,290 Z — a downward kite shape.
- Ear tufts as above (adapted to head circle at cy=235).
- Feet: two amber talons at bottom (y≈500).
- Hockey sticks crossed behind, tips visible.
- Banner ribbon across the bottom with text "OWAYO EULERS", maybe also small "EST." no.

Let me also add a helmet? No, keep owl.

Let me now compute tufts with head circle center (300,235) r 112:
Left tuft: base points inside circle: (220,170): dist sqrt(80²+65²)=sqrt(6400+4225)=103 ✓ inside (r=112). (272,148): dist sqrt(28²+87²)= sqrt(784+7569)= 91.4 ✓. Tip (196,102): dist sqrt(104²+133²)= sqrt(10816+17689)=169.5 ✓ outside.
Tuft path: M 220,172 C 210,146 202,124 194,100 C 220,116 248,134 274,150 Z
Hmm the curve: from (220,172) up-left to tip (194,100) then down-right to (274,150) then close. Let me instead: M 194,100 C 206,132 216,152 226,176 C 246,164 262,156 280,148 C 250,128 218,112 194,100 Z — fine, but the last curve returning needs to be along the top of head... The tuft will be a filled shape overlapping the head, so exact boundary shape just needs to look like a feather tuft. Since the head is filled navy too, the tuft triangle merging is seamless if same fill. Good: draw tufts first (navy), then head circle (navy) — union appears seamless. Then draw inner ear details in lighter navy.

Right tuft mirrored about x=300: M 406,100 C 394,132 384,152 374,176 C 354,164 338,156 320,148 C 350,128 382,112 406,100 Z

Now wings. Body ellipse cx300 cy385 rx112 ry110 (left edge x=188, right x=412).
Left wing: a shape hugging the left side: outer boundary along the body ellipse from (215,290)?? Let's define:
Left wing path: M 236,290 C 196,320 172,380 182,452 C 186,478 206,492 222,480 C 214,430 214,360 240,312 Z
Check plausibility: starts at (236,290) (upper, near neck), curves down-left to (182,452) bottom-left area, then rounds at bottom (222,480), then goes back up along inner edge to (240,312), close. Width of wing ~ up to 50px. Reasonable.

Right wing mirrored: M 364,290 C 404,320 428,380 418,452 C 414,478 394,492 378,480 C 386,430 386,360 360,312 Z

Belly: lighter ellipse cx300 cy410 rx 62 ry 74. Add chevron feather marks (small V shapes) in mid tone.

Feet: two talons at bottom: at (270,498) and (330,498): amber shapes with three toes. Simplified: 
Left foot: M 258,486 C 248,500 240,512 232,520 C 240,524 250,522 256,516 C 258,522 266,526 274,522 C 282,518 286,508 284,496 Z — meh.

Let me make feet simple: three rounded toes each:
<g fill="#F2A63B" stroke="#0B1B2B" stroke-width="6">
 Left: <ellipse cx="262" cy="505" rx="14" ry="10"/> <ellipse cx="286" cy="512" rx="14" ry="10"/> <ellipse cx="240" cy="512" rx="13" ry="9"/>
Right mirrored.
</g>
Hmm they'd stick out below the body (body bottom at 495). Toes at y=505-512, fine. Draw before body so they peek below? Better: draw feet after body so they're visible, positioned at bottom overlapping the body bottom edge.

Actually maybe skip feet and instead have the owl perched on a hockey puck? Or talons gripping a stick? A neat idea: owl's talons grip the shaft? Complexity risk. I'll include simple feet.

Facial disc: Let's do a heart/figure-8 shape: two circles r 62 centered (262,238) and (338,238) filled with light ice color, union looks like facial disc. Then eyes on top. Hmm, with head circle r=112 centered (300,235) — the disc circles r 62 centered at ±38 from center: they extend from x=162 to 438, exceeding head (188 to 412). Too big. Let's use disc circles r 56 centered (264,240) and (336,240): extents 208..392 within head 188..412 ✓, and vertically 184..296 within head (123..347) ✓. Good.

Eyes: sclera circles r 30 centered (266,242) and (334,242) — hmm they'd be quite close, nearly touching (centers 68 apart, r 30 each → gap 8). That's typical owl look (big close eyes). Iris amber r 19, pupil navy r 10, highlight white r 5 at upper-left of iris.

Wait: eyes centered at y=242 with r=30 → from 212 to 272. Beak starts around y=268 — overlapping. Let's set eyes at y=232 and beak from y=262 down. Actually owls' beak sits between/below eyes. Let's put eyes center (268,236) & (332,236) r=30 → 206..266. Beak top at 268. Fine but tight. Let's shrink eyes to r=28 and center y=232: 204..260. Beak: M 300,258 L 322,286 L 300,322 L 278,286 Z.

Also add brow lines above eyes for a determined look: two thick navy angled strokes over the eyes, giving an aggressive sports look. Good: e.g. left brow: path M 226,206 Q 254,186 292,198 with stroke navy width 12, but that would be over the light disc. Hmm. Let's do angled "angry eyebrows": from inner-top going up-outward? Angry look: inner ends lower, outer ends higher: left brow from (286,206) to (232,190)? That's outer higher → looks angry? For an angry expression, brows slope down toward the center (inner ends lower). Inner = near center x=300. So left brow: outer end (232,192) high, inner end (288,212) low. Yes that gives a determined/angry look. Draw as tapered triangles or thick strokes with round caps.

Since the head is navy and the disc is light, brows in navy over the light disc will read well.

Facial disc might be too plain; add a thin navy outline around disc? Let's give the disc a subtle stroke of mid-blue.

Let me also add: "Eulers" — Euler relates to mathematics? Maybe a subtle nod: the team name "Eulers" (like Euler's number?). Not needed.

Banner: ribbon across bottom with text. Ribbon y from 520 to 590, x from 90 to 510, with folded ends. Path:
Main banner: M 120,520 L 480,520 L 480,586 L 120,586 Z with slightly curved? Let's do a curved ribbon: 
M 110,522 Q 300,505 490,522 L 490,588 Q 300,571 110,588 Z
Hmm, ribbon curving downward in middle (smile) is common: text on a curved path would be needed. Simpler: straight banner with notched ends:
Banner body: M 128,518 L 472,518 L 472,584 L 128,584 Z (navy) with a thin amber border.
Ends: left end: M 128,518 L 78,518 L 98,551 L 78,584 L 128,584 Z — a flag tail with notch (swallowtail) — that's the classic ribbon end. Actually the tails extend outward with a V-notch at the outer end. Left tail: M 128,522 L 70,522 L 92,551 L 70,580 L 128,580 Z. Good.

Hmm, but the ribbon might overlap feet at y up to 522. Feet at y≈505-515 and ribbon top at 518 — tight. Let's move the owl up a bit and make banner lower, or shrink owl. Let me restructure vertical layout:

viewBox 0 0 600 620.
- Sticks: crossing at (300, 250), tops at y≈10, blades tips near (430,330).
- Owl head circle: center (300, 225), r 108.
- Tufts up to y≈85.
- Body ellipse: center (300, 370), rx 110, ry 108 → bottom 478.
- Feet at y≈478-495.
- Banner: y 505–575, x 95–505 with tails extending to 40 and 560.
- Maybe small text "OWAYO" above? No, keep single banner with "OWAYO EULERS".

Text: font-size ~44, bold, letter-spacing 2, centered at (300, 552). "OWAYO EULERS" at 44px bold with letter-spacing 2: width ≈ 12 chars * ~0.62*44 ≈ 327 + spacing 22 ≈ 350. Banner inner width from 128 to 472 = 344. Tight. Use font-size 38 → width ≈ 12*0.6*38=274+24=298. Good fit with margins. Let's use textLength? Using textLength="300" lengthAdjust="spacingAndGlyphs" ensures consistent width regardless of font — good idea for robustness! I'll use textLength on the text element. Actually that can distort if font differs a lot, but it guarantees fit. I'll use textLength="310" with banner inner width 344. Hmm, some renderers handle textLength fine. Let's include it.

Alternatively, put the name in two lines? Keep one line.

Also maybe add small stars or a puck? Could add a hockey puck under the banner? Skip.

Maybe add "ice" element: a few ice-blue speed lines behind? Keep clean.

Let me also consider adding a subtle crest outline circle in ice blue with low opacity — they said background one color preferably none. I'll not add background.

Now stick details: since sticks are behind the owl, their visible parts: shaft tops above/behind the head (left top at ~(232,45) after rotation) and blades at lower left/right. Let's compute with translate(300,250) rotate(-18):
Shaft top local (0,-240): rotated -18°: (x cos18 + y sin18, -x sin18 + y cos18) with θ=18: cos=0.951, sin=0.309. For (0,-240): x' = 0*0.951 + (-240)(0.309) = -74.2; y' = -0 + (-240)(0.951) = -228.2. → (225.8, 21.8). Good, top-left at y≈22.
Blade: local (0,50) → (0+50*0.309, 50*0.951) = (15.5, 47.6) → (315.5, 297.6). Local blade tip (120,130): x' = 120*0.951 + 130*0.309 = 114.1+40.2=154.3; y' = -120*0.309 + 130*0.951 = -37.1+123.6=86.5 → (454.3, 336.5). Good, blade tip visible at right, outside the owl body (body right edge 410 at cy=370; at y=336 body edge x ≈ 300+110*sqrt(1-((336-370)/108)²) = 300+110*sqrt(1-0.0989)=300+110*0.949=404). So blade tip at 454 is outside ✓. The blade will be partly hidden behind the body/wing between the crossing and x≈404. Visible: from ~404 to 454 plus tip. That's a short visible portion. Let's make the blade longer: local blade tip (170, 175): x' = 170*0.951+175*0.309 = 161.7+54.1=215.8; y' = -52.5+166.4=113.9 → (515.8, 363.9). But viewBox width 600 → x=516 ok. Hmm blade too long maybe. Let's use tip (150,160): x'=142.7+49.4=192.1; y'=-46.4+152.2=105.8 → (492, 356). Good, sticks extend to ~492 and 108 mirrored. Within 600 with margins ✓.

But wait, does the blade extend beyond the banner width? Banner tails at x=40 and 560. Fine.

Also the blades at y≈356 overlap the body region; the visible blade portion goes from the body edge outward to the tip — looks like the stick passing behind the owl. Good.

Let me reconsider: maybe more elegant to have the sticks' blades point up (as if the owl holds them)? Nah, current is fine and classic.

Add grip tape bands on shafts near top: local y from -215 to -175, a rounded rect: x -11..11, y -215..-175, amber, with navy outline? After rotation these appear near the top-left and top-right. Also maybe a small blade "tape" wrap.

Actually let's simplify: shafts in navy (#123A5E) with a light outline, blades in ice-white (#DCE8F0) with navy outline. Hmm the outline technique with strokes: draw outline path (width 28 navy) then fill path (width 19). For two different colors on shaft vs blade, I'd need separate paths. Let's do:

Group stick:
<path class outline shaft: d="M 0,-245 L 0,52" stroke #0B1B2B width 27 linecap round/>
<path fill shaft: same d stroke #1E5C8A width 18/>
<path outline blade: d="M 0,48 C 2,86 16,104 40,116 L 148,162" stroke #0B1B2B width 28 fill none linecap round linejoin round/>
<path fill blade: same stroke #E4EEF4 width 18/>
Wait but the blade outline would be drawn over the shaft fill... Order: blade outline first, then blade fill, then shaft outline, then shaft fill? The shaft is on top of the blade near the joint. Let's draw: blade outline, blade fill, then shaft outline, shaft fill. The joint: shaft ends at y=52 with round cap; blade starts at y=48. The shaft outline (width 27 navy) drawn after blade fill will cover part of the blade fill near the joint — acceptable (looks like shaft over blade). Actually visually a stick is one piece; the outline crossing looks like a seam. Hmm.

Better: draw blade outline, blade fill, then blade... no. Let's just make one continuous path for the whole stick: 
d = "M 0,-245 L 0,40 C 0,80 14,100 38,112 L 148,162"
Draw once with navy stroke width 27 (outline) and once with light stroke width 18 (fill). Single continuous path → seamless. 

Then add tape bands as small rounded rects near top (rotated with the group naturally since inside the group).

Tape: rect x=-13 y=-210 width 26 height 12 fill #F2A63B (and another at -188). Also could add a navy tape? Amber bands look nice.

Hmm, but the shaft fill is light (#E4EEF4) — a wooden/steel stick. With navy outline. On a transparent/white background this reads OK. Maybe make the shaft team navy and blade light? Let's do: continuous path outline navy width 28, then fill with ice-blue #7FC4DE width 18? Let me choose: stick fill = #C8D9E6 (light steel) — reads as a stick. Add amber tape near top for team color pop. Good.

Hmm wait, with a transparent background and a light-steel stick on white — the navy outline defines it. Fine.

Now, should I add a subtle drop shadow? No filters needed but a simple darker shape offset could work. Skip; keep flat.

Let me also add small ice-blue accents: maybe a few "speed lines"? Skip.

Now write the full SVG.

Also add title/desc for accessibility. Good practice.

Final code:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 620" width="600" height="620" role="img" aria-labelledby="t d">
  <title id="t">Owayo Eulers – Eishockey-Logo</title>
  <desc id="d">Eule vor zwei gekreuzten Eishockeyschlägern, darunter ein Banner mit dem Schriftzug OWAYO EULERS.</desc>
  ...
</svg>
```

Note: aria-labelledby with two ids works ("t d").

Let me write out everything, using a <g> for stick with a reusable definition via <use> and <defs>? Using <use> with transform mirror: define stick in <defs> as <g id="stick">...</g>, then <use href="#stick" transform="translate(300,250) rotate(-18)"/> and <use href="#stick" transform="translate(300,250) scale(-1,1) rotate(-18)"/>. Note: href vs xlink:href — modern renderers support href for <use>. To be safe with older renderers, include both? xlink requires xmlns:xlink declaration. I could just duplicate the stick markup twice to avoid compatibility issues. Duplication is safe. But then transform for mirrored copy: scale(-1,1) then rotate(-18) — need to check mirroring: For the left stick we want shaft top at top-right (374,22) and blade tip at (108,356). Using transform="translate(300,250) scale(-1,1) rotate(-18)": point local (0,-245) → rotate(-18) → (-75.7, -233) → scale(-1,1) → (75.7, -233) → translate → (375.7, 17). ✓. Blade tip (148,162) → rotate(-18): x'=148*0.951+162*0.309=140.7+50.1=190.8; y'=-148*0.309+162*0.951=-45.7+154.1=108.4 → scale(-1,1) → (-190.8,108.4) → (109.2, 358.4) ✓. 

Wait, mirroring flips the stroke rendering but that's fine (stroke widths preserved under scale of magnitude 1).

I'll duplicate the stick group markup for maximum compatibility. Actually using <use> with plain href works in all modern browsers and most renderers ( librsvg, resvg support href). But some older ones (e.g., older Inkscape/librsvg) need xlink:href. I'll just duplicate — safer and clearer.

Let me write the stick group as a function-like block:

<g transform="translate(300,250) rotate(-18)">
  <path d="M0,-245 L0,38 C0,80 14,100 38,112 L148,162" fill="none" stroke="#0B1B2B" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M0,-245 L0,38 C0,80 14,100 38,112 L148,162" fill="none" stroke="#C9D9E6" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
  <g fill="#F2A63B" stroke="#0B1B2B" stroke-width="5">
    <rect x="-13" y="-212" width="26" height="13" rx="3"/>
    <rect x="-13" y="-190" width="26" height="13" rx="3"/>
  </g>
</g>

Hmm, tape bands: with stroke 5 navy around amber bands, might look busy. Let's just do amber rects with navy stroke 4. Or skip the outline: fill amber only, but then the band edges stick out beyond the shaft width? Shaft fill width 18 → x from -9 to 9. Band rect x=-13..13 is wider than the shaft, which looks like tape wrapping. With navy stroke it looks intentional. Keep stroke 4.

Actually maybe put the tape near the blade (blade tape) instead — typical goalies/tape at blade. Let's put a couple of bands near the top of the shaft (grip) — fine as is.

Now the owl. Full markup:

<!-- Feet first? -->
Order: sticks → body → wings → belly → feet → head → tufts (draw tufts before head? tufts must be behind head circle to blend; since same fill color, order doesn't matter much, but the tuft's inner edge line would be visible if drawn on top of head with a stroke. If no stroke, seamless).

Plan:
1. Sticks
2. Body ellipse (navy) + wing shapes (lighter navy #17406B?) 
3. Belly (light)
4. Feet (amber) — drawn over body bottom
5. Head circle (navy) + tufts (navy) — drawn on top of body, hiding neck seam
6. Facial disc (light)
7. Eyes, brows, beak
8. Banner + text

Wait, feet drawn over the body would look like they're in front of the body at the bottom — that's fine for a front-facing owl (feet visible at bottom).

Actually let's put feet slightly below body bottom so only toes show: body bottom = 370+108 = 478. Toes at y ~ 476-492. And banner top at 505. OK.

Feet design: three toes each side, splayed:
Left foot: 
<g fill="#F2A63B" stroke="#0B1B2B" stroke-width="5" stroke-linejoin="round">
  <path d="M262,470 L250,492 L274,492 Z"/> hmm triangle toes look odd.

Let me use ellipses rotated:
<g fill="#F2A63B" stroke="#0B1B2B" stroke-width="5">
  <ellipse cx="240" cy="480" rx="13" ry="17" transform="rotate(-20 240 480)"/>
  <ellipse cx="262" cy="486" rx="13" ry="19"/>
  <ellipse cx="284" cy="480" rx="13" ry="17" transform="rotate(20 284 480)"/>
</g>
Right foot mirrored: cx 316, 338, 360.
Hmm, feet centers at y=480-486 with ry 17-19 → bottom at ~497-505. Banner top at 505 — tight. Let's raise: cy 474 and 480, ry 16/18 → bottoms ~ 496. Good.

Actually the owl body bottom is 478 so the toes will overlap the body significantly. Toes drawn over the body: they'd appear as amber blobs on the navy bottom of the body — looks like feet in front. Acceptable and cute. But maybe better to just have the feet below the body silhouette (peeking out). Set foot cy = 486 and 490 → bottoms ~ 504-508, overlapping banner top 505. Hmm.

Alternative: shrink the body: cy 365, ry 105 → bottom 470. Feet at cy 480/484 → bottoms 498-502. Banner top 508. Let's finalize:

- Body: ellipse cx 300 cy 368 rx 110 ry 104 → bottom 472, top 264.
- Head: circle cx 300 cy 222 r 110 → top 112, bottom 332. Overlaps body ✓.
- Tufts: adjust to head circle (300,222) r110.
  Left tuft: base points inside: (218,160): dist sqrt(82²+62²)=sqrt(6724+3844)=102.8 ✓; (272,136): dist sqrt(28²+86²)=90 ✓. Tip (192,86): dist sqrt(108²+136²)=173 ✓ outside.
  Tuft path: M 192,86 C 204,120 214,142 224,166 C 244,152 260,144 278,136 C 250,116 216,98 192,86 Z
  Hmm this shape: starts at tip (192,86), curves down-right to (224,166) [the inner base], then to (278,136) [upper right base], then curves back to the tip. That forms a triangular tuft pointing up-left. Good.
  Right tuft mirrored: M 408,86 C 396,120 386,142 376,166 C 356,152 340,144 322,136 C 350,116 384,98 408,86 Z
- Wings: body edges now: left edge x=190 at y=368.
  Left wing: M 232,282 C 194,314 172,372 184,438 C 190,464 212,474 226,462 C 214,410 214,344 240,300 Z
  Let me sanity check that this stays roughly inside the body ellipse. Body ellipse: (x-300)²/110² + (y-368)²/104² = 1.
  Point (184,438): ((116/110)² + (70/104)²) = 1.112+0.453=1.565 > 1 → outside the ellipse. So the wing extends outside the body silhouette at the lower left. That's okay-ish (wing overlapping edge), but it may look like a bump. Let's design the wings to be mostly inside the body, forming a visible wing panel with a lighter navy fill. Let's compute wing to hug inside:
  Left wing: outer edge following the ellipse from angle... Let's parametrize ellipse: point at angle θ from center: (300+110cosθ, 368+104 sinθ) with θ measured downward positive y. 
  θ=140° (upper-left): (300-84.3, 368-66.9)=(215.7, 301.1)
  θ=180° (left): (190, 368)
  θ=230° (lower-left): (300-70.7, 368+79.7)=(229.3, 447.7)
  Hmm θ in standard: y = cy + ry sinθ; for lower-left, θ=130°? Let's use: x = 300 + 110 cos a, y = 368 - 104 sin a. For a=150°: x=300-95.3=204.7, y=368-52=316. For a=210°: x=300-95.3=204.7, y=368+52=420. For a=180: (190,368). For a=240: x=300-55=245, y=368+90=458.
  
  Wing shape: outer arc along the ellipse from a=150° (204.7,316) to a=245° (253.5, 462) then inner edge back up. Let's construct:
  M 216,296 
  C 196,330 190,380 200,430   (outer edge, slightly inside the ellipse)
  C 206,456 226,468 240,458   (bottom curve)
  C 228,410 226,352 246,306   (inner edge going back up)
  Z
  Check points inside ellipse: (200,430): ((100/110)²+(62/104)²)=0.826+0.355=1.18 >1 → slightly outside. Let me pull inward: use (210,424): (8100/12100=0.669)+(56²=3136/10816=0.29)=0.96 ✓ inside. 
  
  Let me define the wing more simply: a crescent shape:
  M 222,290 C 200,326 194,382 206,436 C 214,462 238,466 246,444 C 232,398 232,340 252,300 Z
  Check (206,436): (94²/12100=0.731)+(68²/10816=0.428)=1.16 → outside. Ugh. The ellipse is only 110 wide; a wing needs to fit within. Let's compute the ellipse boundary at y=436: (436-368)/104 = 0.654 → cos component = sqrt(1-0.4277)=0.756 → x = 300 - 110*0.756 = 216.8. So at y=436 the left edge of the body is x=216.8. So the wing's outer edge must be ≥ 216.8 at that y. So use 222 instead of 206:
  
  Wing path: M 224,292 C 210,326 206,380 216,432 C 222,456 244,462 250,442 C 238,398 236,340 254,302 Z
  Check (216,432): boundary at y=432: (64/104)=0.615, sqrt(1-0.378)=0.789 → x=300-86.8=213.2. So 216 > 213.2 ✓ inside (barely).
  Check (224,292): boundary at y=292: (76/104)=0.731 → sqrt(1-0.534)=0.683 → x=300-75=225. Hmm the boundary at y=292 is x=225, and the wing point is 224 — just outside by 1px. Close enough; slight overlap of the head anyway (head circle covers down to y=332 at center; at y=292 the head circle: (292-222)=70 → sqrt(110²-70²)= sqrt(12100-4900)=84.9 → head spans x 215..385 at y=292). So the wing's top area is hidden behind the head circle anyway. Good.
  Check (216,432) fine. (250,442): boundary at 442: (74/104)=0.712→sqrt(1-0.507)=0.702→x=300-77.2=222.8; 250>222.8 ✓ inside.

  Right wing mirrored: M 376,292 C 390,326 394,380 384,432 C 378,456 356,462 350,442 C 362,398 362,340 346,302 Z

  Fill wings with #1B4A72 (mid navy) to differentiate from body #0F2B47? Let's set: body/head/tufts fill = #12304F (dark navy), wings = #1D4E7A? Hmm, wings slightly lighter reads better. Let's do body #132F4C, wings #1E4B76.

- Belly: ellipse cx 300 cy 400 rx 58 ry 66, fill #DCEAF3, maybe with a scalloped pattern of small chevrons in #A9C7DB. Belly center 400, ry 66 → 334..466; head bottom is 332, so no overlap ✓. Body boundary: at y=466, (98/104)=0.942 → sqrt(1-0.888)=0.335 → x=300±36.9. Belly rx at y=466 is 0 (it's the tip) — fine, belly tip is within.
  Check belly at y=400: rx 58 → x 242..358, body boundary fine.
  Feather chevrons: small "V" strokes: e.g. paths M 276,372 L 300,392 L 324,372 (stroke #A9C7DB width 6, fill none) — three rows: y=372, 404, 436 with narrower widths. Let's do:
  Row1: M 274,368 Q 300,388 326,368 (stroke)
  Row2: M 272,400 Q 300,420 328,400
  Row3: M 278,432 Q 300,450 322,432
  Stroke #9FC0D6, width 6, linecap round, fill none. But these must be clipped to the belly. At y=450 belly half-width: ellipse: (450-400)/66=0.757 → sqrt(1-0.573)=0.653 → rx_eff = 58*0.653=37.9 → x from 262 to 338. Row3 spans 278..322 ✓ inside. Row 2 at y=420: (20/66)=0.303→sqrt(1-0.092)=0.953→rx_eff=55.3 → 244.7..355. Row2 spans 272..328 ✓.
  Row1 at y=388: (12/66)=0.18→0.984→57 → ✓.
  Good.

- Facial disc: two circles cx 266/334, cy 218, r 56? Head center (300,222) r110. Disc circles r 56 centered (264,220) and (336,220): extents x 208..392 (head at y=220: 300±110 → 190..410 ✓ inside); y from 164 to 276 (head y range 112..332 ✓). Good.
  Fill #DCEAF3 (same as belly), maybe stroke none.
  Add a mid-tone outline around disc: stroke #A9C7DB width 4? With two overlapping circles, the stroke would show the intersection arcs inside. Better: no stroke, or draw the disc as a single path. Let's use a single heart-shaped disc path:
  M 300,150 C 340,150 380,172 388,208 C 396,246 372,286 336,296 C 316,302 284,302 264,296 C 228,286 204,246 212,208 C 220,172 260,150 300,150 Z
  That's basically an oval-ish shape with a slight dip at top. Simpler: use an ellipse cx300 cy224 rx 92 ry 74? Then eyes on it. Hmm, but the classic owl facial disc looks like a rounded heart. Let's just use the two-circle union approach without stroke — cleaner and safe. Two overlapping circles filled the same color: union has no internal seam since same fill and no stroke. ✓

  So: <g fill="#DCEAF3"><circle cx="264" cy="220" r="56"/><circle cx="336" cy="220" r="56"/></g>
  Plus maybe a subtle top edge? Fine.

- Eyes: sclera white circles r 27 at (266,220) and (334,220). Wait the disc circles centered at 264 and 336; let's put eyes at (268,222) and (332,222), r 26. Iris amber r 17, pupil #0B1B2B r 9, highlight white circle r 4.5 at offset (-6,-6) relative to eye center. Also navy outline ring around the sclera: stroke #0B1B2B width 5.
  Hmm, distance between eye centers = 64, r=26 each → gap 12 ✓.
  Make the pupils look forward/slightly cross-eyed for character? Keep centered.
  Add a "determined" eyelid: navy shape covering the top of each eye: e.g., a path that covers the top-left third. That plus brows may be too much. Let's do brows only (outside the eyes on the disc) as thick navy angled strokes:
  Left brow: M 232,186 Q 258,176 288,192 — with stroke #0B1B2B width 11, linecap round. This is on the light disc; gives an angry/determined look (inner end lower at y=192 vs outer at 186... hmm the brow slopes down toward the center: outer (232,186) higher, inner (288,192) lower ✓ angry).
  Right brow: M 368,186 Q 342,176 312,192.
  Hmm, but eyes top at 196 (222-26). Brow inner ends at y≈192 near x=288/312 — just above the eyes. OK.

  Maybe better to make brows part of the head color to look like heavy brow ridges. Navy #0B1B2B is darker than the head #132F4C — it'll look like dark brows on the light disc. Fine.

- Beak: amber kite: M 300,250 L 320,278 L 300,318 L 280,278 Z. But eyes bottom at 248, so the beak top at 250 is right below. The beak overlaps the disc bottom (disc extends to 276). Fine. Add a navy outline stroke 5. Also add a darker line for the beak center: M 300,250 L 300,318 stroke #C77F1E width 3? Or a small dark line at the middle. Let's add subtle: <path d="M300,258 L300,312" stroke="#C87F22" stroke-width="4" stroke-linecap="round"/>. Hmm, maybe not necessary. I'll add a subtle darker amber lower half: path M 280,278 L 300,318 L 320,278 Z fill #E08E22? Let's do beak main #F5B544 and lower part slightly darker. Simpler: single amber with navy outline plus a short vertical line.

- Maybe add a hockey helmet? No.

- Banner: 
  Tails (behind): 
  Left: M 130,512 L 66,512 L 90,543 L 66,574 L 130,574 Z fill #0B1B2B? Let's make tails darker navy #0E2338, banner main navy #132F4C with amber border? Let's do:
  - Banner main: rect-ish with slightly rounded corners: path M 116,506 L 484,506 L 484,576 L 116,576 Z — plus a stroke amber width 5? Let's do: main banner fill #12304F, stroke #F2A63B width 6 (inner border look). And tails fill #12304F with stroke #F2A63B width 6? Tails typically behind the main banner and slightly darker. Let's draw tails first with fill #0E2439 stroke none, then main banner with amber stroke.
  
  Actually a cleaner look: banner main = amber (#F2A63B) with navy text, tails navy. High contrast, nice pop. Let's do: main banner fill #F2A63B, no stroke (or thin navy stroke 4 for definition), text navy #12304F. Tails fill #12304F. That gives good color rhythm (navy owl, amber banner).

  Hmm, but the amber feet + amber banner + amber beak/eyes: consistent team palette ✓.

  Banner geometry: main rect from x=112 to 488, y=506 to 578 (height 72). Tails: left tail from x=112 outward to x=52 with a notch; right mirrored.
  Left tail path: M 112,514 L 52,514 L 76,542 L 52,570 L 112,570 Z — this is behind the main banner (main banner covers x≥112 so the seam is hidden).
  Right tail: M 488,514 L 548,514 L 524,542 L 548,570 L 488,570 Z.
  Hmm, the tails at y 514-570 vs main 506-578: tails are inset vertically → gives a nice ribbon look.
  
  Wait: the notch. The tail's outer edge has a V cut inward: points (52,514) → (76,542) → (52,570): that's the notch cut into the tail from the left edge ✓. Good, classic.

  Text: <text x="300" y="553" font-family="'Trebuchet MS', 'Verdana', 'DejaVu Sans', sans-serif" font-size="38" font-weight="700" fill="#12304F" letter-spacing="2" text-anchor="middle" textLength="330" lengthAdjust="spacingAndGlyphs">OWAYO EULERS</text>
  Banner main inner width 376 (112..488) minus padding → textLength 330 fits centered: 300±165 → 135..465 ✓ within 112..488.
  Vertical: baseline at y=553; cap height ~ 0.72*38 = 27 → text top ≈ 526, bottom ≈ 553+ ~2 (descender none for caps). Banner 506..578 → center 542; caps center should be ~542 → baseline = 542 + 27/2 ≈ 555. Use y=554.

Hmm, letter-spacing attribute is a presentation attribute in SVG 1.1/2 — supported. Combined with textLength it might conflict, but renderers generally handle. Maybe drop letter-spacing to avoid conflict, keep textLength. I'll keep letter-spacing="1.5" — should be fine. Actually to be safest, I'll drop letter-spacing and rely on textLength.

Maybe add a second smaller text element like "EST. 1994"? No.

Should I add the team name also in an arc above? No.

One more consideration: "Owayo" — maybe a play on "owls"? The name "Eulers" suggests Euler. Fine.

Maybe add small ice skate or puck detail? Not needed.

Let me also double check the stick tops don't collide with tufts: left stick top at (225.8, 21.8) with stroke width 28 → the top end is a round cap around (226,22) radius 14 → spans y 8..36, x 212..240. Left tuft tip at (192,86). No overlap ✓. Right stick top (374.2, 21.8) vs right tuft tip (408,86) ✓.

The stick shafts pass behind the head: at y=112 (head top), the left stick's shaft center line: parametrize from (300,250) direction toward (225.8,21.8): the shaft crosses x=300-... Let's see: the shaft at y=150: t such that y = 250 - 228.2*t... let's param: point = (300,250) + t*(-74.2, -228.2) for t in [0,1] (t=1 at top). At t=0.45: (266.6, 147.3). Is that inside the head circle? dist from (300,222): sqrt(33.4²+74.7²)=81.8 < 110 → yes inside → hidden behind head. Good, the shaft disappears behind the head at some point and reappears... no, it emerges above the head. At t=0.7: (248, 90.3): dist from (300,222) = sqrt(52²+131.7²)=141.6 >110 → outside ✓ visible. So the shaft is visible above the head silhouette between about y<... crossing the circle boundary. Nice, looks like the stick passes behind the head. 

But wait — the tufts. The left tuft covers (192,86) to (278,136) region. The stick shaft at y≈100 is around x=243 (t=0.66: (251, 99.4)). The tuft region: is (251,99) inside the tuft triangle? The tuft spans from tip (192,86) to base points (224,166),(278,136). Point (251,99) — the tuft's upper edge goes from (192,86) curving to (278,136)... Let's evaluate: the tuft is a triangle-ish with vertices roughly (192,86), (224,166), (278,136). Is (251,99) inside? Edge from (192,86) to (278,136) (the top edge, curved): at x=251, this edge is at y≈120 (roughly linear interpolation: t=(251-192)/86=0.686 → y=86+0.686*50=120.3). Point (251,99) is above that edge → outside the triangle ✓. So the stick will be visible crossing above the tuft. Fine, minor visual overlap; it will look like the stick passes behind the tuft/head. Acceptable.

Hmm, but there's a risk it looks cluttered. Alternatively make the sticks shorter so the tops are just above the head/tufts. Let's shorten shaft to y=-200 local: top = (300,250)+ (0,-200) rotated -18 = (-61.8, -190.2) → (238.2, 59.8). Then the top is at y≈60, which is in the tuft region... the tuft tip is at 86 and the tuft top edge at x=238 is y≈109. So the shaft top (238,60) would be above the tuft ✓ visible clearly with the round cap. Hmm, then the shaft crosses the tuft. Either way there's an overlap. 

I think it's fine and looks intentional (sticks behind the mascot). Let's keep shaft length -235 → top ≈ (227.3, 26.7)? Let's compute: (0,-235) rotated -18 → x'= -235*0.309 = -72.6, y' = -235*0.951=-223.5 → (227.4, 26.5). Good.

Blade: local path "M0,38 C0,80 14,100 38,112 L148,162". Check the blade tip position: computed (492,356) for (148,162). Let me recompute: rotate(-18) of (148,162): x' = 148*0.951 + 162*0.309 = 140.7 + 50.1 = 190.8; y' = -148*0.309 + 162*0.951 = -45.7 + 154.1 = 108.4. → (490.8, 358.4) ✓ within 600.

And mirrored: (109.2, 358.4) ✓.

Now, do the blades cross the banner? Blade at y≈358 near the wing/body; the banner starts at 506 ✓ no overlap.

Do the sticks' blades emerge visibly? The right blade passes behind the body: at local y where the rotated point enters the body ellipse... The blade goes from (315,298)-ish region out to (491,358). Body/wing covers roughly x<410 at y≈340. So visible portion from x≈405 to 491 — about 85px of blade plus tip. Plus the navy outline. It reads OK. To make it read better, maybe raise the crossing point and shorten so the blades are more visible? Alternatively, angle the sticks so the blades are lower/more outward. Let's rotate more: rotate(-28): 
top (0,-235): x' = -235*sin28 = -110.3, y' = -235*cos28 = -207.5 → (189.7, 42.5). 
blade tip (148,162): x' = 148*cos28 + 162*sin28 = 130.7 + 76.1 = 206.8; y' = -148*sin28 + 162*cos28 = -69.5 + 143.1 = 73.6 → (506.8, 323.6). Hmm blade tip higher (y=324) — it would be more hidden behind the body? At y=324, the head circle: (324-222)=102 → half-width = sqrt(110²-102²)= sqrt(12100-10404)=41 → head spans 259..341 at y=324. So the blade at y≈324 near x=341 onward is visible. Better visibility! And the mirrored blade tip at (93.2, 323.6).

With rotate(-28), the X is wider and the tops at (189.7,42.5) and (410.3,42.5) — outside the head? The head at y=42 is nothing (head top 112). So the tops are visible clearly at the top-left and top-right. Do they collide with tufts? Left tuft tip (192,86); the stick top is at (190,42) — directly above the tuft tip. The shaft then passes near the tuft. At local t: point = (300,250) + t*(-110.3, -207.5). At y=86: t = (250-86)/207.5 = 0.79 → x = 300 - 87.1 = 212.9. So the shaft passes through (213,86) which is near the left tuft tip (192,86) — the tuft spans from (192,86) toward (224,166)... point (213,86): is it inside the tuft? The tuft's top edge from (192,86) to (278,136): at x=213, y≈97.7. The point (213,86) is above the top edge → outside ✓. So it just grazes near the tuft tip. Slight visual proximity but fine.

Hmm, with rotate(-28) the sticks look more like a wide X. Let me use rotate(-24) as a compromise:
top (0,-235): x' = -235*0.4067 = -95.6, y' = -235*0.9135 = -214.7 → (204.4, 35.3)
blade tip (148,162): x' = 148*0.9135 + 162*0.4067 = 135.2 + 65.9 = 201.1; y' = -148*0.4067 + 162*0.9135 = -60.2 + 148.0 = 87.8 → (501.1, 337.8)
Blade at y=338: head half-width at 338: (116) > 110 → the head doesn't reach y=338. Body ellipse at y=338: (368-338)/104=0.288 → sqrt(1-0.083)=0.958 → half-width 105 → body spans 195..405. So the blade becomes visible from x≈405 to 501 → ~96px visible ✓ good.

Let's go with rotate(-24) and mirrored.

Also add grip tape bands: local y=-205..-165 region: two rects: y=-208 h=13 and y=-188 h=13, x=-13 w=26. These will appear near the top of the shafts.

Hmm, wait: with rotate(-24) and the shaft top at local y=-235, the bands at -208..-175 are just below the top ✓.

Let me also consider adding a thin "tape" wrap near the blade in amber too. Skip.

Now let me write the final SVG.

Also I should double check the disc/eyes don't look weird relative to the beak. Eyes at (268,222) and (332,222) r=26 with amber iris r=17 and pupil r=9. The beak from (300,250) — the beak's top vertex is between the eyes; eyes' inner edges at x=294 and 306 with the beak top at (300,250) — eyes bottom at 248. Beak top vertex (300,250) is 2px below eye bottoms and horizontally between them. It might look cramped; the beak's top width... Let's make the beak start lower: M 300,254 L 322,282 L 300,320 L 278,282 Z. The beak is a kite pointing down. Between the eyes there's a gap of 12px at y=222 — the beak top at y=254 is below. OK.

Also, maybe make the beak a bit smaller and add a dark line under it. Fine.

Add nostrils? Skip.

Let me finalize the brow strokes: left brow from (234,190) to (290,206)? Let's compute for angry look: outer higher. Left brow: M 232,184 Q 262,180 292,200 → stroke width 12, round caps, fill none, color #0B1B2B. Hmm at (292,200) it's close to the eye at (268,222) r26 → the eye's top-left boundary... distance from (292,200) to (268,222) = sqrt(576+484)=32.5 > 26 ✓ outside the eye. Good.
Right brow mirrored: M 368,184 Q 338,180 308,200.

Hmm, these brows might look like eyebrows floating. That's typical in mascot art (angry brows). Fine.

Alternatively skip brows and add eyelid shading. I'll keep the brows — they give the sports "tough" feel.

Now let me also think about whether the light facial disc + white eyes + amber irises look good. Yes.

Let me write it all out.

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="600" height="620" viewBox="0 0 600 620" role="img" aria-labelledby="ttl dsc">
  <title id="ttl">Owayo Eulers – Eishockey-Logo</title>
  <desc id="dsc">Stilisierter Eiskauz vor zwei gekreuzten Eishockeyschlägern, darunter ein Banner mit dem Schriftzug „OWAYO EULERS". Kein Hintergrund (transparent).</desc>

  <!-- ===== GEKREUZTE SCHLÄGER ===== -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <!-- linker Schläger -->
    <g transform="translate(300 250) rotate(-24)">
      <path d="M0,-235 L0,38 C0,80 14,100 38,112 L148,162" stroke="#0B1B2B" stroke-width="28"/>
      <path d="M0,-235 L0,38 C0,80 14,100 38,112 L148,162" stroke="#C9D9E6" stroke-width="18"/>
      <g fill="#F2A63B" stroke="#0B1B2B" stroke-width="4">
        <rect x="-13" y="-208" width="26" height="13" rx="3"/>
        <rect x="-13" y="-186" width="26" height="13" rx="3"/>
      </g>
    </g>
    <!-- rechter Schläger (gespiegelt) -->
    <g transform="translate(300 250) scale(-1 1) rotate(-24)">
      ... same ...
    </g>
  </g>
```
Careful: putting fill="none" on the outer group then overriding with fill on inner g — fine.

Note: transform="translate(300 250) scale(-1 1) rotate(-24)" — valid syntax (space-separated numbers allowed in transform lists? Yes, commas or whitespace both allowed).

Let me write it fully and carefully, then double-check numbers.

Final assembly:

1. sticks
2. body ellipse #132F4C
3. wings #1E4B76
4. belly #DCEAF3 + chevrons #A9C7DB
5. feet amber
6. head circle + tufts #132F4C
7. facial disc #DCEAF3 (two circles)
8. eyes
9. brows
10. beak
11. banner tails + banner + text

Order note: feet should be drawn before the body? No — after body so visible. But the body is drawn before feet, so feet on top ✓.

Wait: head circle drawn after body means the head overlaps the body top ✓. Wings drawn after body, before head — wings' tops hidden by head ✓.

Let me write out the feet with a mirrored group. I'll write them explicitly.

Left foot toes: ellipses at (244,478) rot -18, (266,484), (288,478) rot 18. Right foot: (356,478) rot 18, (334,484), (312,478) rot -18. With ry 18 → bottoms at 496 and 502. Banner top at 506 ✓ ok.

Hmm, the middle toe bottom at 484+19=503. Banner top 506 ✓.

Actually, let's double check the body bottom: 368+104 = 472. Toes centered at 478-484 with ry 18-19: they span 459..503 — so they overlap the body's bottom by ~13px, and protrude 31px below. Looks like feet in front of the body ✓.

Add a slight navy outline to the toes (stroke #0B1B2B width 4) ✓.

Text font stack: "Verdana, 'DejaVu Sans', 'Trebuchet MS', sans-serif". Note quotes inside the attribute — need to use single quotes inside double-quoted attribute ✓.

Now, the letter-spacing: I'll include letter-spacing="1" and textLength="336". Hmm, mixing may cause some renderers to ignore textLength. Let's just use textLength + lengthAdjust="spacing" (adjusts spacing only, keeping glyph shapes) — that's safer than spacingAndGlyphs for avoiding distortion. With spacing adjustment, if the font is much wider, glyphs might overlap. font-size 38 for 12 characters: in Verdana bold, average advance ≈ 0.72em → 12*27.4 = 329 + 11 gaps*1 = 340. textLength 336 → roughly no change. In DejaVu Sans Bold, avg ~0.72em too. OK. Use lengthAdjust="spacingAndGlyphs" to be safe against overflow? If a fallback font is very wide, spacingAndGlyphs compresses glyphs to fit; that guarantees fit. I'll use spacingAndGlyphs.

Let me set textLength="330".

Alternatively, avoid textLength entirely and use font-size 34 with letter-spacing 2. Estimated width: 12 chars * 0.7 * 34 = 286 + 22 = 308 ✓ fits in 376. Simpler and safe. But if the font is wider (e.g., Impact-like fallback?) — the fallback is sans-serif which is typically ~0.6-0.75em. 34*0.75*12=306+22=328 ✓ fits.

I'll use font-size 36, letter-spacing 2, and textLength 336 lengthAdjust spacingAndGlyphs. Best of both: guarantees fit within the banner (112..488 = 376 wide, text 336 → 20px margins each side ✓).

Hmm, is textLength with lengthAdjust="spacingAndGlyphs" well supported? Yes in browsers, resvg, librsvg (partially). OK.

Let me finalize the whole thing. I'll also add a subtle ice-blue highlight on the owl's head (a lighter navy patch) for depth? Maybe a lighter navy "chevron" pattern on the head? Keep it simple but add one detail: a lighter navy crest/brow band across the head above the eyes? The brows already do that.

Maybe add small amber "cheek" accents? Nah.

One more idea: add a tiny detail that this is a hockey team: the owl could wear... no, sticks are enough. Maybe add a puck under the banner? Could add a small puck between the banner and owl? It'd be cluttered. Skip.

Let me write the final SVG code.

Double-check the wing paths' mirroring:
Left: M 224,292 C 210,326 206,380 216,432 C 222,456 244,462 250,442 C 238,398 236,340 254,302 Z
Mirror x → 600 - x: M 376,292 C 390,326 394,380 384,432 C 378,456 356,462 350,442 C 362,398 362,340 346,302 Z ✓

Tuft mirroring:
Left: M 192,86 C 204,120 214,142 224,166 C 244,152 260,144 278,136 C 250,116 216,98 192,86 Z
Right: M 408,86 C 396,120 386,142 376,166 C 356,152 340,144 322,136 C 350,116 384,98 408,86 Z ✓

Hmm wait, the last curve of the left tuft: from (278,136) C 250,116 216,98 → back to (192,86). This closes along the top edge. The tuft shape: vertices tip (192,86), then down to (224,166), then to (278,136), then back along the top to (192,86). Is this a valid non-self-intersecting shape? The path goes tip → inner base → outer base?? Hmm: (224,166) is lower-left-ish, (278,136) is to the right and up. The top edge from (278,136) back to (192,86) is the upper boundary. So the shape is a triangle with vertices (192,86), (224,166), (278,136) — a triangle pointing up-left ✓. The base edge from (224,166) to (278,136) is inside the head circle? (224,166): dist from (300,222) = sqrt(76²+56²)=94.4 <110 ✓. (278,136): dist sqrt(22²+86²)=88.8 ✓. Both inside → the triangle's base is inside the head, so the union is seamless ✓. But wait, does the triangle's edge from tip (192,86) to (224,166) and the head circle boundary intersect properly? The tuft pokes out of the head between the two points where the head circle crosses the triangle edges. The head circle at (192,86)... dist from center = sqrt(108²+136²)=173.6 → outside ✓. Fine, tuft appears as a spike from the head. ✓

But hmm: does the tuft look like it grows from the head's upper-left? The tuft occupies the region from the head's upper-left boundary outward. The head circle at angle... the point (224,166) relative to center is (-76,-56) → up-left at ~143°. And (278,136) → (-22,-86) → ~104°. So the tuft base spans from 104° to 143° on the head's upper-left ✓ and the tip at (192,86) → (-108,-136) → up-left ✓. Good.

The right tuft mirrors ✓.

Now, maybe make the tufts taller/sharper. Tip (192,86) with base ~ (224,166)-(278,136): the tuft length ≈ from base midpoint (251,151) to tip (192,86) = sqrt(59²+65²)=87.7, base width = sqrt(54²+30²)=61.8. A fairly stout tuft ✓ good.

Let me also add an inner ear detail (lighter navy smaller triangle inside each tuft)? Skip.

Let me now think about the head fill vs body fill — same color #132F4C, so the head+body merge into one silhouette ✓.

Belly ellipse fill #DCEAF3 with maybe a thin outline #A9C7DB width 3? Might look nice. Let's add stroke="#B7D2E4" stroke-width="3".

Facial disc: two circles fill #DCEAF3, no stroke.

Add a subtle navy outline where the disc meets? No.

Ok, also consider adding a small "V" notch pattern at the top of the belly to suggest feathers - already chevrons.

Final check on the eyes: sclera fill white #FFFFFF, stroke #0B1B2B width 5. Iris #F2A63B r 17 (no stroke or thin dark stroke?). Pupil #0B1B2B r 9. Highlight #FFFFFF r 4.5 at (eye_cx - 7, eye_cy - 7)? On the amber iris, a white highlight at upper-left ✓.

Let me write the code now.

Also: should the logo have any background circle for "einfarbiger Hintergrund"? They said preferably no background. I'll deliver transparent and mention nothing (just the SVG in a code block, per instructions: "Antworte mit genau einem vollständigen SVG-Dokument in einem Codeblock"). Hmm — "Antworte mit genau einem vollständigen SVG-Dokument in einem Codeblock" — so I should output ONLY the code block, no extra prose? "genau einem" = exactly one SVG document. I think adding a brief sentence might violate "Antworte mit genau einem ... in einem Codeblock". Safest: output only the code block. Maybe I can include comments inside the SVG for explanation. Yes — put explanatory comments inside the SVG.

Let me write the final code.

Also I should double check the disc circles r=56 at cy=220 vs eyes: disc covers y 164..276. Beak from 254 to 320 — the beak extends below the disc bottom (276) onto the navy head. That's fine (a beak over the head color? It would look like the beak is partly outside the facial disc). Hmm, for a better look maybe extend the disc downward a bit or make the beak shorter. Let's make the beak: M 300,252 L 320,278 L 300,312 L 280,278 Z — bottom at 312, still below the disc bottom 276. Let's add a third disc circle at the bottom center to make the disc extend: circle cx 300 cy 250 r 40? That would extend the disc to y=290 in the middle. Actually a facial disc shape: union of two big circles plus a lower central extension. Let's add circle cx=300 cy=246 r=44 → covers y 202..290, x 256..344. Union: disc bottom in the middle at 290. Beak bottom at 312 still exceeds by 22. Hmm, that's fine actually — owls' beaks are below the facial disc, poking out. But on the dark navy head, an amber beak is still visible ✓. Actually that's normal: the beak sticks out below the facial feathers. Fine, keep as is with two disc circles only, and beak bottom 312. Head bottom is 332, so the beak stays within the head ✓.

Let me reduce the beak a bit: M 300,252 L 319,279 L 300,310 L 281,279 Z.

Everything checks. Write it.

Actually, one more consideration: the eyes at (268,222) and (332,222) with r=26 — inside the disc circles (r 56 centered 264/336, cy 220) ✓ eyes fully inside the disc? Eye at (268,222) r 26: extents 242..294 x, 196..248 y. The left disc circle covers center (264,220) r56: distance from eye edge points... The eye's leftmost point (242,222): distance from (264,220) = sqrt(484+4)=22.1 <56 ✓ inside. Top (268,196): dist sqrt(16+576)=24.3 ✓. So the eyes are well within the disc ✓ with ~34px margin. Good.

Brows: at (232,184) to (292,200) — check within the disc: (232,184): distance from (264,220) = sqrt(1024+1296)=48.2 < 56 ✓ inside. (292,200): distance from (264,220)= sqrt(784+400)=34.4 ✓. Good, brows sit on the disc.

Final answer code. Let me write it completely and carefully.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="600" height="620" viewBox="0 0 600 620" role="img" aria-labelledby="titel beschreibung">

  <!-- ============================================================
       OWAYO EULERS – Eishockey-Logo
       Motiv: Eiskauz vor zwei gekreuzten Eishockeyschlägern,
       darunter ein Banner mit dem Teamnamen.
       Hintergrund: KEIN Hintergrund (vollständig transparent).
       Farben: Dunkelblau #132F4C / Eisblau #DCEAF3 / Bernstein #F2A63B
       ============================================================ -->

  <title id="titel">Owayo Eulers – Eishockey-Logo</title>
  <desc id="beschreibung">Ein stilisierter Eiskauz vor zwei gekreuzten Eishockeyschlägern, darunter ein Banner mit dem Schriftzug OWAYO EULERS.</desc>

  <!-- ---------- GEKREUZTE EISHOCKEYSCHLÄGER (hinter der Eule) ---------- -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">

    <!-- linker Schläger -->
    <g transform="translate(300 250) rotate(-24)">
      <path d="M0,-235 L0,38 C0,80 14,100 38,112 L148,162" stroke="#0B1B2B" stroke-width="28"/>
      <path d="M0,-235 L0,38 C0,80 14,100 38,112 L148,162" stroke="#C9D9E6" stroke-width="18"/>
      <g fill="#F2A63B" stroke="#0B1B2B" stroke-width="4">
        <rect x="-13" y="-208" width="26" height="13" rx="3"/>
        <rect x="-13" y="-186" width="26" height="13" rx="3"/>
      </g>
    </g>

    <!-- rechter Schläger (gespiegelt) -->
    <g transform="translate(300 250) scale(-1 1) rotate(-24)">
      <path d="M0,-235 L0,38 C0,80 14,100 38,112 L148,162" stroke="#0B1B2B" stroke-width="28"/>
      <path d="M0,-235 L0,38 C0,80 14,100 38,112 L148,162" stroke="#C9D9E6" stroke-width="18"/>
      <g fill="#F2A63B" stroke="#0B1B2B" stroke-width="4">
        <rect x="-13" y="-208" width="26" height="13" rx="3"/>
        <rect x="-13" y="-186" width="26" height="13" rx="3"/>
      </g>
    </g>
  </g>

  <!-- ---------- KÖRPER ---------- -->
  <ellipse cx="300" cy="368" rx="110" ry="104" fill="#132F4C"/>

  <!-- Flügel -->
  <path d="M224,292 C210,326 206,380 216,432 C222,456 244,462 250,442 C238,398 236,340 254,302 Z" fill="#1E4B76"/>
  <path d="M376,292 C390,326 394,380 384,432 C378,456 356,462 350,442 C362,398 362,340 346,302 Z" fill="#1E4B76"/>

  <!-- Brust / Bauch mit Federsassatz -->
  <ellipse cx="300" cy="400" rx="58" ry="66" fill="#DCEAF3" stroke="#B7D2E4" stroke-width="3"/>
  <g fill="none" stroke="#A9C7DB" stroke-width="6" stroke-linecap="round">
    <path d="M276,366 Q300,386 324,366"/>
    <path d="M272,398 Q300,418 328,398"/>
    <path d="M278,430 Q300,448 322,430"/>
  </g>

  <!-- ---------- FUßEN / KRALLEN ---------- -->
  <g fill="#F2A63B" stroke="#0B1B2B" stroke-width="4">
    <ellipse cx="244" cy="478" rx="12" ry="17" transform="rotate(-18 244 478)"/>
    <ellipse cx="266" cy="484" rx="12" ry="19"/>
    <ellipse cx="288" cy="478" rx="12" ry="17" transform="rotate(18 288 478)"/>
    <ellipse cx="356" cy="478" rx="12" ry="17" transform="rotate(18 356 478)"/>
    <ellipse cx="334" cy="484" rx="12" ry="19"/>
    <ellipse cx="312" cy="478" rx="12" ry="17" transform="rotate(-18 312 478)"/>
  </g>

  <!-- ---------- KOPF MIT BÜSCHELN ---------- -->
  <g fill="#132F4C">
    <path d="M192,86 C204,120 214,142 224,166 C244,152 260,144 278,136 C250,116 216,98 192,86 Z"/>
    <path d="M408,86 C396,120 386,142 376,166 C356,152 340,144 322,136 C350,116 384,98 408,86 Z"/>
  </g>
  <circle cx="300" cy="222" r="110" fill="#132F4C"/>

  <!-- ---------- GESICHTSSCHEIBE ---------- -->
  <g fill="#DCEAF3">
    <circle cx="264" cy="220" r="56"/>
    <circle cx="336" cy="220" r="56"/>
  </g>

  <!-- ---------- AUGEN ---------- -->
  <g>
    <circle cx="268" cy="222" r="26" fill="#FFFFFF" stroke="#0B1B2B" stroke-width="5"/>
    <circle cx="332" cy="222" r="26" fill="#FFFFFF" stroke="#0B1B2B" stroke-width="5"/>
    <circle cx="268" cy="222" r="17" fill="#F2A63B"/>
    <circle cx="332" cy="222" r="17" fill="#F2A63B"/>
    <circle cx="268" cy="222" r="9" fill="#0B1B2B"/>
    <circle cx="332" cy="222" r="9" fill="#0B1B2B"/>
    <circle cx="261" cy="215" r="4.5" fill="#FFFFFF"/>
    <circle cx="325" cy="215" r="4.5" fill="#FFFFFF"/>
  </g>

  <!-- ---------- ENTSCHLOSSENE AUGENBRAUEN ---------- -->
  <g fill="none" stroke="#0B1B2B" stroke-width="12" stroke-linecap="round">
    <path d="M232,184 Q262,180 292,200"/>
    <path d="M368,184 Q338,180 308,200"/>
  </g>

  <!-- ---------- SCHNABEL ---------- -->
  <g>
    <path d="M300,252 L319,279 L300,310 L281,279 Z" fill="#F2A63B" stroke="#0B1B2B" stroke-width="5" stroke-linejoin="round"/>
    <path d="M300,262 L300,304" fill="none" stroke="#D2871C" stroke-width="4" stroke-linecap="round"/>
  </g>

  <!-- ---------- BANNER MIT TEAMNAME ---------- -->
  <g>
    <!-- Bandenden -->
    <path d="M112,514 L52,514 L76,542 L52,570 L112,570 Z" fill="#0E2439"/>
    <path d="M488,514 L548,514 L524,542 L548,570 L488,570 Z" fill="#0E2439"/>
    <!-- Hauptband -->
    <rect x="112" y="506" width="376" height="72" rx="4" fill="#F2A63B" stroke="#0B1B2B" stroke-width="5"/>
    <text x="300" y="554" text-anchor="middle" fill="#132F4C"
          font-family="Verdana, 'DejaVu Sans', 'Trebuchet MS', sans-serif"
          font-size="36" font-weight="700" letter-spacing="2"
          textLength="336" lengthAdjust="spacingAndGlyphs">OWAYO EULERS</text>
  </g>

</svg>
```
