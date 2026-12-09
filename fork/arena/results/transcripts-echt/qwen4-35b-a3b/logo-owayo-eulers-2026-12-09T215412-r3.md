# qwen4-35b-a3b - logo-owayo-eulers (2026-12-09T21:54:12)

## Antwort (41005 Tokens, 244.267 s, Ende: stop)

### Denkphase

Create an SVG logo: an owl holding a hockey stick, team name "Owayo Eulers". No background (transparent). Let's design the owl: head circle, ear tufts, big eyes, beak, body, wings, feet, hockey stick crossing diagonally, plus a puck.

Write clean SVG with viewBox around 0 0 500 600.

Let me compose:

- Colors: dark navy #12263A, teal/cyan #2AB7CA, orange beak #F2A33C, white eyes.
- Owl head: ellipse cx=250 cy=230 rx=110 ry=100 with ear tufts (triangular paths).
- Eyes: white circles r=42 at (205,225) and (295,225), pupils dark with highlight.
- Beak: triangle path down center.
- Facial disc: lighter shape.
- Body: rounded shape below head, wings on sides, one wing holding stick.
- Hockey stick: from upper left going down-right, blade at bottom. Shaft line thick with rounded caps, blade path.
- Puck near blade.
- Text "OWAYO EULERS" arched? Simpler: straight text below, bold, with letter-spacing. Use text element with font-family sans-serif. Maybe banner ribbon.

Let's arrange: stick diagonal from (110,120) to (400,470) behind owl? Better: stick in front, held by wing. Shaft from (150,150) to (390,455), blade curving to left at bottom.

Let me place owl centered at (250, 250), body down to ~400. Stick shaft from (120,170) to (380,430) with blade extending right-left at bottom near (380,430)-(430,470)... Actually blade typically at bottom; let's make shaft go from top-left (140,150) down-right to (360,420), then blade from (360,420) curving to the left down to (300,470)? Hmm, standard: shaft descends, blade points toe side.

Simplify: shaft line from (145,155) to (355,415). Blade: path M 345 405 L 355 415 L 300 480 L 275 460 Z — a blade going down-left. Actually typical: blade perpendicular-ish. Let me draw blade as thick path: M 350 410 Q 380 455 320 480 L 300 455 Q 340 440 330 415 Z. Something plausible.

Let's do simpler geometry: shaft thick line width 18, color light brown/orange with dark outline; blade as path.

