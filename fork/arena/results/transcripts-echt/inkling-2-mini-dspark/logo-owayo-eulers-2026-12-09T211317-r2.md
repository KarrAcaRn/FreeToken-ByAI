# inkling-2-mini-dspark - logo-owayo-eulers (2026-12-09T21:13:17)

## Antwort (9773 Tokens, 81.243 s, Ende: stop)

### Denkphase

The user wants a logo for an ice hockey team. The logo should contain an owl and ice hockey sticks. The team name is "Owayo Eulers". Background should be solid or none. Answer with exactly one complete SVG document in a code block.

Let me design an SVG: a circular badge/emblem maybe with an owl sitting on crossed hockey sticks. "Eule" = owl. "Eishockeyschläger" = ice hockey sticks (crossed). Colors: maybe dark navy, ice blue, gold.

Design plan:
- viewBox 0 0 512 512.
- No background (transparent) or subtle. They said background solid, best no background at all. So just shapes.
- Crossed hockey sticks: two hockey sticks crossing behind owl. Hockey stick shape: shaft line with a blade (curved hook at bottom). I can draw with paths.
- Owl: body oval, head, ear tufts, big eyes (circles), beak, wings, feet. Maybe stylized geometric owl.
- Text "Owayo Eulers"? Logo could include text. The user says "Erstelle ein Logo... Das Team heißt 'Owayo Eulers'." Logo containing owl and sticks; including team name text would be nice. Text in SVG using font family serif/sans-serif — no external resources, system fonts fine.

Let me create a clean flat-design logo:

Colors:
- Navy: #16243a or #1b2a41
- Ice blue: #7fd4ff / #a8e0ff
- Gold: #f5b942
- White: #ffffff

Composition:
- Circle emblem outline? Maybe two crossed sticks, owl in center on top.
- Text at bottom: "OWAYO" large, "EULERS" maybe below, or "Owayo Eulers" curved? Keep simple: text below emblem or within.

Let me draft:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 640">
  <!-- crossed sticks -->
  <g>
    <!-- left stick -->
    <path d="..." />
    <!-- right stick -->
  </g>
  <!-- owl -->
  ...
  <!-- text -->