Wing: right wing (viewer's left?) holding stick. Owl's wing wraps around shaft.

Feet: two orange talons at bottom standing on a small ice line? Maybe stand on a puck.

Text: "OWAYO EULERS" at bottom in bold letters, maybe on a slight arc using textPath? Keep straight for reliability: two lines? "OWAYO" larger, "EULERS" below. Or one line at y=540 font-size 54 with letter-spacing 2.

Width 500 might be tight for one line: "OWAYO EULERS" 12 chars at font-size 46 bold ≈ 12*30 = 360 px. OK.

Let me build the SVG carefully with layers.

Define:
- Background: none (no rect).
- Optional circular badge ring? Request says background one-color best no background. So no badge, transparent, just the owl + stick + text. Maybe a subtle single-color circle is okay but they said no background preferred. Go transparent.

Structure:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 620" width="500" height="620" role="img" aria-label="...">
 <title>Owayo Eulers Logo</title>
 <defs>
   <linearGradient ...> maybe keep flat colors. Use flat.
 </defs>
 <g id="stick"> ... </g>  behind owl? Shaft should be behind body but blade in front? Put shaft behind owl body, blade in front near bottom.
```

Let's put stick group before owl (behind), then a wing over shaft to look like it's held. Actually a wing gripping shaft: draw wing after stick, wing overlaps shaft. Good.

Coordinates:

Head:
- ear tufts: left path: M 165 165 L 150 105 L 215 145 Z ; right mirrored: M 335 165 L 350 105 L 285 145 Z
- head: ellipse cx=250 cy=225 rx=115 ry=105, fill #1B3A5B (navy), stroke #0E2233 width 6.
- Facial disc: path shape covering lower face lighter color #E8EEF3? Let's give owl: head navy, face lighter cream (#F4E9D8?), eyes big.

Let's design colors:
- Primary: #14304A (dark navy)
- Secondary: #29A8C6 (cyan)
- Accent: #F5A623 (orange)
- Light: #F2F6F8 (off white)

Owl: body navy, belly cyan-ish? Let's do: head and body navy #14304A; belly light #E9F2F6 with chevron pattern cyan; facial disc cyan ring; eyes white with navy pupils and cyan iris ring; beak orange; tufts navy with cyan tips.

Wings: darker navy #0E2338 with cyan tips.

Let's write:

Body: path M 250 300 ... Let's do body ellipse cx=250 cy=340 rx=105 ry=115. Head ellipse overlaps: cx=250 cy=225 rx=112 ry=100. Combine: body path drawn behind head.

Belly: ellipse cx=250 cy=350 rx=70 ry=90 fill light. Add chevron scales: small arcs.

Wings: left wing path: M 165 290 Q 110 330 120 400 Q 130 450 175 445 Q 155 390 175 320 Z  (navy dark). Right wing similar mirrored but that's the one holding stick—simplify: both wings out, stick crosses in front held between? Let's have right wing (viewer right) extended forward-down over the stick shaft.

Stick: shaft from (135,140) to (330,430)? If owl is centered 250 and body down to 455, feet at 460. Let's set blade near y=470.

Shaft: line from (140,150) to (350,435), stroke navy #0E2338 width 22, then inner highlight orange? Let's make shaft light wood #E9C27A with dark outline: draw thick dark line width 26 then lighter line width 16 on top.

Blade: from shaft end (350,435) going down-left: path M 358 428 L 380 452 Q 372 480 330 486 L 275 480 L 280 456 L 330 458 Q 345 452 340 435 Z — hmm messy.

Simpler approach: blade as a thick rounded path: 
Blade path: M 344 424 L 366 446 C 366 476 336 492 300 490 L 262 486 L 266 462 L 304 464 C 328 464 340 452 336 440 Z. Eh.

Alternative common approach: blade as a rotated rounded rectangle. Use a rect with transform rotate. Blade: rect x=250 y=430 width=130 height=26 rx=12, rotated -18deg about (350,443)? Let's define stick group with transform rotate to make it easy: draw stick vertically then rotate whole group.

Group transform: rotate(20 250 300)? Let's define stick in local coords: shaft rect from (x=330,y=90) width=20 height=380 rx=8; blade: rect x=200 y=452 width=150 height=26 rx=13 — attached at bottom of shaft, extending left. Then rotate group by ~25 degrees around (330, 300) so the stick tilts. Hmm rotation direction: we want shaft top to the left, blade bottom right? Or shaft top right and blade bottom left. Either works.

Let's keep it simple without rotation: draw shaft as a slanted line via path, blade as path.

I'll define shaft as a quad path:
Top point A = (150,135), bottom B = (330,430). Direction vector d = (180,295), length ≈ 345. Normal n = (295,-180)/345 ≈ (0.855,-0.522). Half width 11 → offset (9.4,-5.7).

Shaft corners:
A1 = (150+9.4, 135-5.7) = (159.4,129.3)
A2 = (150-9.4, 135+5.7) = (140.6,140.7)
B1 = (339.4,424.3)
B2 = (320.6,435.7)

Path: M159.4 129.3 L339.4 424.3 L320.6 435.7 L140.6 140.7 Z. Plus rounded top cap.

Blade: at bottom, perpendicular to shaft going left-down. Let's just draw blade as a path forming a hockey blade:

Blade points: from (325,420) area extending toward lower-left:
M 336 418 
L 356 440 
Q 352 470 318 478 
L 258 470 
L 262 448 
L 312 452 
Q 332 448 328 428 
Z

Hmm, that makes a hook. Actually let me make blade simpler: a thick bar going down-left from shaft end:

Blade path: M 322 424 L 348 442 L 300 500 L 268 478 Z with rounded corners — that's a parallelogram diagonal to lower-left, angle roughly matching. Combined with shaft going to lower-right, blade goes lower-left → forms a "V" which looks like a stick with blade. Actually a hockey stick: shaft comes down, blade goes horizontally forward. Since shaft goes down-right at ~58° from horizontal, blade going down-left at ~ -60°... that would be an acute V, looking like a stick with an oddly angled blade. 

Better: shaft more vertical-ish slant, blade roughly horizontal-ish. Let's make shaft from (170,120) to (320,430) (steeper), and blade from (320,430) going left horizontally-ish: from (325,432) to (215,470) with thickness. That reads as a stick lying with blade at bottom left. Hmm but blade usually points forward from the bottom of the shaft; the shaft end curves into the blade.

Let's do: shaft from top-left (150,130) down to (330,440). Then blade: a path from (330,440) curving to the left: 
M 318 428 
C 340 452, 342 470, 330 484   (outer edge going down)
L 250 500 ... 

Hmm. Let me instead draw the blade as a separate thick rounded stroke path:
Blade as a stroke path: M 332 436 Q 336 470 300 486 L 232 500, stroke navy width 26, linecap round. That gives a shaft end curving down then extending left — reads as a hockey stick blade. Good and simple.

So blade group: 
<path d="M 332 430 Q 340 468 302 484 L 226 498" stroke="#0E2338" stroke-width="30" fill="none" stroke-linecap="round"/>
then inner: same path stroke="#E9C27A" width 18? Actually blade typically black tape. Let's do blade dark navy/black with orange accent stripe. And shaft light wood with dark outline.

Let's do:
- Shaft outline: dark navy stroke width 26 (as stroke path M150 130 L 332 436... continue into blade). Actually make one continuous path: shaft + blade:
d = "M 152 132 L 332 434 Q 342 470 302 486 L 224 500"
stroke dark navy width 28, round caps/joins.
- Inner: same d, stroke "#D9A85B" width 16 → gives wood shaft with dark edge, but blade also wood. Fine; then tape over blade with dark navy thick stroke:
- Blade tape: path "M 336 448 Q 340 470 304 484 L 228 497" stroke navy width 18 linecap round. Hmm.

Simplify further: shaft wood with dark outline; blade fully dark navy (tape) drawn as thick stroke.

Feet: owl standing on... let's have the owl standing with talons at bottom, and a puck to the side. Maybe owl stands on a puck: puck ellipse at (250, 505) rx=60 ry=16 dark. But blade is at that region (x 224-302, y 486-500). Might collide. Let's move blade lower-left and puck elsewhere.

Rework layout: owl occupies x 130-370, y 100-480. Text below at y 540-590. Canvas 500x640.

Stick: shaft top at (140,120), down to blade at (345,455) then blade extending left to (240,478)? That crosses owl's feet region. Hmm.

Alternative: put stick behind the owl diagonally, with the blade at bottom-right corner outside the owl: shaft top-left (135,150) → bottom-right (395,455), blade extends right-down then left: from (395,455) curve to (330,505)? That goes under owl.

Maybe simplest and visually clean: stick held by wing crossing diagonally in front of the owl's body, blade at bottom right pointing right, with a puck next to it. Let's define:

Shaft: from (155,160) to (400,470). Blade from (400,470) extends to the right and slightly down: "Q 410 492 390 500 L 460 480"? Hmm blade direction: after shaft ends bottom-right, blade continues horizontally to the right: path d="M 155 160 L 398 466 Q 412 486 438 482 L 470 476" — no, blade should be a flat bar.

Let's do: shaft "M 158 158 L 392 462" then blade: "M 392 462 Q 404 484 430 486 L 470 484"? The blade should be the flat part touching ice, going forward. If shaft descends to the right and blade goes right (roughly horizontal) that's a natural stick held diagonally with blade forward-right. 

Blade path as a shape: 
Start at shaft bottom (385,455). Blade outer edge: from (378,462) curve to (400,492) then to (455,494) then top edge back: (455,478) to (405,472) to (385,450)? Let me just use a stroke path for simplicity:

Blade: <path d="M 392 458 Q 400 486 430 490 L 466 488" stroke dark width 26 round.

That gives a J-ish curve then horizontal — looks like a stick blade. Good.

Then tape wraps: small rect lines across blade? Skip or add 2 subtle lines.

Puck: place at bottom-left near (150, 500)? Owl feet at ~(230,485) and (270,485). Puck at (140,495) rx 45 ry 14 with side. Might be nice. But the blade is at right; puck at left could balance. Let's include a small puck at left bottom (155,492).

Hmm, careful about complexity. Let's finalize layout:

Canvas: viewBox="0 0 500 640".

Text: "OWAYO" at y=560 font-size 62 bold, letter-spacing 3, fill navy, centered x=250. Then "EULERS" at y=610 font-size 40 letter-spacing 8 fill cyan. Hmm two lines might be long. Alternatively one line "OWAYO EULERS" font-size 46 at y=580. Let's do two-line stack for a sporty look:
- "OWAYO" big (font-size 64, bold, fill #14304A, letter-spacing 4) at y=558
- "EULERS" (font-size 34, bold, fill #29A8C6, letter-spacing 10) at y=600

Check width: "OWAYO" 5 chars * ~44 = 220 fine. "EULERS" 6 * 24 + spacing 5*10 = 194 fine.

Note: text width estimation with bold sans-serif: cap width ~0.7em. Fine.

Also maybe add a thin underline swoosh between. Keep simple.

Now owl details.

Head group (fill navy #14304A, stroke #0B1E2E width 5):
- Tufts: 
  Left: M 168 168 L 148 96 L 224 138 Z
  Right: M 332 168 L 352 96 L 276 138 Z
  Cyan tips: small triangles: M 148 96 L 158 130 L 176 116 Z? Let's add cyan inner tuft: left inner path M 176 150 L 160 108 L 208 136 Z fill cyan.
- Head: ellipse cx=250 cy=222 rx=112 ry=100.
- Facial disc: lighter cream #EAF2F7: two circles? Typical owl face: heart-shaped. Use path: M 250 175 C 205 165 168 195 168 235 C 168 275 205 300 250 300 C 295 300 332 275 332 235 C 332 195 295 165 250 175 Z — that's a rounded face patch. Simpler: ellipse cx=250 cy=235 rx=88 ry=72 fill #EAF2F7.
- Eyes: two circles white r=40 at (212,225) and (288,225), stroke navy 4. Iris cyan r=24, pupil navy r=12, highlight white r=5 offset.
- Eyebrows: navy angled shapes above eyes for fierce look: left path M 168 195 L 240 210 L 240 195 L 172 178 Z? Let's do thick angled brows: 
  Left brow: M 165 190 Q 205 172 245 196 L 245 210 Q 205 188 168 206 Z — eh.
  Simpler fierce brow: polygon M 162 186 L 244 212 L 244 196 L 166 168 Z. Hmm the brow should sit on the top-outer part of the eye, angling down toward center. Left eye at 212,225. Brow above: from (166,180) to (240,200)? That means going down toward the center (center x=250) — yes, inner end lower → angry look. Actually angry = inner ends lower. Yes.

Let me draw brows as thick paths:
Left: M 164 178 L 242 204 L 238 220 L 160 196 Z (navy). But this would overlap the eye circle top. Eye top at y=185. Brow covers from y~178 to 220 at inner — overlaps eye significantly. Maybe draw brows after eyes, so they overlap the eye's upper part giving a determined look. Let's compute eye circle: cx 212 cy 225 r 40 → spans y 185-265, x 172-252. Brow polygon from (164,178) to (242,204) with thickness ~18 downward: points (164,178),(242,204),(242,222),(164,196). At x=212 the brow spans y ≈ 178+ (48/78*26)=... top edge y at x=212: 178 + (212-164)/(242-164)*(204-178) = 178 + 48/78*26 = 178+16=194. Bottom edge at x=212: 196+16=212. So brow covers eye from y 185 to 212 at x=212 — that's a good chunk of upper eye (eye top 185). Pupil at center 225 r 12 → fine, still visible. Good, gives fierce look.

- Beak: orange triangle: M 250 250 L 232 252 L 250 292 L 268 252 Z → a downward kite. Let's do path M 250 246 C 236 246 228 254 230 262 L 250 296 L 270 262 C 272 254 264 246 250 246 Z fill orange with darker outline.

Body: 
- Body ellipse: cx=250 cy=350 rx=104 ry=112 fill navy, stroke dark. Draw before head so head overlaps.
- Belly: ellipse cx=250 cy=365 rx=70 ry=92 fill #EAF2F7, stroke none. Add chevron pattern: rows of small "v" shapes in cyan. E.g. paths: for rows at y=320, 350, 380, 410: small chevrons. Let's add a few: 
  Use path elements with stroke cyan width 5 fill none: "M 214 318 Q 224 330 234 318" etc. Let's generate a pattern of 4 rows × 3 columns. Could be tedious but fine. Alternatively use a simple pattern via repeated <path> group with transform. Or just draw 3 horizontal arc rows.

I'll draw chest feathers as small scallops:
Row1 (y=315): centers x = 222, 250, 278 → path "M 208 310 Q 222 326 236 310" ... hmm scallop downward: "M 208 312 Q 222 328 236 312".
Row2 (y=348): centers 208, 250, 292.
Row3 (y=381): centers 222,250,278... 

Let me just do 3 rows with 3 scallops each, cyan stroke width 5.

Row1 y=312: x centers 224,250,276 → scallops: M 210 306 Q 224 322 238 306 ; M 236 306 Q 250 322 264 306 ; M 262 306 Q 276 322 290 306. Wait overlapping fine.

Hmm, simpler: draw scallops spanning belly width. Row at y0: path "M 200 306 Q 215 324 230 306 Q 245 324 260 306 Q 275 324 290 306" — but belly spans x 180-320 at mid. Actually ellipse rx 70 at cy 365 → at y=306 (dy=-59), width = 70*sqrt(1-(59/92)^2)=70*sqrt(1-0.411)=70*0.767=53.7 → x from 196 to 304. Good, scallops from 200 to 300.

Row2 y=346 (dy=-19): width=70*sqrt(1-0.0426)=68.5 → x 181-319. Scallops from 186 to 314.
Row3 y=386 (dy=21): width ~68 → x 182-318.
Row4 y=424 (dy=59): width 53.7 → x 196-304.

Scallop paths (stroke cyan #29A8C6, width 5, fill none, linecap round):
Row1: M 200 300 Q 217 320 234 300 Q 251 320 268 300 Q 285 320 302 300 → hmm 3 scallops of 34 width each: 200-234, 234-268, 268-302. Good.
Row2: M 186 340 Q 203 360 220 340 Q 237 360 254 340 Q 271 360 288 340 Q 305 360 314 342 — keep 4 scallops ending near 314. Let's do M 184 340 Q 201 360 218 340 Q 235 360 252 340 Q 269 360 286 340 Q 303 360 316 340.
Row3: same shifted: M 184 380 Q 201 400 218 380 ... same x pattern.
Row4: M 198 420 Q 215 440 232 420 Q 249 440 266 420 Q 283 440 300 420.

Fine. Might be clipped by belly? Scallops are strokes; if they extend beyond belly they'd float on navy. Row2 extends to x=316, belly at y=340 spans 181-319, ok.

Wings:
- Left wing (viewer left, x smaller): path M 168 285 C 120 300 96 360 108 420 C 116 458 150 470 172 452 C 152 420 148 350 172 300 Z fill #0E2338 stroke #081521 width 4.
Hmm ensure it looks like a wing. Let's define left wing: outer edge curving from shoulder (170,290) down-left to (105,400) then tip at (140,462), then back up along body to (175,430). 

Path: M 172 288 C 122 306 96 366 112 424 C 122 458 152 468 174 448 C 154 410 152 340 176 300 Z

- Right wing: mirrored around x=250: M 328 288 C 378 306 404 366 388 424 C 378 458 348 468 326 448 C 346 410 348 340 324 300 Z

But the stick passes over/under. Stick shaft goes from (158,158) to (392,462) — passes over right wing region. Let's have right wing drawn as holding: draw shaft behind body but in front of right wing? For "holding" look, wing over shaft. Let's order: stick (shaft) → owl body/head/wings → then a small "grip" wing tip over the shaft? That's complex. 

Alternative: stick in front of the owl entirely (shaft crossing over belly), which reads as owl holding it in front. Then add a wing tip over the shaft near mid to show grip: draw right wing after stick so right wing overlaps shaft, and shaft visible above and below the wing. That works: shaft from (158,158) top-left down-right; right wing occupies x 324-404, y 288-468; shaft at y=350 is at x ≈ 158 + (350-158)/(462-158)*(392-158) = 158 + (192/304)*234 = 158+147.8=305.8. Hmm at y=350 shaft x=306, which is left of the wing (wing spans 324-404 at mid). At y=430: x = 158 + (272/304)*234 = 158+209 = 367 → inside wing region. So wing overlaps shaft near y 400-462. OK that reads as gripping near bottom. Fine.

Actually maybe better to have shaft pass through the wing area more centrally. Let's move shaft: top at (150,140), bottom at (400,455). At y=380: x = 150 + (240/315)*250 = 150+190 = 340. Good, right wing at y=380 spans roughly x 330-400. Wing overlaps shaft at y ~360-455. 

Let's finalize stick path: shaft top (148,138) → bottom (398,452). Blade: curve from (398,452) down-left? Blade forward direction: since stick leans right, blade continues to the right along the "ice". Let's put blade going right-down then flattening: path continues "Q 410 478 442 480 L 476 476". Hmm 476 near edge (canvas 500). OK.

Wait but then blade is at far right bottom, and text is centered at bottom. Fine.

Actually consider: maybe nicer to have the blade pointing left at bottom (blade crosses under the owl). Let's keep right.

Puck: place at bottom-left (128,470) small, with owl's left foot near it? Let's put a puck under the owl as a base? Could be cute: owl standing on a puck. Puck: ellipse cx=250 cy=498 rx=78 ry=18, side rect, fill #1A1A1A with top ellipse lighter. Then feet/talons at y~480 on top of puck. Owl body bottom: cy 350 + ry 112 = 462. So feet from 455 to 480. Puck top at 480. Good: talons at (218,470) and (282,470) drawn as orange shapes on puck top.

Hmm, but the blade curve: shaft ends at (398,452) then blade goes right at y~478 — that would be near puck level; fine, blade behind/beside puck at x 400-476, puck spans 172-328. No collision. 

Let's also add "ice" swoosh? Skip.

Also add a scarf? Skip.

Let me also double-check text region: canvas height 640. Owl bottom 462, puck to 516. Text at 560 and 600. Bottom margin 40. Good.

Font: use font-family="'Arial Black', 'Helvetica Neue', Arial, sans-serif" font-weight="bold". Since no external resources, generic fonts fine.

Maybe add subtle stroke to text: paint-order? Use fill only.

Let's write the SVG.

Also add title/desc for accessibility.

One more detail: eye highlight, beak shading, nostrils? Keep moderate.

Let me also add cyan accents on tuft tips and wing tips.

Write final SVG:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 640" width="500" height="640" role="img" aria-labelledby="t d">
<title id="t">Owayo Eulers</title>
<desc id="d">Eishockey-Logo: eine Eule hält einen Eishockeyschläger und steht auf einem Puck, darunter der Teamname.</desc>

<!-- Schläger -->
<g id="schlaeger">
  <path d="M148 138 L398 452 Q410 478 442 480 L474 476" fill="none" stroke="#0B1E2E" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M148 138 L398 452 Q410 478 442 480 L474 476" fill="none" stroke="#D8A85A" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Klebeband / Kufe -->
  <path d="M392 452 Q404 478 436 480 L470 476" fill="none" stroke="#0B1E2E" stroke-width="20" stroke-linecap="round"/>
  <!-- Griff -->
  <path d="M160 154 L176 174" ... />
</g>
```
Grip tape: two short dark lines near top of shaft perpendicular. Shaft direction (250,314) normalized ~ (0.623,0.782). Perpendicular (−0.782,0.623)*? For grip lines at (168,166) and (182,184): line from p + perp*10 to p - perp*10 where perp = (0.782,-0.623)? Let's compute: perpendicular to direction (0.623,0.782) is (-0.782,0.623) or (0.782,-0.623). Half-length 10 → offset (7.8,-6.2).

Point p1 = (170,164): line from (177.8,157.8) to (162.2,170.2). 
Point p2 = (186,184): line from (193.8,177.8) to (178.2,190.2).

Draw with stroke navy width 6.

Now owl. Order: 
1. stick
2. left wing (behind body? wings at sides; draw before body so body overlaps inner edge) — draw wings first then body then head, then right wing after? Right wing needs to be over the shaft. Shaft is already behind everything (drawn first). So draw wings after stick: wings will cover shaft portions. Good.

Order: stick → left wing → right wing → body → head → face → eyes → beak → talons → puck (puck should be behind talons? talons grip on top of puck, so puck first then talons overlapping). Let's do puck before owl body actually: puck at bottom, owl stands on it: draw puck first (behind body bottom), then talons in front. Actually talons drawn after body: talons at y 455-485 over puck top.

Order: stick → puck → left wing → right wing → body → belly+feathers → head+tufts → face → eyes → beak → talons → text.

Wait, the puck should be visible; body ellipse bottom at 462, puck top at 480 → visible. Good.

Puck: 
<ellipse cx="250" cy="516" rx="78" ry="18" fill="#0B1E2E"/> side
<rect x="172" y="496" width="156" height="20" fill="#16293B"/> hmm need proper: side = path. Let's do:
<path d="M172 496 L172 516 A78 18 0 0 0 328 516 L328 496 Z" fill="#16293B"/> 
Then top ellipse: <ellipse cx="250" cy="496" rx="78" ry="18" fill="#22384E"/>
Hmm the arc direction: from (172,516) to (328,516) sweeping downward → sweep-flag 0 with appropriate? Let's just do simpler: 
side: <path d="M172 496 v18 a78 18 0 0 0 156 0 v-18 z" fill="#16293B"/> — arc from (172,514) to (328,514)? "v18" from (172,496) → (172,514). Then arc rx=78 ry=18 to (328,514) with large-arc=0 sweep=0: sweep 0 means counterclockwise... For a downward bulge from left point to right point, we need sweep=0 (going counterclockwise from left to right passes below? Let's think: In SVG y-down coordinates, sweep-flag=1 means the arc is drawn in the "positive angle" direction which appears clockwise on screen. Going from left point (172,514) to right point (328,514): clockwise on screen would go up over the top; counterclockwise (sweep=0) would go down below. Yes sweep=0 gives the bottom bulge. Good.

Then top ellipse at cy=496 rx=78 ry=18 fill #2A4256.

Hmm, but ellipse top at y=496-18=478. Body bottom 462 — 16px gap, talons fill it. Fine.

Talons: orange shapes at (222,470) and (278,470): each a rounded foot with three toes. 
Left foot: <path d="M210 452 q-4 18 -14 26 q-6 6 2 8 q10 2 20 -6 q10 8 20 2 q6 -4 0 -10 q-8 -8 -10 -20 z" fill="#F5A623" stroke="#0B1E2E" stroke-width="4"/> — rough. Let me make simpler stylized talons: three rounded toes:
<g fill="#F5A623" stroke="#0B1E2E" stroke-width="4">
  <ellipse cx="216" cy="474" rx="9" ry="14"/>
  <ellipse cx="232" cy="478" rx="9" ry="14"/>
  <ellipse cx="246" cy="474" rx="9" ry="14"/>
</g>
Hmm the middle foot: owl feet at (222,470) region and (278,470). Let's do:
Left foot toes: ellipses at (206,476),(220,480),(234,476) rx 8 ry 13.
Right foot toes: (266,476),(280,480),(294,476).
Plus leg: rect from body: <path d="M206 448 h32 v22 h-32 z" fill navy? Simpler: two small navy rounded rects (legs) at x 206-240 and 262-296, y 440-470. Then toes.

Actually owl body bottom at 462, so legs from 445 to 470 hidden partially. Let's just draw toes overlapping body bottom; body fill navy so toes on top of it look fine (orange on navy). Simplify: skip legs, draw toes at y≈470 with ry 14 → span 456-484; body bottom 462 so top part of toes overlaps body — acceptable visually since orange over navy... it may look like toes sprouting from body. That's typical for cartoon owls actually (feet at bottom of body). Fine.

Hmm, maybe cleaner: body slightly smaller ry so bottom at 450, toes centered at 462. Let's set body ellipse cy=345 ry=108 → bottom 453. Puck top at 478 → gap 25. Toes centered 466 with ry 14 → 452-480. Good, touches puck top region (puck top edge at 478 in the center; the ellipse top surface curves). Toes at y up to 480 near center — slightly overlapping the puck top ellipse. Fine, looks like standing on it.

Let me set: body: cx=250 cy=345 rx=104 ry=108.
Head: cx=250 cy=218 rx=112 ry=100 → head bottom 318, body top 237 → overlap good.

Wings: shoulder around y=280, extending to y≈450.
Left wing path: M 174 282 C 124 302 96 362 112 424 C 122 458 152 468 176 446 C 154 410 152 340 178 296 Z
Right wing: mirror x → 500 - x: M 326 282 C 376 302 404 362 388 424 C 378 458 348 468 324 446 C 346 410 348 340 322 296 Z

Wing cyan tips: add small path at bottom tip: left: M 112 424 C 118 452 140 466 160 460 C 140 448 124 434 118 412 Z fill cyan? Let's add simpler accent: a cyan stripe along the wing: path M 130 330 C 118 372 122 412 140 444 stroke cyan width 7 fill none. Similar mirrored: M 370 330 C 382 372 378 412 360 444.

Head tufts: left: M 172 160 L 150 92 L 228 134 Z; right: M 328 160 L 350 92 L 272 134 Z. Cyan inner: left M 186 146 L 168 108 L 212 132 Z; right mirrored: M 314 146 L 332 108 L 288 132 Z.

Head ellipse rx 112 → x 138-362, y 118-318. Tuft bases at y 160, inside head top? Head top at 118. Tuft from (172,160) to apex (150,92) — apex above head top. Base points (172,160) and (228,134) inside head. Good.

Face patch: ellipse cx=250 cy=228 rx=86 ry=74 fill #EAF2F7. Head spans y 118-318; face from 154-302. Eyes at cy 220 within.

Eyes: white circles r=42 at (212,222) and (288,222) with stroke navy 5. Hmm two circles r=42 centered 76 apart → they touch/overlap slightly (distance 76 < 84) — slight overlap, that's owl-like (they touch). Fine, but overlapping strokes create a lens shape. Acceptable; or use r=38 → distance 76 = 2*38, exactly touching. Let's use r=38.

Eye whites: cx 212/288, cy 222, r=38 → x 174-250 / 250-326. Within face patch (164-336). Good.
Iris: cyan r=22 same centers.
Pupil: navy r=11, offset slightly inward/down: (216,226) and (284,226).
Highlight: white circle r=5 at (206,214) and (278,214).

Brows (fierce): left polygon: M 166 176 L 244 202 L 240 220 L 162 194 Z fill navy. Right mirrored: M 334 176 L 256 202 L 260 220 L 338 194 Z.
Check: brow covers top-inner of eye. At x=212 brow top edge y = 176 + (46/78)*26 = 191.3; bottom edge y=194+15.3=209.3. Eye top at 184. So brow covers eye from 184 to 209 at x=212 — good angry look; iris center 222 r 22 spans 200-244, so iris top 200 partially covered by brow bottom 209 → fine, looks like a heavy brow.

Beak: M 250 244 C 238 244 228 250 230 258 L 250 296 L 270 258 C 272 250 262 244 250 244 Z fill #F5A623 stroke #0B1E2E width 4. Beak from y 244-296; face patch bottom at 302. Good.

Maybe add a small cyan chest emblem? Not needed.

Text: 
<text x="250" y="562" text-anchor="middle" font-family="'Arial Black','Arial Bold',Arial,Helvetica,sans-serif" font-weight="900" font-size="62" letter-spacing="3" fill="#14304A">OWAYO</text>
<text x="250" y="602" text-anchor="middle" font-family="..." font-weight="700" font-size="34" letter-spacing="11" fill="#29A8C6">EULERS</text>

Note letter-spacing shifts centering slightly right (trailing space added after last char in SVG rendering). To compensate, shift x left a bit: for letter-spacing 3 with 5 chars → trailing 3px; x=248. For letter-spacing 11 with 6 chars → x=244.5. I'll use x=248 and x=245.

Also maybe a divider line between the two words or a swoosh. Add two short cyan bars flanking "EULERS"? Let's add small chevrons: skip.

Add a subtle outline to text? Add stroke="#0B1E2E" stroke-width="2" for "OWAYO"? Might look nice: fill navy with no stroke. Keep as is.

Also maybe add a slight drop shadow via a duplicate offset shape—skip for cleanliness. Actually could add a soft shadow using a translucent dark copy of the head/body — skip.

Colors summary defined in comments.

Let me now assemble everything carefully, verify coordinates.

Full SVG:

<svg xmlns="http://www.w3.org/2000/svg" width="500" height="640" viewBox="0 0 500 640" role="img" aria-labelledby="titel beschreibung">
 <title id="titel">Owayo Eulers – Eishockey-Logo</title>
 <desc id="beschreibung">Eine Eule mit Eishockeyschläger steht auf einem Puck; darunter steht der Teamname Owayo Eulers. Der Hintergrund ist transparent.</desc>

 <!-- ===== Eishockeyschläger (hinter der Eule) ===== -->
 <g id="schlaeger" stroke-linecap="round" stroke-linejoin="round" fill="none">
   <path d="M148 138 L398 452 Q410 478 442 481 L472 477" stroke="#0B1E2E" stroke-width="30"/>
   <path d="M148 138 L398 452 Q410 478 442 481 L472 477" stroke="#D9A75B" stroke-width="17"/>
   <path d="M392 452 Q404 478 436 481 L470 477" stroke="#0B1E2E" stroke-width="20"/>
   <path d="M178 158 L162 170" stroke="#0B1E2E" stroke-width="6"/>
   <path d="M194 178 L178 190" stroke="#0B1E2E" stroke-width="6"/>
 </g>

Wait grip lines: computed earlier for p1=(170,164) offset (7.8,-6.2): line from (177.8,157.8) to (162.2,170.2). I wrote "M178 158 L162 170" ✓. p2=(186,184): (193.8,177.8) to (178.2,190.2) → "M194 178 L178 190" ✓.

 <!-- ===== Puck ===== -->
 <g id="puck">
  <path d="M172 494 v20 a78 18 0 0 0 156 0 v-20 z" fill="#132434"/>
  <ellipse cx="250" cy="494" rx="78" ry="18" fill="#25405A"/>
  <ellipse cx="250" cy="494" rx="56" ry="11" fill="none" stroke="#0B1E2E" stroke-width="4" opacity="0.6"/>
 </g>

Hmm the arc: path "M172 494 v20" → (172,514); "a78 18 0 0 0 156 0" → arc to (328,514) with sweep 0 (downward bulge) ✓; "v-20" → (328,494); close. Good.

 <!-- ===== Flügel ===== -->
 <g id="fluegel" fill="#0E2338" stroke="#081521" stroke-width="4" stroke-linejoin="round">
  <path d="M174 282 C124 302 96 362 112 424 C122 458 152 468 176 446 C154 410 152 340 178 296 Z"/>
  <path d="M326 282 C376 302 404 362 388 424 C378 458 348 468 324 446 C346 410 348 340 322 296 Z"/>
 </g>
 <g fill="none" stroke="#29A8C6" stroke-width="7" stroke-linecap="round">
  <path d="M132 330 C120 372 124 412 142 442"/>
  <path d="M368 330 C380 372 376 412 358 442"/>
 </g>

 <!-- ===== Körper ===== -->
 <ellipse cx="250" cy="345" rx="104" ry="108" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
 <ellipse cx="250" cy="360" rx="70" ry="92" fill="#EAF2F7"/>
 chest feathers...

Body stroke over wings: body stroke drawn on top of wings inner edges — fine.

Feathers (cyan stroke width 5, fill none, linecap round), belly ellipse cx250 cy360 rx70 ry92:
At y=306 (dy=-54): half-width = 70*sqrt(1-(54/92)^2)=70*sqrt(1-0.345)=70*0.809=56.6 → x 193-307.
Row1: M 198 302 Q 215 322 232 302 Q 249 322 266 302 Q 283 322 300 302 → x range 198-300 ✓ (within 193-307).
Hmm the scallop dips to y=322 at the middle of each segment (control point 322 → actual curve max ~312). Fine.

Row2 at y=340 (dy=-20): half-width=70*sqrt(1-0.0472)=68.3 → x 182-318.
Row2: M 184 338 Q 200 358 216 338 Q 232 358 248 338 Q 264 358 280 338 Q 296 358 312 338 → x 184-312 ✓.

Row3 y=376 (dy=16): half-width=70*0.985=68.9 → x 181-319.
Row3: M 184 374 Q 200 394 216 374 Q 232 394 248 374 Q 264 394 280 374 Q 296 394 312 374 ✓

Row4 y=412 (dy=52): half-width=70*sqrt(1-0.319)=57.8 → x 192-308.
Row4: M 196 410 Q 212 430 228 410 Q 244 430 260 410 Q 276 430 292 410 ✓

Belly bottom at 452; body bottom 453 ✓.

 <!-- ===== Kopf ===== -->
 tufts, head ellipse, face patch, eyes, brows, beak.

 <!-- ===== Fußspitzen ===== -->
 toes ellipses fill #F5A623 stroke #0B1E2E width 4.

Left foot: cx 206,220,234 at cy 466 (ry 14 → 452-480).
Right foot: cx 266,280,294.

Hmm the toes at cx 234 and 266 near center; the gap between feet 234→266 = 32, ok.

Add a thin navy shadow? no.

 <!-- ===== Schriftzug ===== -->

Let me double check the head ellipse and tufts and face patch:
- Head: <ellipse cx="250" cy="218" rx="112" ry="100" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
- Face patch: <ellipse cx="250" cy="228" rx="86" ry="74" fill="#EAF2F7"/> → within head? head at cy 218 ry 100: at y=228 fine. Face patch spans y 154-302, head bottom at 318 ✓. Face left 164, head left 138 ✓.

Add a cyan facial outline ring? maybe stroke the face patch with cyan 4. Let's add stroke="#29A8C6" stroke-width="4" to the face patch for a pop of color.

Also add ear tuft cyan inner.

Also maybe a "helmet"? no.

One more thought: the stick shaft passes over the left part of the canvas from (148,138) which is above-left of head; head top-left region at y=138: head at y=138 → dx = 112*sqrt(1-((218-138)/100)^2) = 112*sqrt(1-0.64)=112*0.6=67 → head spans x 183-317 at y=138. Shaft at y=138 is x=148 → left of head ✓ no overlap at top. Shaft descends right: at y=250: x = 148 + (112/314)*250 = 148+89=237 → hmm, at y=250 the shaft is at x=237, which is inside the head/face area (face patch spans x 164-336, y 154-302). But head is drawn after the stick, so the shaft will be hidden behind the head/face there. That's bad — the stick would appear to pass behind the owl's face and emerge below. Let's check: the shaft is behind the head, then emerges... at y=302 (face bottom) shaft x = 148+(164/314)*250 = 148+130=278 → then over the belly? No—the belly/body are also drawn after the stick, so shaft is hidden behind body until y=453ish. Body: cx250 rx104 at y=400: dx=104*sqrt(1-(55/108)^2)=104*0.86=89.4 → x 160-339. Shaft at y=400: x=148+(262/314)*250=148+208=356 → outside body ✓. So the shaft emerges around y≈370-380 on the right side of the body. But between y=138 and ~370 the stick is hidden behind the owl — that looks weird: the stick appears only above the head (a stub at top-left) and below-right.

Fix: Move the stick so it doesn't cross behind the owl's body: shift shaft left/top so that it stays outside? But then it can't be held. Standard logos: stick diagonally in FRONT of the mascot. So draw the stick in front of the owl (after owl body/head), and the wing over it for grip. Let's draw stick after the owl body/head but the wing... If stick is in front of head, it covers the face — ugly.

Better: place the stick so it crosses in front of the body but below the head. E.g., shaft from upper-left (110,250) down to (390,455)? At the left it's beside the head. Let's think: shaft from (105,255) to (385,455) — passes over left wing (x~110-176,y 282-446) and body bottom-left, then over right wing region? At y=400: x = 105 + (145/200)*280 = 105+203=308 → inside body (160-339) → shaft crosses belly. Since shaft drawn in front of the body but behind head... The head is above (y<318) and the shaft at x<250 is at y<335... let's check: shaft point (250, y): y = 255 + (145/280... let's param: slope = 200/280 = 0.714. At x=250: y = 255 + 0.714*145 = 358.5 → below head bottom (318) ✓. So the shaft would pass over the belly (from x~180 to x~340) but never over the head. 

Then the shaft continues to (385,455) and blade continues right/down. And the right wing overlaps... hmm if the shaft is in front of the body, then a "grip" wing tip drawn on top of the shaft.

Alternative cleaner approach: draw the stick in front of everything except the head, plus the right wing drawn on top of the shaft to look like gripping. Order: wings → body → head/face → stick shaft (over belly, but check no head overlap) → right wing tip (over shaft) → text.

But wait, the stick's top-left end at (105,255) — it would be over the left wing. Fine, it looks like the stick is held diagonally across the body. Hmm, but visually a stick crossing the belly diagonally is a bit odd; usually the stick is held to the side with the blade near the ice.

Option B: Keep the stick entirely to the right side of the owl, held in the right wing, with the blade at bottom right. Shaft from around (330,250) top down to (400,470)? That's fairly vertical, and blade extending right at bottom: (400,470) → (470,485). And the top of the shaft is held by the right wing at around (350,300)? Hmm the shaft top should extend above the wing: from (345,215) down to (400,468). At y=215 x=345 — that's over the head (head spans to x=362 at y=218). Collision with head.

Let's just go with Option A: stick crossing in front of the body, held by the right wing. Or even simpler and very common in logos: the mascot behind a big X of two crossed sticks. Hmm.

Alternative Option C: stick diagonal in front of body from lower-left to upper-right, with the blade at the LOWER LEFT (near the puck) and the shaft going up-right past the shoulder — that's like holding the stick upright... 

Let me reconsider: a classic look: owl holding a stick that goes from upper-left to lower-right, shaft passing in FRONT of the owl's chest, blade at lower right resting on/near the puck/ice. The wing (right) grips it. Actually if the shaft passes in front of the chest, the left wing could appear to hold it near the top. Let's design:

- Shaft top end: (120,180) with grip tape; goes down-right to (350,470); blade from (350,470) extends right to (450,486) — near the ice.
- Does the shaft cross the head? At x range of head (138-362, y 118-318): shaft at y=180 → x=120 (left of head ✓). Shaft at y=318: x = 120 + (138/290)*230 = 120 + 109 = 229 → inside head region at y=318? Head bottom edge is y=318 at x=250 exactly; at x=229 head spans... The head ellipse at x=229: y range = 218 ± 100*sqrt(1-(21/112)^2) = 218 ± 98.6 → 119-317. So the shaft at (229,318) is just at/below the head bottom edge. And the shaft drawn in front would slightly overlap the head's bottom edge near x 220-250. Minor. Actually at y=300 the shaft x = 120 + (120/290)*230 = 215; head at y=300 spans x = 250 ± 112*sqrt(1-(82/100)^2)=250±60.5 → 189-310. So the shaft at (215,300) IS inside the head ellipse region — but wait, that region is covered by the face patch? Face patch: at y=300, dy=72, half-width = 86*sqrt(1-(72/74)^2)=86*sqrt(1-0.946)=86*0.232=20 → x 230-270. So (215,300) is in the navy head area (below the face patch, left part). The shaft crossing there would cut across the head's lower-left. Slightly awkward but could look like the stick passes in front of the owl's shoulder/neck — that's fine actually and natural!

Hmm, but shaft drawn in front of head looks like it's in front of the chin. Let me shorten the shaft so its top ends lower, e.g. top at (150,270): then shaft from (150,270) to (355,468): slope=198/205=0.966. At y=270..? The shaft's top end at (150,270): head at y=270 spans x = 250±112*sqrt(1-(52/100)^2)=250±95.2 → 155-345. So (150,270) is just outside the head (155 edge). And the shaft immediately moves right-down: at y=280, x=160 → inside head region? head at y=280: 250±112*sqrt(1-(62/100)^2)=250±88.5 → 161-338. So shaft at (160,280) is right at the edge. So the shaft's top portion is right at the head's left-lower edge, crossing over the head's lower-left corner. Hmm.

Honestly, having the stick cross in front of the owl's chest/lower body with its top end near the left shoulder is a totally standard look. Let me make the shaft top end clearly outside the head to avoid overlap: top end at (118,255)? Head at y=255: 250±112*sqrt(1-(37/100)^2)=250±103.7 → 146-354. So (118,255) is outside the head ✓. Then shaft descends right; it will enter the head's silhouette around... head boundary: for shaft point (x,y) with x = 118 + (y-255)*0.966 (slope dx/dy = (355-118)/(468-255) = 237/213 = 1.113; let's use dx/dy=1.113). So x(y) = 118 + 1.113(y-255).
Head left boundary: xL(y) = 250 - 112*sqrt(1-((y-218)/100)^2).
At y=270: x=175; xL=155 → shaft inside head. At y=255: x=118, xL=146 → outside. So crossing happens between 255 and ~265. At y=265: x=130, xL = 250-112*sqrt(1-(47/100)^2)=250-97.6=152 → outside. y=280: x=147, xL=161 → inside. So around y≈272 it enters the head silhouette (lower-left edge). So the shaft overlaps the head's lower-left corner region for y from ~272 down to 318. That's a narrow sliver at the head's lower-left. Then it continues over the body.

I think visually this reads fine: stick passes in front of the owl's left shoulder/chin area. But the face patch bottom is at 302 and the shaft enters at... face patch left boundary at y=300 is 230; shaft at y=300 x=197 → shaft is left of the face patch ✓. So no overlap with the cream face — good, only navy head area. It'll look like the stick crosses in front of the cheek/jaw edge slightly. Acceptable.

Alternatively: draw the stick BEHIND the owl but extend it so it's visible above and on the right — with a wing in front. Original problem was the shaft hidden in the middle. With the head covering only a sliver... hmm behind version: shaft from (118,255) to (355,468) behind owl: visible parts: top portion (118,255) to where it enters head (y≈272) - tiny stub; then hidden until it exits the body: body boundary right: xR(y) = 250+104*sqrt(1-((y-345)/108)^2). Shaft exits when x > xR: at y=400, x=290, xR=250+104*sqrt(1-(55/108)^2)=250+89=339 → still inside. At y=440: x=334, xR = 250+104*sqrt(1-(95/108)^2)=250+48.6=298 → shaft (334) is outside ✓. So exit around y≈425. So behind-version: stick visible only as a small stub at top-left and then from y≈425 at bottom right → looks like a stick held behind the back. Meh.

So: front version. Draw stick after head but before the right wing? The right wing at that point: shaft at y=380: x = 118+1.113*125 = 257 → that's over the belly, not the right wing (326-404). At y=440: x=324 → right wing inner edge. So the right wing barely intersects the shaft near the bottom. The left wing (x 96-178): shaft at y=255-280 x=118-147 → the shaft's top portion crosses the left wing region! At y=282 (wing top) x=150; the wing at y=282 spans roughly x 130-178? The wing path starts at (174,282) curving left to (112,424). At y=350 the wing spans x≈100-160. Shaft at y=350: x=226 → not over the wing. At y=300: shaft x=197, wing spans ~98-165 → no overlap. So the shaft's top end (118,255) is above/left of the wing top (282) — the shaft top end is at (118,255) which is in the empty space left of the head. Good — so the stick's top end floats in space to the left of the head, and the grip could be near the left wing top. Add a left wing tip overlapping the shaft? The wing top is at y=282 and the shaft there is at x≈150, and the wing's top-right corner is at (174,282)... The shaft at y=282 is x=150 which is left of 174, so it might overlap the wing's outer edge. Close enough — let's just draw the stick in front of the left wing so it looks like the wing is behind and the stick passes in front. Then add a "grip" element: a small wing/feather hand over the shaft near the top: draw a small cyan/navy rounded shape at (150,290) over the shaft.

Simplest: draw the left wing AFTER the stick, positioned so that its upper part overlaps the shaft → looks like the owl holds the stick with its left wing. Let's arrange: shaft from (120,190) to (355,468)? Let's recompute to make the left wing overlap the shaft nicely.

Let's define shaft: top T=(125,205), bottom B=(360,470). dx/dy = 235/265 = 0.887.
Left wing top region: wing path outer edge from (174,282) to (112,424). Shaft at y=282: x = 125+0.887*77 = 193 → that's right of the wing's top point (174). Hmm so at y=282 the shaft (x=193) is to the right of the wing. The shaft crosses the wing region only if the wing extends to x≥193 at some y — the wing's rightmost is ~178. So the shaft at y=350 is x=255 (way right). So the shaft passes to the right of the left wing entirely, crossing over the body. So the left wing can't grip it unless the wing is drawn overlapping.

OK here's a cleaner concept: draw the shaft so it passes over the body diagonally, and draw BOTH wings' tips over the shaft? No.

New approach — put the stick mostly outside the owl, like a player would: the stick is diagonal at the right side, its shaft passing behind the right wing, blade on the ice at bottom right, and the top of the shaft sticking out above the right wing next to the head. To avoid the head, keep the shaft to the right of x=362 for y<318? That requires the shaft's top at x>362 at y=318... Shaft from (400,150) to (330,470)?? That's leaning the other way (top right, bottom left). Then the blade at bottom-left would be under the owl. Hmm.

Try: shaft from top-right (420,180) down-left to (330,470), blade extends left... no.

Honestly, a widely used solution: the stick is diagonal BEHIND the owl, crossing the whole logo corner-to-corner, with the blade at bottom-left on the ice and the shaft top at top-right — visible in the corners outside the owl silhouette. E.g., shaft from (455,150) to (150,470) then blade extending left to (80,485). The owl occupies x 96-404, y 92-480, so the stick would be hidden in the middle but visible at top-right (x>362 region) and bottom-left. Hmm, still hidden in the middle.

I think the front-crossing stick is best. Let's embrace it: the stick crosses diagonally in front of the owl's chest from the upper-left to the lower-right, with the blade at the lower-right resting near a puck, and add a wing-tip "hand" over the shaft in the middle to show it's held. The upper-left end of the shaft extends beyond the owl silhouette into empty space (top-left), which reads clearly as a stick.

Let's set shaft: T=(95,175), B=(395,470). dx/dy = 300/295 ≈ 1.017.
Check head overlap: at y=250, x=95+76=171; head left boundary at y=250: 250-112*sqrt(1-(32/100)^2)=250-105=145 → shaft x=171 > 145 → inside head silhouette. Hmm, so the shaft crosses the head from y≈235 downward. Face patch left boundary at y=235: 250-86*sqrt(1-(7/74)^2)≈250-85=165; shaft at y=235: x=153 → left of 165, outside the face ✓. At y=260: face left boundary = 250-86*sqrt(1-(32/74)^2)=250-76.7=173; shaft x=179 → INSIDE the face patch. Ugh, so the shaft would cross the cream face at y 255-300ish, covering the left eye region? Left eye is at cx 212, cy 222, r 38 → spans y 184-260, x 174-250. The shaft at y=255 is x=174, at y=260 x=179. So it would clip the bottom-left of the left eye white. Bad.

Solution: shift the shaft lower/flatter so it stays below the face: T=(95,300)? Then it's low. Or make the shaft cross BELOW the head entirely: shaft from T=(100,330) to B=(390,470): slope dy/dx=140/290=0.48 — quite flat. A stick that flat looks like it's being held horizontally. Hmm, that's actually like a player holding the stick horizontally across. But typical logo sticks are diagonal ~45-60°.

Alternative: shorten the visible shaft so it doesn't reach the head: stick drawn only in the lower portion, with the top end near the left wing: T=(110,300) to B=(380,478), blade extending right to (460,492). Angle: dx=270, dy=178 → ~33° from horizontal. Flat-ish but okay.

OR: put the stick behind the head but in front of the body — i.e., draw the stick between the body and the head layers! Order: wings → stick → body? No: stick must be in front of the body but behind the head. Order: wings → stick → body would put the stick behind the body. Order: wings → body → stick → head: stick in front of body ✓, head drawn after so it covers the stick's upper portion. But then the stick's top end is hidden behind the head — visually it looks like the stick disappears behind the owl's head, which is odd but actually common when the mascot holds a stick across its chest: the top of the stick appears at one side. Hmm, if the stick's top-left end is hidden behind the head, then the stick appears to come out from behind the head's left side. Actually if the top end is BEHIND the head, that reads as the stick being held behind the head — slightly odd but visually acceptable? Not great.

Best: make the stick's upper end appear above/outside the head on the left, i.e., steeper and positioned so it passes to the LEFT of the head. Let's try: shaft from T=(80,140) down-right with slope such that it passes left of the head's left boundary (x=138 at y=218) and left of the body's left boundary (x=146 at y=345) — but then it can't reach the right side. Unless the blade is at bottom-left! Yes: shaft from top-right to bottom-left: T=(420,120) → B=(170,470), blade extending left from (170,470) to (90,485). Does this cross the head? Head spans x 138-362, y 118-318. Shaft at y=200: x = 420 - (80/350)*... slope dx/dy = (170-420)/(470-120) = -250/350 = -0.714. At y=200: x = 420 - 0.714*80 = 363 → just outside the head right edge (362 at y=218; at y=200 head right edge = 250+112*sqrt(1-(18/100)^2)=250+110=360). So x=363 vs 360 → just outside ✓ barely. At y=250: x = 420-0.714*130 = 327; head right edge at y=250 = 355 → shaft is INSIDE the head. Bad again.

The owl is big; any diagonal stick crossing it will overlap. Fine — overlap is expected; the question is whether it overlaps the FACE (eyes/beak) or just the body/head edge. Standard logos have the stick crossing the mascot's chest, in front, below the face. So let's design the stick to pass below the face: the face patch bottom is at y=302 (and eyes bottom at 260). So the stick's crossing region should be y>305 where it's over the belly/chest.

Stick crossing the chest from upper-left to lower-right, entering the owl silhouette at the left side around y=310 and exiting the right side around y=440? Let's compute: T outside on the left at (110,290)? The left wing occupies that area (x 96-178, y 282-446). So the stick's top-left end would be over the left wing — that's actually good: it looks like the left wing/arm holds the stick! Draw order: left wing → stick → then a wing-tip hand over the stick near (150,330).

Let's define: shaft T=(105,285) → B=(385,455), blade from B continuing right-down: "Q 400 480 435 483 L 468 479".
Check: shaft at y=310: x = 105 + (25/170)*280 = 105+41 = 146 → over the left wing ✓ (wing spans ~100-178 at that height). At y=350: x=212 → over the belly (belly spans at y=350: 180-320) ✓ over chest. At y=400: x=294 → over belly/body right. At y=440: x=360 → over the right wing/body edge. Exits the body around... body right boundary at y=440 is 298 → shaft 360 is outside the body, over the right wing (which spans ~322-404 at y=420). So the shaft passes over the right wing near the bottom. Hmm, then the shaft's lower end is over the right wing, and the blade goes right, ending at x=468 outside. That reads like the owl holds the stick with its right wing near the blade and the shaft crossing the chest up to the left. Plausible!

Then to make it clearly "held", add a small hand/wing-tip gripping the shaft around (250,375) — a cyan/navy rounded shape over the shaft. Or simpler: draw the right wing ON TOP of the shaft near its middle-lower part. But the shaft is at x≈330 when y≈420 (right wing area 326-404). So the right wing already overlaps the shaft at y 410-455 — if the right wing is drawn AFTER the shaft, the wing covers the shaft there, making it look like the wing is in front, holding it. And above y=410 the shaft is visible over the belly. Hmm, but the wing's shape near (326,446)-(388,424) — the shaft crossing that region... The wing would cover the shaft's end. Then the blade emerges from behind the wing? The blade starts at (385,455) which is at the wing's lower edge region... messy.

Let me simplify: draw the stick in front of everything (after the owl), and add a simple "grip" — the owl's right wing tip drawn over the shaft at one point. Actually, you know what — simplest acceptable: stick in front of the owl's chest, no grip hand; the stick just crosses in front. Many cartoon logos do this with a paw/wing. Let me add a small wing-tip over the shaft: an ellipse-ish shape in navy with cyan edge at around (240,365), rotated to align with the shaft, drawn over the shaft — reads as a wing/paw gripping. 

Hmm. Let's reconsider a cleaner, more classic composition that avoids all this: **The owl sits/stands, and behind it two crossed hockey sticks forming an X** — but the request says sticks... "Eishockeyschläger" singular presumably. Could be one stick. Crossed sticks would be behind the owl and visible in the upper corners (X shape crossing behind the owl's head) — the classic look! Two sticks crossing behind the head: each stick's shaft visible in the top-left and bottom-right corners, etc. But the middle crossing is hidden behind the owl. With an X behind the owl, each stick shows: top-left arm and bottom-right arm — the bottom arms would be behind the body/puck. Visible: top-left arm and top-right arm and blade areas at bottom corners. That's a fine logo but the owl covers a lot.

I'll go with: single stick crossing in front of the chest, plus a wing-tip grip. Let's carefully construct.

Actually, here's a neat alternative: the owl holds the stick with its LEFT wing extended downward-outward (left side), the shaft going from upper area... hmm.

Let me try a specific composition: The stick is held vertically-ish diagonally at the owl's right side (viewer right), the shaft going from top (near the head's right, outside the silhouette) down to the ice at bottom-right, with the blade pointing left toward the puck at bottom center-right. Shaft: T=(392,150), B=(420,455)? Nearly vertical, slightly right-leaning. Head right edge at y=150: 250+112*sqrt(1-(68/100)^2)=250+83=333. So T=(392,150) is outside the head ✓. Shaft goes down: at y=300, x = 392 + (150/305)*28 = 406 → outside body (body right edge at y=300: 250+104*sqrt(1-(45/108)^2)=250+94=344) ✓. So the shaft stays outside the owl's silhouette entirely — it's a stick held to the right side, vertical-ish. Then the blade at the bottom: from (420,455) extending LEFT: blade path "M 420 448 Q 432 476 400 490 L 320 500"? That blade would go under the owl (owl bottom at 453, puck at 478-514). Hmm, blade at y 476-500 crossing x 320-430 → overlaps the puck (puck spans x 172-328) slightly at x=320. Fine, or shorten the blade to end at x=350.

Actually blade pointing left toward the puck is nice: blade over the ice in front. But it would collide with the puck. Let's move the puck to the left: puck at cx=170? Then the owl isn't standing on the puck. Alternatively skip the puck and just have the owl standing with the stick's blade on the ground. Or place the puck at the far left bottom (x 60-140) with the blade tip pointing at it — a nice narrative: the owl's stick blade next to a puck. But the owl stands on... nothing (just feet). That's fine! Logo: owl standing, stick in right wing, blade on the ground pointing left, puck to the left of the blade. Hmm, the composition may get cluttered.

Let me simplify: Keep the puck as a base under the owl (looks good, grounds the logo), and put the stick on the right side, vertical-ish, blade at bottom right pointing right (away). Then the shaft is fully visible (not overlapping the owl) except that the right wing should overlap it for the "grip". The right wing spans x 322-404, y 282-468 — the shaft at y=282-468 is at x≈405-419 → just right of the wing. Hmm, the shaft is just outside the wing; to show grip, extend the right wing's tip to touch the shaft, or draw the shaft closer: T=(370,150), B=(400,460). At y=150, head right edge is 333 → 370 outside ✓. At y=250: shaft x = 370 + (100/310)*30 = 380; body/head... head right edge at y=250 is 355 → shaft 380 outside ✓. Face patch right edge 336 ✓. So the shaft at x 370-400 in the y range 150-460, always outside the owl's silhouette (owl max x = 404 at the right wing! The right wing extends to x=404 at y≈400). Shaft at y=400: x = 370+ (250/310)*30 = 394 → the wing at y=400 spans up to ~400 → overlap! Good, so the shaft and wing overlap near y 380-460 → draw the wing over the shaft there → looks like the wing holds the stick. 

But then the blade: shaft ends at (400,460), blade extends... right-down: "Q 412 486 442 489 L 476 486". The blade at x 400-476, y 460-490 — outside the owl, near the puck level (puck right edge 328). Fine.

Hmm, but the stick on the far right, slightly outside the composition. Also the shaft nearly vertical is less dynamic. Let's tilt more: T=(352,140), B=(410,455). dx/dy = 58/315 = 0.184. At y=140 the head's right edge = 250+112*sqrt(1-(78/100)^2)=250+67=317 → shaft 352 is outside ✓ (35px gap). At y=218 head right edge = 362; shaft at y=218: x = 352+0.184*78 = 366 → just outside (4px). Tight. Let's use T=(360,135), B=(415,455): at y=218: x = 360+0.172*83 = 374 → 12px outside the head edge (362) ✓. At y=300: x=387; head at y=300: right edge = 250+112*sqrt(1-(82/100)^2)=250+60=310 → outside ✓. Body at y=345: right edge 354; shaft x = 396 ✓ outside. Right wing extends to ~404 at y≈410: shaft at y=410: x=407 → overlap ✓ good for grip.

So the shaft is a nearly vertical stick on the right side of the owl, top at (360,135) — that's up beside the head, sticking up. Blade at bottom (415,455) extending right to (480,485) — hmm 480 is near the canvas edge (500). Let's put the blade pointing LEFT instead: from (415,455) curve down-left: "M 415 448 Q 424 480 392 490 L 330 498" — the blade tip at x=330, y=498; the puck spans x 172-328, top at 478-494... the blade tip at (330,498) would touch the puck's right edge. Slight overlap is fine (blade in front of puck, resting on it?) Actually the blade could rest ON the puck — cute! But the stick's bottom is at y 455-498 and the puck top at ~478-494. Eh, overlapping shapes without clear depth might look muddy.

Decision: keep the blade pointing right and shrink: shaft bottom at (410,445), blade "Q 420 470 448 474 L 478 470" with stroke width 24 → max x ≈ 478+12 = 490 < 500 ✓.

Hmm, wait. Actually, is a vertical stick on the right side visually good? It resembles a mascot holding a stick upright beside itself — that's a common, clean logo look. Yes, I like it. But it might look like the stick is detached (not obviously held). The right wing overlapping the shaft near the bottom plus the wing being drawn on top helps. Let's make the overlap bigger: draw the right wing with a longer, more extended tip reaching to the shaft. Alternatively, after drawing the shaft, draw a "wing hand": a small navy shape wrapping the shaft at around (395,400).

Let me do this: shaft from (360,135) to (410,445). Then draw a wing-hand over the shaft: a rounded shape at (380-420, 370-420) in navy with cyan accent, like a wing tip wrapping. I'll draw: 
<path d="M368 372 Q404 366 424 392 Q430 410 412 420 Q386 428 366 410 Q356 390 368 372 Z" fill="#0E2338" stroke="#081521" stroke-width="4"/>
Hmm, that shape is over the shaft (shaft at y=390 is x≈400, at y=410 x≈404). The shape spans x 356-430, y 366-428 — it covers the shaft ✓ and connects to the body? The body's right edge at y=390: 250+104*sqrt(1-(45/108)^2)=344; so the shape's left edge (356) is 12px right of the body edge — disconnected. Let's extend the hand shape left to x≈340 so it touches the body/wing: d="M344 366 Q392 358 424 388 Q432 410 410 422 Q372 432 344 408 Q334 386 344 366 Z". Hmm, this could look like a blob. 

Maybe better: make the right wing itself reach the shaft: modify the right wing path so its lower tip curves toward the shaft: right wing: M 326 282 C 378 300 410 348 414 396 C 418 430 400 452 376 452 C 356 452 344 436 350 418 ... 

Simplify: I'll draw the right wing as before, then draw a separate small "wing tip / hand" over the shaft as a rounded rectangle-ish path rotated along the shaft, which reads as the wing gripping. And connect it to the wing by making it overlap the wing's outer edge.

Given complexity, maybe just accept: shaft drawn over the right wing (stick in front), with a grip band (two dark tape lines) across the shaft where it crosses the wing — reading as the stick passing in front of the wing. Honestly, in many simple logos the stick just passes in front of the wing without a hand. It reads fine.

FINAL DECISION: 
- Stick: shaft from (362,132) to (410,448), blade extending right to (478,472). Drawn AFTER the owl (in front), so it overlaps the right wing near the bottom → looks like it's in front of the wing/held.
- Add grip: two short dark tape lines across the shaft near y≈400-415 (where it crosses the wing) — no, tape lines are usually at the top (grip end). Add grip tape near the top (y 160-190) as before.
- Add a small cyan/navy "wing hand" over the shaft at around y 380-420 that merges with the right wing: I'll try a modest shape.

Let me define the right wing to reach out and the hand over the shaft:

Right wing (drawn before stick): 
<path d="M326 284 C378 302 408 352 404 400 C400 442 372 462 344 452 C352 424 350 356 322 300 Z"/>
This wing's rightmost ~x=406 at y≈380. Shaft at y=380: x = 362 + (248/316)*48 = 362+37.7 = 400. So the shaft crosses the wing region around y 360-440 ✓.

Then the stick drawn in front covers part of the wing. Then draw a small hand over the stick: a navy rounded shape at the crossing point that visually is a wing tip gripping: 
<path d="M378 372 Q408 366 424 388 Q428 406 412 416 Q390 424 374 410 Q366 388 378 372 Z" fill="#14304A" stroke="#0B1E2E" stroke-width="4"/> plus cyan accent line. This blob over the shaft at x 366-428, y 366-424 — the wing is right there (wing at y=390 spans ~330-406), so the blob merges with the wing visually ✓. And it covers the shaft ✓. Looks like a wing tip gripping the stick. 

Add cyan feather line on the hand: <path d="M382 378 Q404 374 416 392" stroke="#29A8C6" stroke-width="5" fill="none"/>.

OK. Now let's also double check the blade doesn't overlap the text: blade at y 448-485, text starts around y 520 (font-size 62 baseline 562 → top ≈ 520). Fine.

Also the shaft top at (362,132) — with stroke width 30 the dark outline extends ~15px perpendicular; the top cap at (362,132) with round cap → up to y≈120. Fine within canvas.

Let me also reconsider: is the stick visible enough? It's on the right side, mostly outside the owl. Yes.

Now, maybe add a subtle diagonal "speed line" behind? Not necessary.

Let me write the final SVG with all elements, and mentally verify.

Also consider adding the team name maybe arched? Keep straight.

Let me write out:

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="500" height="640" viewBox="0 0 500 640" role="img" aria-labelledby="logoTitel logoBeschreibung">
  <title id="logoTitel">Owayo Eulers</title>
  <desc id="logoBeschreibung">Eishockey-Logo einer Eule, die einen Eishockeyschläger hält und auf einem Puck steht. Darunter der Schriftzug OWAYO EULERS. Kein Hintergrund (transparent).</desc>

  <!-- Puck (Sockel) -->
  <g id="puck">
    <path d="M172 492 v20 a78 18 0 0 0 156 0 v-20 z" fill="#13253A"/>
    <ellipse cx="250" cy="492" rx="78" ry="18" fill="#25405A"/>
    <ellipse cx="250" cy="492" rx="52" ry="10" fill="none" stroke="#0B1E2E" stroke-width="4" opacity="0.5"/>
  </g>

  <!-- Flügel (hinter Körper, rechter Flügel unter Schläger) -->
  <g fill="#0E2338" stroke="#081521" stroke-width="4" stroke-linejoin="round">
    <path d="M174 284 C124 304 96 362 112 424 C122 458 152 468 176 446 C154 410 152 340 178 298 Z"/>
    <path d="M326 284 C378 302 408 352 404 400 C400 442 372 462 344 452 C352 424 350 356 322 300 Z"/>
  </g>
  <g fill="none" stroke="#29A8C6" stroke-width="7" stroke-linecap="round">
    <path d="M132 330 C120 372 124 412 142 440"/>
    <path d="M368 332 C382 368 386 400 378 428"/>
  </g>

  <!-- Körper -->
  <ellipse cx="250" cy="345" rx="104" ry="108" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
  <ellipse cx="250" cy="360" rx="70" ry="92" fill="#EAF2F7"/>
  <g fill="none" stroke="#29A8C6" stroke-width="5" stroke-linecap="round">
    <path d="M198 302 Q215 322 232 302 Q249 322 266 302 Q283 322 300 302"/>
    <path d="M184 340 Q200 360 216 340 Q232 360 248 340 Q264 360 280 340 Q296 360 312 340"/>
    <path d="M184 378 Q200 398 216 378 Q232 398 248 378 Q264 398 280 378 Q296 398 312 378"/>
    <path d="M196 414 Q212 434 228 414 Q244 434 260 414 Q276 434 292 414"/>
  </g>

  <!-- Kopf -->
  <g id="kopf">
    <path d="M172 160 L150 92 L228 134 Z" fill="#14304A" stroke="#0B1E2E" stroke-width="5" stroke-linejoin="round"/>
    <path d="M328 160 L350 92 L272 134 Z" fill="#14304A" stroke="#0B1E2E" stroke-width="5" stroke-linejoin="round"/>
    <path d="M186 148 L168 110 L212 134 Z" fill="#29A8C6"/>
    <path d="M314 148 L332 110 L288 134 Z" fill="#29A8C6"/>
    <ellipse cx="250" cy="218" rx="112" ry="100" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
    <ellipse cx="250" cy="228" rx="86" ry="74" fill="#EAF2F7" stroke="#29A8C6" stroke-width="4"/>
    <!-- Augen -->
    <g>
      <circle cx="212" cy="222" r="38" fill="#FFFFFF" stroke="#0B1E2E" stroke-width="5"/>
      <circle cx="288" cy="222" r="38" fill="#FFFFFF" stroke="#0B1E2E" stroke-width="5"/>
      <circle cx="216" cy="226" r="21" fill="#29A8C6"/>
      <circle cx="284" cy="226" r="21" fill="#29A8C6"/>
      <circle cx="216" cy="226" r="10" fill="#0B1E2E"/>
      <circle cx="284" cy="226" r="10" fill="#0B1E2E"/>
      <circle cx="207" cy="214" r="5" fill="#FFFFFF"/>
      <circle cx="275" cy="214" r="5" fill="#FFFFFF"/>
    </g>
    <!-- Stirn/Brows -->
    <path d="M164 176 L244 202 L240 220 L160 194 Z" fill="#14304A"/>
    <path d="M336 176 L256 202 L260 220 L340 194 Z" fill="#14304A"/>
    <!-- Schnabel -->
    <path d="M250 244 C237 244 227 251 230 259 L250 296 L270 259 C273 251 263 244 250 244 Z" fill="#F5A623" stroke="#0B1E2E" stroke-width="4" stroke-linejoin="round"/>
  </g>
```

Wait: the brows drawn after the eyes overlap the eyes' top. But the brows are navy shapes on the cream face — they'd extend beyond the face patch? Left brow from (160,194) to (244,202)... face patch left edge at y=194: 250-86*sqrt(1-((194-228)/74)^2)=250-86*sqrt(1-0.211)=250-76.3=173.7. So the brow point (160,194) is outside the face patch (on the navy head). Since both are similar navy tones (#14304A), it blends — fine. Maybe better to keep the brow within the face. Let's adjust the brow start x to 170 and the head is navy anyway so it blends. OK fine.

Hmm, but the brow at (240,220) and (244,202): the inner ends near the beak/center. The beak top is at y=244, so no collision ✓.

Also eyes: the brow bottom edge at x=212 is y≈212; the iris (r=21 at cy 226) top is 205 → partially covered. Slight. Maybe raise the brow: left brow M 164 172 L 244 198 L 240 214 L 160 190 Z → bottom edge at x=212: 190+16=206 → covers less. Let's use that: covers eye from 184 to 206 at x=212 — covers the top of the eye white and a bit of the iris. Good.

Feet:
```
  <g id="fuesse" fill="#F5A623" stroke="#0B1E2E" stroke-width="4">
    <ellipse cx="206" cy="464" rx="9" ry="14"/>
    <ellipse cx="221" cy="468" rx="9" ry="14"/>
    <ellipse cx="236" cy="464" rx="9" ry="14"/>
    <ellipse cx="264" cy="464" rx="9" ry="14"/>
    <ellipse cx="279" cy="468" rx="9" ry="14"/>
    <ellipse cx="294" cy="464" rx="9" ry="14"/>
  </g>
```
Body bottom at 453 → toes centered at 464/468 with ry 14 → span 450-482. Puck top ellipse at cy 492 ry 18 → top 474. So the toes overlap the puck's top surface (474-482) → looks like standing on it ✓.

Stick:
```
  <g id="schlaeger">
    <!-- Schaft -->
    <path d="M362 132 L410 448" fill="none" stroke="#0B1E2E" stroke-width="30" stroke-linecap="round"/>
    <path d="M362 132 L410 448" fill="none" stroke="#D9A75B" stroke-width="17" stroke-linecap="round"/>
    <!-- Klebeband am Griff -->
    <g stroke="#0B1E2E" stroke-width="6" stroke-linecap="round">
      <path d="M352 158 L376 154"/>  ...
```
Grip tape perpendicular lines: shaft direction (48,316) normalized ≈ (0.150,0.988). Perpendicular ≈ (0.988,-0.150) → half length 11 → offset (10.9,-1.65). Point p=(365,175): line from (375.9,173.4) to (354.1,176.6) → "M376 173 L354 177". Second at p=(369,196): from (379.9,194.4) to (358.1,197.6) → "M380 194 L358 198".

Blade: from the shaft's end (410,448) continuing: "M410 442 Q418 470 446 476 L474 472" — hmm, I want the blade to look like a proper hockey blade: the shaft curves into the blade which extends horizontally. Let's define blade path: "M404 440 Q414 468 444 476 L472 472".
Draw: dark stroke width 26 round → then optionally a lighter inner? A hockey blade is usually taped black. Keep it dark navy #0B1E2E. And add an orange accent stripe? Let's add a cyan stripe on the shaft instead: a thin cyan line along the shaft? Could be nice: cyan line width 5 along the shaft center offset. Hmm, the shaft already has wood color. Let's keep wood shaft with dark outline + dark blade. Maybe add a cyan detail: small cyan band where the shaft meets the blade. Skip.

Wait, but the blade pointing right means the stick's blade goes away from the owl. Fine.

Actually, hmm: the shaft bottom at (410,448) and blade extending right to (472,472): the blade's right end at x=472+13 = 485 ✓ within 500.

Now the wing-hand over the shaft: as computed, the shaft at y=390: x = 362 + 48*(390-132)/316 = 362 + 48*0.8165 = 362+39.2 = 401. At y=420: x = 362+48*0.911=406. So the shaft is around x 400-406 in the grip zone. My hand blob: center around (398,395). Let's define: 
<path d="M370 366 Q402 358 424 384 Q432 404 414 418 Q386 428 366 408 Q358 384 370 366 Z" fill="#0E2338" stroke="#081521" stroke-width="4"/>
This spans x 358-430, y 358-428 ✓ covers the shaft there.
Cyan accent: <path d="M374 376 Q400 372 416 392" stroke="#29A8C6" stroke-width="6" fill="none" stroke-linecap="round"/>

Hmm, but the right wing already exists at that area with a cyan line "M368 332 C382 368 386 400 378 428". The hand blob may cover parts. Let me remove the right wing's cyan accent line or move it. Let's change the right wing's cyan line to "M356 320 C372 348 380 372 380 392"? It'd be partly covered. Simpler: remove the right wing cyan accent, keep only the left one. Or place the right wing accent higher: "M352 316 C368 340 376 356 380 372". Eh, let's just keep a shorter accent: <path d="M348 312 C364 334 372 350 376 366"/>. It'll be above the hand blob (which starts at y≈358) — mostly visible.

Hmm, this is getting complicated. Let me reconsider: instead of a blob "hand", make the right wing's shape END with a rounded tip that wraps around the shaft, i.e., draw the wing shape so its lower-right lobe covers the shaft. I'll draw the wing (behind the stick) and then draw a small ellipse over the shaft as the "gripping" tip:

<g id="griff">
  <ellipse cx="400" cy="392" rx="26" ry="20" transform="rotate(-20 400 392)" fill="#0E2338" stroke="#081521" stroke-width="4"/>
  <path d="M382 384 Q400 378 414 392" stroke="#29A8C6" stroke-width="5" fill="none" stroke-linecap="round"/>
</g>

An ellipse rotated -20° at (400,392) with rx 26 → spans x 374-426 ✓ covers shaft (401). It's connected-ish to the wing (the wing at y=392 extends to x≈404) ✓ overlapping. Good, simpler.

Let me double check the right wing path extent: "M326 284 C378 302 408 352 404 400 C400 442 372 462 344 452 C352 424 350 356 322 300 Z". The outer edge goes from (326,284) via control points to (404,400), then to (344,452), then back up. So at y≈390 the wing's right boundary ≈ 404 ✓, and the grip ellipse at cx 400 rx 26 spans 374-426, overlapping the wing ✓ and the shaft ✓. 

Now text. Also maybe add small cyan chevrons on either side of "EULERS"? Let's add two small cyan triangles flanking. Eh, add simple: a cyan horizontal rule under OWAYO? Let's skip extra.

Let me reconsider the overall composition: the owl head top (tufts at y=92) and the stick top at y≈120; the text at bottom. Left side: the left wing at x=96; the canvas left edge 0 → lots of empty space on the left compared to the right where the stick is at x 470. Let's center the whole composition: the owl+stick group spans x from 96 to 485 → center 290. The canvas center is 250. So the composition is shifted right by 40. Let's shift the owl left by ~20 and/or reduce the blade extension. Alternatively widen the viewBox to 520 and center at... Let's adjust: shift the stick blade to end at x=455 instead of 472, and shift the owl right? Hmm.

Let me compute: owl wings span x 96-408 (with grip to 426); stick to 485. Content bounds: left 96, right 485 → width 389, center 290.5. To center at 250, shift everything left by 40. That's a big change to all coordinates. Easier: adjust the viewBox to be wider on the left, e.g., viewBox="0 0 580 640" with the content shifted? Hmm, simpler: change the viewBox x-origin: viewBox="-20 0 540 640"? Then the visible region x from -20 to 520, center = 250 ✓ (since content center 290.5... no: visible center = -20 + 540/2 = 250; content center 290.5 → still off by 40).

I want visible center = content center 290.5 → viewBox x from 290.5-270 = 20.5 to 560.5. So viewBox="20 0 540 640" with width 540 height 640. Hmm, that leaves asymmetric white space... Actually let's just directly set the viewBox to encompass content nicely: content x 96-485 (width 389), y 92-610 (text bottom ~610, plus descender). Let's set viewBox="60 60 440 580"? Let's compute: we want some margin: content x 96→485, add 30 margin each side: viewBox x=66, width=449. Content y: tuft top 92 (minus stroke ~5 → 87) to text bottom ~608; add margin 25: viewBox y=62, height=571.

Hmm, using a non-zero viewBox origin is fine but let's keep it simple and instead re-center content by shifting via a group transform. Cleanest: wrap the whole logo in <g transform="translate(-40,0)">? But then the text centering also shifts — that's fine since the text should be centered relative to the composition... Actually the text should be centered under the owl, not the whole composition. Typically the wordmark is centered on the mascot. The mascot (owl) spans 96-408 → center 252 ≈ 250 ✓. So the text should be centered at 250, and the stick extends right. That's acceptable and normal for logos (an asymmetric prop). 

So keep text at x=250 and just make sure the canvas has balanced whitespace. Let's set viewBox="0 0 500 640" and check: content x 96-485. Left margin 96, right margin 15. Too tight on the right. Let's reduce the blade: make the shaft steeper and the blade shorter so the right edge is ~460, and also add a small element on the left bottom (e.g., a small cyan "ice" swoosh or the puck is at 172-328 ✓ centered).

Option: extend the left side with a subtle detail — e.g., two cyan speed lines on the left, or make the puck wider... Actually, let's mirror the composition: put the stick on the left and... no.

Simplest fix: viewBox="40 40 460 600"? Let's compute for balance: content x 96-485 → I want equal margins: with viewBox width W starting at X0: left margin = 96 - X0, right margin = (X0+W) - 485. Set equal: 96-X0 = X0+W-485 → W = 581 - 2X0. Choose X0=60 → W=461; then margins = 36 each ✓. Content y: 87 to ~610 → with margin 30: Y0=57, H=583. So viewBox="60 57 461 583", width="461" height="583". Meh, odd numbers. Let's just use viewBox="60 55 460 585" width="460" height="585".

Hmm, but a cleaner approach for a logo file: viewBox="0 0 460 585" with all coordinates shifted by (-60,-55). That requires editing all coordinates — error-prone but doable... Actually I could use a top-level group transform: <g transform="translate(-60,-55)"> ... </g> with viewBox="0 0 460 585". That's clean and valid, no external resources. 

Let's do: viewBox="0 0 460 585", and inside <g transform="translate(-60,-55)">. Then content x 96→36 (margin 36 ✓), right 485→425 (margin 460-425=35 ✓). Content y 87→32 (top margin 32 ✓), bottom 610→555 (margin 585-555=30 ✓). 

Let me double check the text bottom: font-size 34 at baseline y=602 → descender not for caps; the glyph bottom is at 602 → shifted 547, margin 38. Fine.

Actually let me reconsider the vertical: "OWAYO" baseline at 562, font-size 62 → cap top at 562-45 = 517. Puck bottom at 512 (492+20). Gap 5px between the puck bottom and the text cap top. Tight! Let's move the text down: OWAYO baseline at 575 (cap top 530), EULERS baseline at 612. Then content bottom = 612 → shifted 557; canvas height needs ~600. Let's set viewBox height 600 with translate(-60,-55): content y 87→32, 612→557, bottom margin 43 ✓. Hmm let's just set viewBox="0 0 460 600" and translate(-60,-50): content y: 87→37 top margin ✓; 612→562, bottom margin 38 ✓. x margins as computed 36/35 ✓.

Good: viewBox="0 0 460 600", width="460" height="600", inner group translate(-60,-50).

Now the vertical gap between the puck bottom (512) and the OWAYO cap top (530) = 18 ✓ better.

Let me finalize the text:
<text x="248" y="575" text-anchor="middle" font-family="'Arial Black', 'Arial', Helvetica, sans-serif" font-weight="900" font-size="64" letter-spacing="3" fill="#14304A">OWAYO</text>
Width estimate: Arial Black caps ~0.72em → 5*46 = 230 + spacing 12 = 242 → fits in 460 ✓.
<text x="245" y="612" text-anchor="middle" font-family="'Arial', Helvetica, sans-serif" font-weight="700" font-size="34" letter-spacing="11" fill="#29A8C6">EULERS</text>
Width: 6*0.72*34 = 147 + 5*11 = 202 ✓.

Maybe make "EULERS" navy and "OWAYO" cyan? Navy main + cyan secondary is fine as is.

Add two small cyan bars flanking EULERS for style:
<path d="M60 600 h70 v6 h-70 z"/> hmm placement relative to the text. Let's add small chevrons: 
left: <path d="M55 598 L100 598 L100 604 L55 604 Z" fill="#29A8C6"/> — but the EULERS text spans x from ~144 to ~346 (centered 245, width 202). Bars at x 60-120 and 370-430 at y 598-604 would align with the text's vertical middle (baseline 612, cap top 588 → middle ~600) ✓. Nice detail. Let's add them, maybe with a slight taper. Keep simple rects with rounded ends: <rect x="60" y="597" width="62" height="6" rx="3" fill="#29A8C6"/> and <rect x="328" y="597" width="62" height="6" rx="3" fill="#29A8C6"/>. Hmm, EULERS ends around x=346, so the right bar at 328 overlaps. Let me compute more carefully: "EULERS" in Arial Bold at 34px: cap widths ~0.68em → E=23, U=24.5, L=20.5, E=23, R=24.5, S=22.7 ≈ 138 + letter-spacing 11*6=66 → ~204. Centered at 245 → from 143 to 347. So the left bar should end before 143: x 55-115? And the right bar start after 347: 385-445? But 445 is beyond 460-? Content right edge is 425 (the blade). Bars at 385-445 → 445 shifted = 385, margin 75 from right edge. Fine but asymmetric with the left bar. Let's skip the bars to avoid risk of overlapping text. Or place them symmetric about 250: left bar x 100-160? No, that overlaps text (143). 

Skip the bars. Instead maybe put a thin cyan line under "OWAYO"? Nah. Keep clean.

Hmm, alternatively make the wordmark single-line "OWAYO EULERS" — that could be more compact and cleaner. Font-size 44, letter-spacing 2: width ≈ 12 chars*0.72*44 = 380 + 22 = 402 → fits in 460 (margins 29 each). Two lines look more "team-like". I'll keep two lines but let me reconsider: two-line stacking with the puck bottom at 512 and text 530-612 → total height fine.

I'll go with two lines.

One more check: does the stick overlap "EULERS"/"OWAYO"? The blade is at y 440-485, text top 530 ✓ no overlap.

Now also check the head vs stick: the stick top at (362,132) with stroke 30 → the cap extends perpendicular ±15 and along ±15: the topmost point ≈ (362+15*0.15, 132-15*0.988) = (364,117). Head at y=130: right edge = 250+112*sqrt(1-(88/100)^2)=250+58=308. So the stick top is well right of the head ✓ 54px gap. Good. Tuft right apex at (350,92) with stroke → up to x 355. The stick top at x≈355-372, y 117-132. Hmm, they're close: the tuft at (350,92) descending to (328,160)/(272,134) — the tuft's lower-right edge from (350,92) to (328,160): at y=130 the tuft edge x = 350 - (38/68)*22 = 350-12.3=337.7. The stick's left edge at y=130 ≈ 364-15=349? Let's compute the stick's left boundary: the shaft center line at y=130 → x = 362 + 48*(130-132)/316 ≈ 361.7; the perpendicular offset ±15 in the direction (0.988,-0.150)*(-1) → left edge point = (361.7 - 14.8, ...) = 347. So the stick's left edge at y≈130 is x=347 and the tuft edge is at 337.7 → a 9px gap. Tight but OK, they don't overlap. Maybe move the stick slightly right/up: T=(368,124), B=(414,450). Then at y=130 the left edge ≈ 353 → gap 15 ✓. And the blade: from (414,450) to (476,474): right edge 476+13=489 → margin: shifted by -60 → 429, canvas 460 → margin 31 ✓.

Recompute the shaft center for the grip ellipse: direction (46,326) → at y=392: x = 368 + 46*(392-124)/326 = 368 + 46*0.822 = 368+37.8 = 406. So the grip ellipse cx should be ~406. Set cx=406, rx=26 → spans 380-432; the wing's right boundary at y=392 ≈ 404 → overlap ✓. Right canvas edge: the blade at 489. Fine.

Also check the stick at y=450 (bottom) and the puck: the puck spans 172-328 → no overlap ✓.

Let me also verify the shaft doesn't overlap the "EULERS" text: no.

Now let me double check the left wing path and the cyan accent: "M132 330 C120 372 124 412 142 440" — inside the left wing? The left wing path: M174 284 C124 304 96 362 112 424 C122 458 152 468 176 446 C154 410 152 340 178 298 Z. The wing's interior at y=380: outer boundary from the first curve — roughly x≈100; inner boundary (return curve from (176,446) via C154 410, 152 340 to (178,298)) → at y=380 the inner boundary x ≈ 153. So the interior spans ~100-153 at y=380. My cyan accent at y=380 is x≈123 ✓ inside. At y=440 the accent is at x=142; the wing interior at y=440: the lower part — the wing's bottom region spans maybe 118-165. x=142 ✓ ok.

At y=330 the accent is at x=132; the wing interior at y=330 spans ~98-155 ✓.

Right wing: "M326 284 C378 302 408 352 404 400 C400 442 372 462 344 452 C352 424 350 356 322 300 Z" — the interior at y=340: outer boundary from the first curve ≈ x 396; inner boundary from the last curve ≈ 350. So the interior spans 350-396 at y=340? Hmm, that seems narrow; the wing's inner edge (the curve C352 424, 350 356 → 322 300) at y=340 is around x≈350, and the outer edge at y=340 ≈ 398. OK, the wing is a crescent ~48 wide. Fine.

Right cyan accent: I decided to place it at "M348 312 C364 334 372 350 376 366" → at y=340 x≈372 ✓ inside (350-398). At y=366 x=376 ✓. But the grip ellipse (380-432, y 372-412) may cover the accent's end at y=366 → minor.

Actually, let me simplify: give the right wing a cyan accent similar to the left: "M368 330 C380 372 376 412 358 440" (mirrored left). Then the grip ellipse covers part of it. Hmm. I'll use the shorter accent as planned.

Now, one concern: the grip ellipse drawn over the shaft at (406,392) — the shaft's dark outline is 30 wide, the ellipse rx 26 ry 20 → covers the shaft's width (30) partially: the ellipse's vertical extent at x=406 is ±20 → the shaft's width perpendicular... The shaft crosses the ellipse; the ellipse is 52 wide and 40 tall; the shaft is 30 wide (perpendicular) but nearly vertical, so horizontally it spans ~30.6 → the ellipse covers it fully horizontally? The ellipse at its widest (y=392) spans x 380-432, covering the shaft (391-421) ✓. Above/below y=392 the ellipse narrows, but the shaft continues vertically out of the ellipse — that's the point: the shaft appears to emerge from the "wing" ✓. Good, looks like a grip.

But it will look like a floating blob on the shaft unless connected to the wing — the wing's right boundary at y≈392 is 404, the ellipse spans 380-432 → overlap 380-404 ✓ connected.

Good.

Also the grip ellipse fill #0E2338 same as the wing → merges ✓.

Now let's double-check the eyes/brow coordinates once more and the beak.

Face patch: cx 250 cy 228 rx 86 ry 74 → x 164-336, y 154-302.
Eyes r=38 at (212,222) & (288,222): spans x 174-250 & 250-326, y 184-260 ✓ inside the face patch? At y=184 (dy=-44): face half-width = 86*sqrt(1-(44/74)^2)=86*sqrt(1-0.354)=86*0.804=69 → x 181-319. The eye's topmost point (212,184) — is x=212 within 181-319 ✓. The eye's leftmost point (174,222): the face at y=222 half-width ≈ 85.8 → x 164-336 ✓. Good, the eyes are inside the face patch with the cyan rim visible.

Brow left: M164 172 L244 198 L240 214 L160 190 Z. Hmm the outer point (160,190) is outside the face patch (face left at y=190: half-width=86*sqrt(1-(38/74)^2)=86*0.858=73.8 → 176-324; x=160 is outside) → the brow's outer tip extends onto the navy head. Since the brow is navy #14304A and the head is #14304A, it just merges — invisible extension. Fine. But the brow's top-left corner at (164,172) also on navy. OK.

Actually, to make the brow read better, maybe make it a slightly different color, e.g., #0B1E2E (darker) so it's visible against both the cream face and navy head. Let's use #0E2338 with no stroke. Then it's visible on the cream face and slightly visible on the head. Let's do fill="#0E2338".

Hmm, but then the brow over the white eye — dark, good.

Let me reconsider: brows from (164,172) to (244,198): the top edge crosses the eye circle's top-left. Eye top at y=184 at x=212. The brow top edge at x=212: y = 172 + (48/80)*26 = 187.6. Hmm, so at x=212 the brow's top is at 187.6, below the eye top (184) → the eye's top sliver (184-187.6) remains white above the brow. That looks odd (a thin white sliver above the brow). Better: raise the brow so its top edge is above the eye's top: the brow should start higher on the outside. Let's set the brow: M162 166 L246 196 L242 214 L158 184 Z. Top edge at x=212: 166 + (50/84)*30 = 183.9 ≈ eye top 184 ✓ good. Bottom edge at x=212: 184+ (50/84)*30 = 201.9 → hmm the bottom edge from (158,184) to (242,214): at x=212: 184 + (54/84)*30 = 203.3. So the brow covers the eye from 184 to ~203 at x=212. The iris top is at 226-21=205 → the iris is fully visible ✓ and the brow just covers the eye's upper part ✓ nice fierce look.

But does the brow cover the eye's white too much elsewhere? At x=190 (the eye's left area): the eye's top boundary y = 222 - sqrt(38²-22²) = 222-30.8=191. The brow's bottom edge at x=190: 184+(32/84)*30=195.4 → covers 191-195 ✓ fine.

Right brow mirrored: M338 166 L254 196 L258 214 L342 184 Z.

Beak: from (250,244) down to (250,296). The brow's inner ends at y 196-214 near x 246-258 — the beak top at 244 ✓ no overlap.

Now the facial disc: a common owl look has a heart-shaped face; my ellipse is fine.

Let me also add small cyan "eyelid" accents? No, enough.

Add nostrils? Skip.

Let me now assemble the final SVG and double check syntax.

Also: should I include a background? "Der Hintergrund des Logos soll einfarbig sein, am besten besitzt das Logo gar keinen Hintergrund." → transparent ✓. I'll note that in the desc.

Final code:

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="460" height="600" viewBox="0 0 460 600" role="img" aria-labelledby="titel beschreibung">
  <title id="titel">Owayo Eulers – Eishockey-Logo</title>
  <desc id="beschreibung">Logo einer Eule mit Eishockeyschläger, die auf einem Puck steht; darunter der Schriftzug „OWAYO EULERS“. Hintergrund: transparent.</desc>

  <g transform="translate(-60,-50)">
    ...
  </g>
</svg>
```

Wait — the quotation marks inside desc: use plain text without special quotes to be safe: "OWAYO EULERS".

Let me write the complete final file.

Order recap:
1. puck
2. wings (both) + cyan accents
3. body + belly + chest feathers
4. feet (toes)
5. head group (tufts, head, face, eyes, brows, beak)
6. stick (shaft, tape, blade)
7. grip ellipse
8. text

Hmm, feet should be drawn after the body (over it) but the head is above so no conflict. Feet after body ✓.

Wait: the puck is drawn first, and the body/puck: the body's bottom (453) vs the puck's top (474) → the body doesn't overlap the puck; the toes bridge the gap ✓.

Also I should double check the puck's arc syntax: `<path d="M172 492 v20 a78 18 0 0 0 156 0 v-20 z" fill="#13253A"/>` — after "a78 18 0 0 0 156 0" the current point is (328,512), then "v-20" → (328,492), then z closes to (172,492) ✓.

Let me write the chest feather paths again (computed) and confirm they're inside the belly:
Belly: cx250 cy360 rx70 ry92 → y 268-452.
Row1 y=302: half-width = 70*sqrt(1-(58/92)²) = 70*sqrt(1-0.3977)=70*0.776=54.3 → x 195.7-304.3. My row1 spans 198-300 ✓.
Row2 y=340: half-width=70*sqrt(1-(20/92)²)=70*0.976=68.3 → 181.7-318.3. Row2 spans 184-312 ✓.
Row3 y=378: half-width = 70*sqrt(1-(18/92)²)=68.7 → 181-319. Row3 spans 184-312 ✓.
Row4 y=414: half-width=70*sqrt(1-(54/92)²)=55.9 → 194-306. Row4 spans 196-292 ✓.

The scallops dip down ~15px (Q control at +20 → the curve's max is ~+15). Row1 dips to ~317; row2's baseline is 340 ✓ no overlap. Good.

Now text font: use font-family="Verdana, 'DejaVu Sans', Arial, sans-serif"? Arial Black may not exist everywhere; fallback to bold Arial. Use font-weight="900" and font-family="'Arial Black', 'Helvetica Neue', Helvetica, Arial, sans-serif".

Let me finalize.

Also add a slight highlight on the head (a cyan crest marking)? Add a small cyan marking on the forehead between the eyes: a path like a "V": M250 150 L232 176 L250 168 L268 176 Z fill cyan. Nice detail — a cyan forehead marking. Let's include: <path d="M250 148 L228 180 L250 170 L272 180 Z" fill="#29A8C6"/>. Check it's within the head (head top at 118, so y 148-180 ✓) and above the eyes (eye top 184) ✓.

Hmm, but it might clash with the brows (brow top at ~184). The marking's bottom is 180 ✓ ok.

Let me write everything now.

Final check on the stick tape lines: shaft from (368,124) to (414,450). Direction (46,326), normalized (0.1396,0.9902). Perp (0.9902,-0.1396) → half 11 → offset (10.9,-1.5).
Tape line 1 at p=(371,155): from (381.9,153.5) to (360.1,156.5) → "M382 153 L360 157".
Tape line 2 at p=(374,178): from (384.9,176.5) to (363.1,179.5) → "M385 176 L363 180".

Blade: shaft end (414,450); blade path: "M408 442 Q418 472 448 478 L474 474" with dark stroke 26. Let's make the blade shape read well: the shaft curves down and then the blade extends right. Actually the blade should be roughly perpendicular... In a stick held with the shaft diagonal, the blade at the bottom curves forward. My curve: from (408,442) via control (418,472) to (448,478), then to (474,474) — a smooth hook to the right ✓.

Let me draw the blade first (behind the shaft? same color anyway) — both dark navy so order doesn't matter.

Maybe add a subtle lighter highlight on the blade: <path d="M420 470 Q442 476 466 472" stroke="#25405A" stroke-width="6" fill="none"/> — a subtle sheen. Optional; include for polish.

Also, the wood shaft: color #D9A75B with dark outline #0B1E2E ✓.

Alright, writing the final answer.

One more consideration: "Eulers" – maybe a nod to Euler's number? Not needed.

Let me write the SVG.

Also ensure no self-closing issues, all attributes quoted.

Final SVG text:

<svg xmlns="http://www.w3.org/2000/svg" width="460" height="600" viewBox="0 0 460 600" role="img" aria-labelledby="logoTitel logoDesc">
  <title id="logoTitel">Owayo Eulers</title>
  <desc id="logoDesc">Eishockey-Logo: Eine Eule mit Eishockeyschlaeger steht auf einem Puck. Darunter der Schriftzug OWAYO EULERS. Der Hintergrund ist transparent.</desc>

  <g transform="translate(-60 -50)">

    <!-- Puck -->
    <g>
      <path d="M172 492 v20 a78 18 0 0 0 156 0 v-20 z" fill="#13253A"/>
      <ellipse cx="250" cy="492" rx="78" ry="18" fill="#25405A"/>
      <ellipse cx="250" cy="492" rx="52" ry="10" fill="none" stroke="#0B1E2E" stroke-width="4" opacity="0.45"/>
    </g>

    <!-- Fluengel -->
    <g fill="#0E2338" stroke="#081521" stroke-width="4" stroke-linejoin="round">
      <path d="M174 284 C124 304 96 362 112 424 C122 458 152 468 176 446 C154 410 152 340 178 298 Z"/>
      <path d="M326 284 C378 302 408 352 404 400 C400 442 372 462 344 452 C352 424 350 356 322 300 Z"/>
    </g>
    <g fill="none" stroke="#29A8C6" stroke-width="7" stroke-linecap="round">
      <path d="M132 330 C120 372 124 412 142 440"/>
      <path d="M348 312 C364 334 372 350 376 366"/>
    </g>

    <!-- Koerper -->
    <ellipse cx="250" cy="345" rx="104" ry="108" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
    <ellipse cx="250" cy="360" rx="70" ry="92" fill="#EAF2F7"/>
    <g fill="none" stroke="#29A8C6" stroke-width="5" stroke-linecap="round">
      <path d="M198 302 Q215 322 232 302 Q249 322 266 302 Q283 322 300 302"/>
      <path d="M184 340 Q200 360 216 340 Q232 360 248 340 Q264 360 280 340 Q296 360 312 340"/>
      <path d="M184 378 Q200 398 216 378 Q232 398 248 378 Q264 398 280 378 Q296 398 312 378"/>
      <path d="M196 414 Q212 434 228 414 Q244 434 260 414 Q276 434 292 414"/>
    </g>

    <!-- Fuesse -->
    <g fill="#F5A623" stroke="#0B1E2E" stroke-width="4">
      <ellipse cx="206" cy="464" rx="9" ry="14"/>
      ...
    </g>

    <!-- Kopf -->
    ...
  </g>
</svg>

I think we're good. Let me write it fully and carefully.

Double-check the toes: body bottom at 453; toes at cy 464/468 with ry 14 → top 450/454. So the toes start right at the body's bottom edge ✓. And the puck's top ellipse (cy 492 ry 18) top edge is 474 → the toes' bottom (478/482) overlaps the puck's top surface ✓ good.

Write final answer.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="460" height="600" viewBox="0 0 460 600" role="img" aria-labelledby="logoTitel logoDesc">
  <title id="logoTitel">Owayo Eulers</title>
  <desc id="logoDesc">Eishockey-Logo: Eine Eule mit Eishockeyschlaeger steht auf einem Puck. Darunter der Schriftzug OWAYO EULERS. Der Hintergrund ist transparent.</desc>

  <g transform="translate(-60 -50)">

    <!-- ===== Puck (Sockel) ===== -->
    <g>
      <path d="M172 492 v20 a78 18 0 0 0 156 0 v-20 z" fill="#13253A"/>
      <ellipse cx="250" cy="492" rx="78" ry="18" fill="#25405A"/>
      <ellipse cx="250" cy="492" rx="52" ry="10" fill="none" stroke="#0B1E2E" stroke-width="4" opacity="0.45"/>
    </g>

    <!-- ===== Fluengel ===== -->
    <g fill="#0E2338" stroke="#081521" stroke-width="4" stroke-linejoin="round">
      <path d="M174 284 C124 304 96 362 112 424 C122 458 152 468 176 446 C154 410 152 340 178 298 Z"/>
      <path d="M326 284 C378 302 408 352 404 400 C400 442 372 462 344 452 C352 424 350 356 322 300 Z"/>
    </g>
    <g fill="none" stroke="#29A8C6" stroke-width="7" stroke-linecap="round">
      <path d="M132 330 C120 372 124 412 142 440"/>
      <path d="M348 312 C364 334 372 350 376 366"/>
    </g>

    <!-- ===== Koerper ===== -->
    <ellipse cx="250" cy="345" rx="104" ry="108" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
    <ellipse cx="250" cy="360" rx="70" ry="92" fill="#EAF2F7"/>
    <g fill="none" stroke="#29A8C6" stroke-width="5" stroke-linecap="round">
      <path d="M198 302 Q215 322 232 302 Q249 322 266 302 Q283 322 300 302"/>
      <path d="M184 340 Q200 360 216 340 Q232 360 248 340 Q264 360 280 340 Q296 360 312 340"/>
      <path d="M184 378 Q200 398 216 378 Q232 398 248 378 Q264 398 280 378 Q296 398 312 378"/>
      <path d="M196 414 Q212 434 228 414 Q244 434 260 414 Q276 434 292 414"/>
    </g>

    <!-- ===== Fuesse ===== -->
    <g fill="#F5A623" stroke="#0B1E2E" stroke-width="4">
      <ellipse cx="206" cy="464" rx="9" ry="14"/>
      <ellipse cx="221" cy="468" rx="9" ry="14"/>
      <ellipse cx="236" cy="464" rx="9" ry="14"/>
      <ellipse cx="264" cy="464" rx="9" ry="14"/>
      <ellipse cx="279" cy="468" rx="9" ry="14"/>
      <ellipse cx="294" cy="464" rx="9" ry="14"/>
    </g>

    <!-- ===== Kopf ===== -->
    <g>
      <!-- Ohrbuetschel -->
      <path d="M172 160 L150 92 L228 134 Z" fill="#14304A" stroke="#0B1E2E" stroke-width="5" stroke-linejoin="round"/>
      <path d="M328 160 L350 92 L272 134 Z" fill="#14304A" stroke="#0B1E2E" stroke-width="5" stroke-linejoin="round"/>
      <path d="M186 148 L168 110 L212 134 Z" fill="#29A8C6"/>
      <path d="M314 148 L332 110 L288 134 Z" fill="#29A8C6"/>

      <!-- Kopf -->
      <ellipse cx="250" cy="218" rx="112" ry="100" fill="#14304A" stroke="#0B1E2E" stroke-width="5"/>
      <!-- Stirnzeichnung -->
      <path d="M250 148 L228 180 L250 170 L272 180 Z" fill="#29A8C6"/>
      <!-- Gesichtsscheibe -->
      <ellipse cx="250" cy="228" rx="86" ry="74" fill="#EAF2F7" stroke="#29A8C6" stroke-width="4"/>

      <!-- Augen -->
      <circle cx="212" cy="222" r="38" fill="#FFFFFF" stroke="#0B1E2E" stroke-width="5"/>
      <circle cx="288" cy="222" r="38" fill="#FFFFFF" stroke="#0B1E2E" stroke-width="5"/>
      <circle cx="216" cy="226" r="21" fill="#29A8C6"/>
      <circle cx="284" cy="226" r="21" fill="#29A8C6"/>
      <circle cx="216" cy="226" r="10" fill="#0B1E2E"/>
      <circle cx="284" cy="226" r="10" fill="#0B1E2E"/>
      <circle cx="207" cy="214" r="5" fill="#FFFFFF"/>
      <circle cx="275" cy="214" r="5" fill="#FFFFFF"/>

      <!-- entschlossene Brauen -->
      <path d="M162 166 L246 196 L242 214 L158 184 Z" fill="#0E2338"/>
      <path d="M338 166 L254 196 L258 214 L342 184 Z" fill="#0E2338"/>

      <!-- Schnabel -->
      <path d="M250 244 C237 244 227 251 230 259 L250 296 L270 259 C273 251 263 244 250 244 Z"
            fill="#F5A623" stroke="#0B1E2E" stroke-width="4" stroke-linejoin="round"/>
    </g>

    <!-- ===== Eishockeyschlaeger ===== -->
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <!-- Klinge -->
      <path d="M408 442 Q418 472 448 478 L474 474" stroke="#0B1E2E" stroke-width="26"/>
      <path d="M424 470 Q444 476 466 472" stroke="#25405A" stroke-width="6"/>
      <!-- Schaft -->
      <path d="M368 124 L414 450" stroke="#0B1E2E" stroke-width="30"/>
      <path d="M368 124 L414 450" stroke="#D9A75B" stroke-width="17"/>
      <!-- Griffband -->
      <g stroke="#0B1E2E" stroke-width="6">
        <path d="M382 153 L360 157"/>
        <path d="M385 176 L363 180"/>
      </g>
    </g>

    <!-- Fluegelspitze, die den Schaft umschliesst -->
    <g>
      <ellipse cx="406" cy="392" rx="26" ry="20" transform="rotate(-20 406 392)"
               fill="#0E2338" stroke="#081521" stroke-width="4"/>
      <path d="M388 384 Q406 378 420 392" fill="none" stroke="#29A8C6" stroke-width="5" stroke-linecap="round"/>
    </g>

    <!-- ===== Schriftzug ===== -->
    <g>
      <text x="248" y="575" text-anchor="middle" fill="#14304A"
            font-family="'Arial Black', 'Helvetica Neue', Helvetica, Arial, sans-serif"
            font-weight="900" font-size="64" letter-spacing="3">OWAYO</text>
      <text x="245" y="612" text-anchor="middle" fill="#29A8C6"
            font-family="'Helvetica Neue', Helvetica, Arial, sans-serif"
            font-weight="700" font-size="34" letter-spacing="11">EULERS</text>
    </g>

  </g>
</svg>
```