</svg>
```

Hockey stick path: shaft from top-left to bottom-right, blade at the end. Draw one stick as a stroked path with round linecap, then blade as a curved path.

Simple approach: stick = line from (150,60) to (300,380); blade = path from (300,380) curving to (360,400). Use stroke width 14, round caps. Color gold or white.

Right stick mirrored: line from (362,60) to (212,380); blade from (212,380) curving to (152,400).

Owl centered around (256, 230). Body: ellipse rx=90 ry=105 at (256,235). Head tuft: two triangles at top. Eyes: two big circles white with dark pupils and gold rings. Beak: small triangle orange. Wings: two ellipses/paths on sides. Feet gripping? maybe three small lines at bottom of body. Chest feather scallops: arcs.

Text: "OWAYO" at y ~ 520, font-size 44, letter-spacing 6, fill white/navy? Without a background, text color should be visible — since no background, use dark navy? The viewer may have unknown background. Typically these logos are displayed on white; navy text would be visible. But navy owl body might vanish? Use ice-blue/gold/white with navy outline stroke to define edges. Add stroke outlines around shapes for definition on any background. That's a good approach: give main shapes a dark navy stroke.

Actually with transparent background, dark navy outlines + navy text = good visibility on white. On dark background, white text better. Hmm. The request: "Hintergrund einfarbig, am besten gar keinen Hintergrund" — transparent background best. I'll do a badge with its own solid circle? No—they said no background best. I'll keep transparent, use white/ice-blue shapes with navy stroke, and text in navy with maybe gold. Navy outline ensures shapes visible on dark-ish backgrounds; text navy visible on light backgrounds. Could do text in two-tone with stroke? Text with paint-order stroke white... Simpler: text fill navy with subtle gold stroke? Keep clean: navy text, gold accents.

Alternatively include a solid circle badge behind everything as part of logo — but they said background solid is fine but best no background. I'll go transparent, no big circle. Maybe include a thin ring? A thin ring is a shape, not background. Could look like a classic logo. I'll include a thin gold ring and crossed sticks — tasteful.

Let me write coordinates carefully.

Canvas: viewBox="0 0 512 640".

Ring: circle cx=256 cy=240 r=190, stroke gold #f2b84b, stroke-width 6, fill none. Maybe double ring: r=190 and r=178 thin white. 

Crossed sticks: They should be behind owl.
Left stick: from (170,80) to (300,430) — diagonal. Blade at bottom. Actually sticks typically crossed with blades at bottom. Shaft stroke #d8e6f2? Use ice blue #bfe3ff with navy stroke? Stroked paths with stroke can't have double stroke easily; I can draw outline path (thicker, navy) then inner path (thinner, ice blue). That's doable: same path with stroke-width 20 navy, then stroke-width 12 ice blue.

Blade: path M 300 430 q 6 26 30 30 l 26 2 — a curved hook. Draw as stroke similarly: navy width 18, ice width 10.

Right stick mirrored about x=256: from (342,80) to (212,430), blade from (212,430) q -6 26 -30 30 l -26 2.

Owl:
- Ear tufts: path M 196 120 L 186 66 L 236 104 Z and M 316 120 L 326 66 L 276 104 Z — triangles with stroke navy.
- Head/body: ellipse cx=256 cy=250 rx=95 ry=110, fill navy? Owl body navy with white belly. Let's make body ice-blue-ish? Owl color: brown? Use stylized: body #2a3b55 (dark slate blue) with navy stroke; belly cream/ice-white scalloped pattern.

Let me define:
Body: ellipse (256,255) rx=92 ry=108, fill #31435f? Hmm dark slate might look nice with ice blue wings. Alternatively make owl gold/amber. Owl as "gold owl" fits "Eulers" (math theme maybe golden ratio — nice touch with "Eulers"). Let's do warm amber/gold owl: body #e8a94b? Could be cute. Wings darker amber. Belly cream with arcs. Eyes white with navy irises? Eyes gold rings.

Better: body fill #d9934e? Let me pick palette:
- Navy dark: #1d2b45
- Ice blue: #8fd8ff
- Gold: #f4b942
- Cream: #fdf3e3
- Beak orange: #ff8c42

Owl:
- Tufts: fill gold, stroke navy.
- Body ellipse: fill #8a5a2b? brown... "Eule" classic brown owl: body #7a4a2b with navy stroke, belly cream.
Maybe keep it modern geometric: body = charcoal #22314e, belly ice blue, eyes gold. That's a "ice hockey" cool palette (navy/ice/gold). Owl = navy body with gold face disks and ice-blue belly — sleek.

Design:
- Tufts: two triangles, fill #22314e, stroke #15203a? Use stroke #101a2e.
- Body: ellipse fill #22314e stroke #101a2e width 5.
- Face disk: large cream/ice-white shape? Owl belly: path of shield-like area: ellipse cx=256 cy=295 rx=58 ry=68 fill #eaf6ff stroke? Then scallop feather arcs: three rows of small arcs in #9fd3f2.
- Face: two big eye circles: cx=216 & cx=296, cy=205, r=34, fill #fdf3e3? Actually classic owl face: heart-shaped disk. Simplify: two white eye rings (stroke navy, fill white), pupils gold? Eyes: outer circle r=30 fill gold (#f4b942) stroke navy; inner circle r=15 fill #101a2e; tiny white highlight circle r=4 offset.
- Beak between/below eyes: path M 256 235 L 242 260 L 256 282 L 270 260 Z? A downward triangle: M 246 244 L 266 244 L 256 272 Z fill #ff8c42 stroke navy.
- Eyebrow ridges: two angled lines above eyes to give expression: path M 190 168 L 236 150 stroke navy width 8 round; mirrored.
- Wings: two side shapes: left wing path M 176 250 q -18 60 8 92 q 36 6 46 -12 q -8 -44 -34 -80 Z fill #1a2740 stroke navy; mirrored right.
- Feet: three small talons each side at bottom: at y ~ 360: lines/triangles fill gold.
- Belly arcs: rows of arc paths stroke #9fd3f2.

Text:
- Team name: "OWAYO EULERS" — could split "OWAYO" on top banner and "EULERS" bottom? Simpler: big text "OWAYO EULERS" across bottom, font-family="Georgia, 'Times New Roman', serif" or a bold sans "Arial Black". Use sans: font-family="Arial, Helvetica, sans-serif", font-weight 800, letter-spacing 4, fill navy #1d2b45, stroke? none. Add small gold star/diamond separators.

Layout vertical: ring centered ~ y=235; sticks from y=85 to y=430; owl ~180–370; feet ~370; text starts y=505 ("OWAYO EULERS" maybe centered at y=510, size 40). Add small hockey stick icons? Already have. Maybe two crossed mini sticks behind text? No.

Also add small stars/sparkles: a few 4-point sparkles in ice blue around.

Text width: "OWAYO EULERS" at font-size 42 with letter-spacing 3 ≈ length 12 chars * ~28px ≈ 340px — fits 512 width with margins. Good. Put text at y=540, maybe with small gold underline flourish. Add subtitle? Not needed.

Also add thin gold line above text with diamond? Let's add: line from x=136 to x=376 at y=470 with diamond at center? Or "EST." no. Keep: small crossed sticks? already.

Maybe put name inside ring top? Could do "OWAYO" on curved path? Text on path: define path id arc above owl? Could be classy: text on arc "OWAYO" over top of ring. Hmm, effort. Straight text below is fine and clear.

Add subtle ice rink line? no.

Let me also add two small skates? Not requested; keep owl + sticks.

Write the SVG with groups and comments. Ensure valid.

Detailed coordinates:

Ring: circle cx 256 cy 240 r 188 stroke #f4b942 sw 5 fill none. Inner ring circle r 176 stroke #8fd8ff sw 2 opacity 0.6? Fine.

Sticks (behind ring? over ring? typically inside emblem; draw sticks first, then ring on top? Ring over sticks crops—actually sticks inside ring: stick from y=95 to y=390 within ring radius 188 (ring spans y 52..428). Diagonal inside.

Left stick shaft: line (176,92) → (296,402). Stroke navy 18 then gradient? just color #d6e9f7. Blades at bottom hook outward: left stick blade from (296,402) curving to (348,412)? Blade direction: blade extends horizontally at bottom. For left stick, blade extends to the right (player side) — crossed sticks with blades both pointing outward or inward? Classic: blades point outward. Left stick blade hooks to the left? If shaft goes from top-left down to bottom-right, blade at bottom-right hooking left (back toward center) or right? Hockey stick blade is perpendicular to shaft; visually the hook extends roughly horizontally. I'll do left stick: shaft from (170,95) to (292,395); blade: path "M 292 395 Q 292 425 322 425 L 348 425" — hook curving right then horizontal. Right stick mirrored: shaft (342,95) → (220,395); blade "M 220 395 Q 220 425 190 425 L 164 425".

Stroke for blade: navy 16 then ice 8. Round caps.

But owl covers the middle intersection. Sticks drawn first, owl over them, then ring on top? Ring at r=188 could overlap shafts near top (shafts start at y=95 near ring top edge y=52..? Ring top at y=52? r=188, cy=240 → top at y=52, bottom at y=428). Shafts from (170,95) start inside ring, fine. Bottom of blades y=425 near bottom of ring (428). Owl belly covers center. Good; draw order: ring outer? If ring drawn after sticks, it covers shaft ends — draw ring first, then sticks, then owl, then text. Stick ends at y=95: distance from center (256,240): dx=86, dy=145 → dist ≈ 168.6 < 188, inside ring. Good.

Owl details:

Tufts: left: path "M 199 138 L 187 78 L 243 118 Z" fill #22314e stroke #0f1830 stroke-width 5 stroke-linejoin round. Right: "M 313 138 L 325 78 L 269 118 Z".

Head/body: ellipse cx=256 cy=252 rx=94 ry=112 fill #22314e stroke #0f1830 sw 6.

Belly: ellipse cx=256 cy=300 rx=60 ry=70 fill #eaf6ff stroke #0f1830 sw 5? Might look like ice. Add scallop arcs inside belly: three rows:
 row y=270: arcs at x 226,256,286: path "M 216 268 q 10 12 20 0" etc. Stroke #8fd8ff sw 5 fill none linecap round.
 row y=300: x 231,256,281: "M 221 298 q 10 12 20 0" ...
 row y=330: x 240,256,272: "M 230 328 q 10 12 20 0"...
Simplify: for each row, a sequence of three arcs.

Wings: left wing path: "M 172 246 C 148 268 142 316 156 350 C 168 366 190 366 200 352 C 192 320 190 280 172 246 Z" fill #1b2a45 stroke #0f1830 sw 5. Right mirrored: "M 340 246 C 364 268 370 316 356 350 C 344 366 322 366 312 352 C 320 320 322 280 340 246 Z".

Eyes: left eye group: circle cx=212 cy=196 r=34 fill #fdf3e3 stroke #0f1830 sw 6; pupil circle cx=212 cy=198 r=16 fill #f4b942 stroke #0f1830 sw 4? Then inner dark: circle r=7 fill #101a2e; highlight circle cx=208 cy=193 r=4 fill #fff. Right eye mirrored at cx=300.

Face disk? Add small ice-blue brow arcs: left path "M 178 158 L 238 142" stroke #f4b942 sw 9 linecap round? Might look like unibrow; use angled "brows": left "M 180 162 L 234 148", right "M 332 162 L 278 148", stroke gold.

Beak: path "M 244 224 L 268 224 L 256 252 Z" fill #ff8c42 stroke #0f1830 sw 5 join round.

Feet: at bottom of body around y=360 (body bottom at 252+112=364). Feet gripping: left foot at x=226: three toe lines: path "M 218 356 l -10 16 M 226 358 l 0 18 M 234 356 l 10 16" stroke #f4b942 sw 6 linecap round. Right foot at x=286: "M 278 356 l -10 16 M 286 358 l 0 18 M 294 356 l 10 16".

Add chest highlight? enough.

Sparkles: 4-point star path at (120,120) small and (392,140), fill #8fd8ff: path "M 120 104 L 124 118 L 138 122 L 124 126 L 120 140 L 116 126 L 102 122 L 116 118 Z". And another smaller at (400,360)? Place two.

Text block:
- small text "EST. 2025"? skip. 
- "OWAYO" big? Team name "Owayo Eulers": maybe "OWAYO" size 46 bold letter-spacing 6 at y=470; then "EULERS" size 30 letter-spacing 12 at y=512? Two lines look like crest. Hmm, y positions: canvas 640. Ring bottom at 428. Text: line1 y=492 "OWAYO" font-size 44; line2 y=534 "EULERS" font-size 30 letter-spacing 10 fill gold? Use navy for OWAYO, gold #d99a26 for EULERS? Gold text on transparent may be light on white — use darker gold #c8862a. Or navy both with gold separator diamonds.

Separator between lines: small diamond at (256, 512)? Let's do:
- line1 "OWAYO" y=498 (font 46, weight 800, letter-spacing 8, fill #1d2b45).
- line2 "EULERS" y=540 (font 26, letter-spacing 12, fill #d9932e? use #b8741f?). Hmm gold #f4b942 too light; use #c07a1e? "amber-700" ~ #b45309. Use #c98a2b... I'll use #d97706 (amber-600) — visible.
- small diamonds flanking "EULERS"? Add tiny gold diamonds at x=120 and x=392, y=535.

Maybe combine single line: "OWAYO EULERS" y=520 size 40. Single line simpler, but two-line looks like a crest. Do two-line.

Add underline flourish: line x 156–356 at y=562 with center diamond, stroke gold. Diamond: path "M 256 554 L 266 562 L 256 570 L 246 562 Z" fill gold.

Check total height: canvas 640, bottom content y=570, ok.

Also maybe small hockey puck? skip.

Font: font-family="'Trebuchet MS', Arial, sans-serif" weight 800.

Ensure letter-spacing renders; fine.

Text anchors: text-anchor="middle" x=256.

Letter-spacing shifts center slightly (spacing after last char) — acceptable.

Now also alt/title for accessibility: <title>Owayo Eulers</title>.

Let me double check owl body vs eyes: eyes at cy=196, body ellipse cy=252 ry=112 → top at 140. Eyes r=34 → spans 162–230, inside body, nice. Tufts at y 78–138 behind body? Draw tufts before body? Tufts at top of head: draw tufts first then body ellipse covers tuft bottoms; tuft tips stick above. Tuft path y from 78 to 138, body top at 140 → tufts mostly hidden! Body top = 252-112 = 140. Tuft triangle spans y 78–138, fully above 140, so fine but disconnected from head? Tuft base at y=138 near body top 140 — touches. Good, but base width 44 (199→243) vs body curvature — visually ok with stroke.

Draw order: tufts, body, belly, scallops, wings, eyes, beak, brows, feet, sparkles.

Belly ellipse cy=300 ry=70 → spans 230–370, body bottom 364 → belly slightly exceeds body bottom at 370 → over stroke? belly rx 60; body bottom at x=256 only. Belly bottom 370 > body 364, minor overflow. Reduce belly ry=64 → bottom 364. Good: cy=298 ry=64 → 234–362.

Scallops rows within 234–362: rows at y=262, 292, 322. Arcs: row1 (y=262): x centers 236,256,276? width: arcs "M x-10 y q 10 14 20 0". Centers 236, 256, 276: paths M 226 262 q 10 14 20 0; M 246 262 q 10 14 20 0; M 266 262 q 10 14 20 0. Row2 y=292: centers 231,256,281? x range within rx 60 → at y=292 (62 below cy? belly cy=298, dx max = 60*sqrt(1-((292-298)/64)^2)=~60). centers 236,256,276 fine: M 226 292..., etc. Row3 y=322: centers 241,256,271: M 231 322 q 10 14 20 0; M 246 322...; M 261 322... 

Stroke #7ec8f2, sw 5, fill none, linecap round.

Wings drawn after belly? Wings at sides overlapping body edge: draw wings after body/belly, before eyes? Wings span y 246–366 on sides, x 142–200 and 312–370. Belly rx 60 → spans 196–316, so wings overlap belly slightly at inner edge — fine, draw wings after belly to cover belly's side edges? Wings inner x=200 left, belly spans to 196 — tiny overlap; draw wings last? Then wings cover scallop edges. Draw wings before belly? Wings then belly covers wing inner edges — looks layered under belly... Wings should be on top of body but under belly? Simplest: wings after body, then belly over wing inner edges. Order: tufts, body, wings, belly, scallops, eyes, brows, beak, feet.

Wing left path: start at upper-left of body (172,246) curve out and down to (156,350) then in to (200,352), close up along inner edge: "M 172 246 C 150 270 144 312 156 346 C 166 364 188 364 199 350 C 191 316 188 280 172 246 Z". Fill #1b2a45.

Eyes: add subtle face disk? skip.

Feet at y 356–376: below body bottom 364 slightly outside — draw after, toxelles sticking below. Body stroke bottom at 364; feet lines from y=358. Fine.

Sparkles: left-top at (128,118): star path; right-top at (386,132): smaller. Also small dot at (108,238)? Keep 2 sparkles + maybe tiny gold dot.

Ring draw: after sticks? Ring stroke width 5, fill none; draw ring after sticks so it stays crisp over shaft ends (shafts may cross ring? shafts are inside). Draw ring first, then sticks — either fine. I'll draw sticks, then ring (crisp edge), then owl.

Also inner thin ring r=178 stroke #8fd8ff sw 2 opacity .5? Might clash with sticks; skip inner ring, keep single gold ring. Maybe add small gold tick marks? skip.

Blade direction check: left stick shaft from (170,95) to (292,395): mostly vertical, slight diagonal. Blade at (292,395) hooking right: "M 292 395 Q 292 424 318 424 L 346 424". Right stick: shaft (342,95)→(220,395); blade "M 220 395 Q 220 424 194 424 L 166 424". Blades point outward (left stick blade to the right? left stick is left-leaning shaft, blade curving right/toward center — that's like typical crossed sticks with blades pointing outward... hmm). Classic logo: sticks crossed like X, blades at bottom pointing outward (left stick blade points left). For left stick (shaft from top-left to bottom-center-right), outward would be to the... blade perpendicular to shaft direction. Shaft direction vector: (122,300) → angle ~67.7° from horizontal. Blade perpendicular: direction (300,-122)/norm → pointing right-up, or (-300,122) pointing left-down. Visually hockey blade is horizontal-ish at bottom. Simplest believable: blade horizontal extending outward: left stick blade extends to the LEFT from bottom (166,424 to 292?) no...

Let's make blades both pointing downward-outward hooks: For left stick (top-left → bottom-right), the shaft's bottom end is at right side of its lower half; a hook curving left under (back toward center) is typical when sticks cross like X with blades at bottom pointing away? Actually in real crossed hockey sticks: left stick held with blade on ground pointing left; the shaft rises to the right. So left stick: blade at bottom-left, shaft rising to the right. Right stick: blade at bottom-right, shaft rising to the left. They cross at center X.

Redo: Left stick: blade at bottom-left around (170–235, 400), shaft rising from (215,395) up to (330,92)? That crosses right stick. Hmm X-crossing: Left-top shaft descends to right-bottom? In a classic "crossed sticks" X: left stick's top-left → bottom-right; right stick's top-right → bottom-left. Blades at bottom: left stick blade at bottom-right region hooking to the right? Real-world crossed hockey sticks: yes, they cross, blades both near the bottom pointing outward-ish.

Let's just do blades hooking outward: left stick (from top-left (172,95) to (290,392)) blade hooks to the RIGHT at bottom: "M 290 392 Q 292 422 318 422 L 344 422". Right stick (top-right (340,95) to (222,392)) blade hooks LEFT: "M 222 392 Q 220 422 194 422 L 168 422". Blades point outward (left stick blade right?? no, left stick blade points right toward center... wait left stick bottom end x=290 is right of center; hook to the right = pointing away from center-ish? center is 256; 290 > 256, hooking further right = outward. Right stick bottom end x=222 (left of center), hooking left = outward. Yes! Good.

But blades under owl feet (feet at y~360-376, x 226/286): blades at y=392-422 below feet — visible. Good.

Text positions: ring bottom 428; "OWAYO" y=494; "EULERS" y=536; flourish y=560. Total 640 canvas → bottom margin 66, ok. Maybe center everything better: shift text up? Move line1 y=486, line2 y=526, diamonds y=523? Let's finalize:
- line1 "OWAYO": y=492, font-size 44, letter-spacing 10, fill #1d2b45, weight 800.
- flourish: line? skip flourish; diamond row: small diamonds at x=168 and x=344, y=526 (left/right of EULERS). "EULERS": y=534, font-size 26, letter-spacing 14, fill #d97706? Hmm maybe navy for consistency and gold for accents. EULERS fill #b45309 (amber-700). diamonds gold #f4b942 at (150,524) and (362,524): path "M 150 516 L 158 524 L 150 532 L 142 524 Z" size 8.
- bottom flourish line with center diamond: y=566: line from 196 to 316 stroke gold sw 3; diamond at center 256,566. 

Text width check "OWAYO" 5 chars, font-size 44 bold spaced 10: approx 5*30 + 4*10 = 170 — centered fine. "EULERS" 6 chars size 26 spacing 14: 6*17+5*14 = 172 fine.

Add subtle top arc text? skip.

Also maybe include "ICE HOCKEY CLUB"? Not needed.

Now write final code carefully with all numbers. Also add <defs>? Not needed.

One more: strokes join round for crisp. Use stroke-linejoin="round" on owl shapes via group attribute.

Let me write it.

viewBox: "0 0 512 620"? Use 640 with bottom flourish at 566, margin 74 — slightly bottom heavy? Fine, or 600. Use 600: bottom margin 34. Actually ring top at 52; top margin 52. Symmetry: total 600, bottom content 570 → margin 30. Fine. But wait ring bottom 428, text to 566. top margin 52 vs bottom 34 — ok. Let's use viewBox "0 0 512 600".

Hmm check flourish line y=562 and diamonds; set flourish y=560; bottom margin 40. Good.

Final coordinates set. Write the SVG.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 600" role="img" aria-label="Owayo Eulers Logo">
  <title>Owayo Eulers</title>

  <!-- Schläger (gekreuzt) -->
  <g stroke-linecap="round" fill="none">
    <!-- linker Schläger -->
    <path d="M 172 95 L 290 392" stroke="#101a2e" stroke-width="19"/>
    <path d="M 172 95 L 290 392" stroke="#d9ecfa" stroke-width="11"/>
    <path d="M 290 392 Q 292 422 318 422 L 346 422" stroke="#101a2e" stroke-width="17"/>
    <path d="M 290 392 Q 292 422 318 422 L 346 422" stroke="#d9ecfa" stroke-width="9"/>
    <!-- rechter Schläger -->
    <path d="M 340 95 L 222 392" stroke="#101a2e" stroke-width="19"/>
    <path d="M 340 95 L 222 392" stroke="#d9ecfa" stroke-width="11"/>
    <path d="M 222 392 Q 220 422 194 422 L 166 422" stroke="#101a2e" stroke-width="17"/>
    <path d="M 222 392 Q 220 422 194 422 L 166 422" stroke="#d9ecfa" stroke-width="9"/>
  </g>

  <!-- goldener Ring -->
  <circle cx="256" cy="240" r="188" fill="none" stroke="#f4b942" stroke-width="6"/>

  <!-- funkelnde Sterne -->
  <path d="M 128 100 L 132 116 L 148 120 L 132 124 L 128 140 L 124 124 L 108 120 L 124 116 Z" fill="#8fd8ff" stroke="#101a2e" stroke-width="3" stroke-linejoin="round"/>
  <path d="M 388 112 L 391 122 L 401 125 L 391 128 L 388 138 L 385 128 L 375 125 L 385 122 Z" fill="#8fd8ff" stroke="#101a2e" stroke-width="2.5" stroke-linejoin="round"/>

  <!-- Eule -->
  <g stroke-linejoin="round">
    <!-- Ohren-Spitzen -->
    <path d="M 199 140 L 187 76 L 245 118 Z" fill="#22314e" stroke="#101a2e" stroke-width="5"/>
    <path d="M 313 140 L 325 76 L 267 118 Z" fill="#22314e" stroke="#101a2e" stroke-width="5"/>

    <!-- Körper -->
    <ellipse cx="256" cy="252" rx="94" ry="112" fill="#22314e" stroke="#101a2e" stroke-width="6"/>

    <!-- Flügel -->
    <path d="M 172 246 C 150 270 144 312 156 346 C 166 364 188 364 199 350 C 191 316 188 280 172 246 Z" fill="#1b2a45" stroke="#101a2e" stroke-width="5"/>
    <path d="M 340 246 C 362 270 368 312 356 346 C 346 364 324 364 313 350 C 321 316 324 280 340 246 Z" fill="#1b2a45" stroke="#101a2e" stroke-width="5"/>

    <!-- Bauch -->
    <ellipse cx="256" cy="298" rx="60" ry="64" fill="#eaf6ff" stroke="#101a2e" stroke-width="5"/>
    <g fill="none" stroke="#7ec8f2" stroke-width="5" stroke-linecap="round">
      <path d="M 226 262 q 10 14 20 0"/>
      <path d="M 246 262 q 10 14 20 0"/>
      <path d="M 266 262 q 10 14 20 0"/>
      <path d="M 226 292 q 10 14 20 0"/>
      <path d="M 246 292 q 10 14 20 0"/>
      <path d="M 266 292 q 10 14 20 0"/>
      <path d="M 231 322 q 10 14 20 0"/>
      <path d="M 251 322 q 10 14 20 0"/>
    </g>

    <!-- Augenbrauen -->
    <path d="M 178 162 L 234 148" stroke="#f4b942" stroke-width="9" stroke-linecap="round" fill="none"/>
    <path d="M 334 162 L 278 148" stroke="#f4b942" stroke-width="9" stroke-linecap="round" fill="none"/>

    <!-- Augen -->
    <circle cx="212" cy="196" r="34" fill="#fdf3e3" stroke="#101a2e" stroke-width="6"/>
    <circle cx="300" cy="196" r="34" fill="#fdf3e3" stroke="#101a2e" stroke-width="6"/>
    <circle cx="212" cy="198" r="16" fill="#f4b942" stroke="#101a2e" stroke-width="4"/>
    <circle cx="300" cy="198" r="16" fill="#f4b942" stroke="#101a2e" stroke-width="4"/>
    <circle cx="212" cy="198" r="7" fill="#101a2e"/>
    <circle cx="300" cy="198" r="7" fill="#101a2e"/>
    <circle cx="208" cy="193" r="4" fill="#ffffff"/>
    <circle cx="296" cy="193" r="4" fill="#ffffff"/>

    <!-- Schnabel -->
    <path d="M 243 224 L 269 224 L 256 254 Z" fill="#ff8c42" stroke="#101a2e" stroke-width="5"/>

    <!-- Füße -->
    <g stroke="#f4b942" stroke-width="6" stroke-linecap="round" fill="none">
      <path d="M 218 356 L 208 374"/>
      <path d="M 227 358 L 227 378"/>
      <path d="M 236 356 L 246 374"/>
      <path d="M 276 356 L 266 374"/>
      <path d="M 285 358 L 285 378"/>
      <path d="M 294 356 L 304 374"/>
    </g>
  </g>

  <!-- Schriftzug -->
  <text x="256" y="492" text-anchor="middle" font-family="'Trebuchet MS', Arial, sans-serif" font-weight="800" font-size="44" letter-spacing="10" fill="#1d2b45">OWAYO</text>
  <text x="256" y="534" text-anchor="middle" font-family="'Trebuchet MS', Arial, sans-serif" font-weight="700" font-size="26" letter-spacing="14" fill="#b45309">EULERS</text>

  <!-- verzierende Details -->
  <path d="M 148 518 L 157 527 L 148 536 L 139 527 Z" fill="#f4b942" stroke="#101a2e" stroke-width="2"/>
  <path d="M 364 518 L 373 527 L 364 536 L 355 527 Z" fill="#f4b942" stroke="#101a2e" stroke-width="2"/>
  <line x1="196" y1="562" x2="316" y2="562" stroke="#f4b942" stroke-width="3" stroke-linecap="round"/>
  <path d="M 256 552 L 266 562 L 256 572 L 246 562 Z" fill="#f4b942" stroke="#101a2e" stroke-width="2" stroke-linejoin="round"/>
</svg>
```
