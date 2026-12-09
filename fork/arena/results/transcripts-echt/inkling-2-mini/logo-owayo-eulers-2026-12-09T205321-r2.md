# inkling-2-mini - logo-owayo-eulers (2026-12-09T20:53:21)

## Antwort (17769 Tokens, 144.187 s, Ende: stop)

### Denkphase

The user wants a logo for an ice hockey team. The logo should contain an owl and ice hockey sticks. Team name "Owayo Eulers". Background should be single-colored, preferably no background at all.

I need to create an SVG document. Let me design an owl with ice hockey sticks crossed behind/under it.

Let me think about the design:
- Owl: body, two big round eyes, ear tufts, wings, beak, feet
- Two crossed hockey sticks behind the owl
- Team name "OWAYO EULERS" text below or around the owl
- Color scheme: maybe dark navy/teal with orange accents (like a sports team)

The user wants the background to be single-colored or no background. So I'll make the SVG without a background rect, or with a single colored circle maybe. They said "am besten besitzt das Logo gar keinen Hintergrund" - preferably no background at all. So no background rect.

Let me design:

- viewBox="0 0 400 520" perhaps
- Two crossed hockey sticks: each stick is a long shaft with a blade at the bottom. Rotated around center.
- Owl in center: body shape, eyes, beak, wings, tufts.
- Text "OWAYO EULERS" at bottom.

Let me plan coordinates. SVG 400 wide, 520 tall.

Crossed sticks: 
- Stick 1: from top-left area down to bottom-right. Shaft line from (80, 60) to (300, 380)? Actually hockey sticks cross behind the owl. Let's create a group for a stick: a shaft (rounded rect) and a blade (curved path) at bottom.

Simpler: draw each stick as a path: a thick line for shaft plus a blade. Use transform rotate.

Stick design (vertical, centered at origin): shaft from y=-180 to y=+120, blade at bottom curving from (0,120) to (45,150) or so. Then rotate ±35 degrees around center (200, 230).

Owl design at center (200, 230):
- Ear tufts: two triangles at top of head
- Head/body: ellipse or rounded shape
- Eyes: two big circles with pupils
- Beaker: small triangle
- Wings: two curved shapes on sides
- Chest feathers: scalloped lines
- Feet: small at bottom

Colors: Let me use a bold sports palette: dark navy (#0E2A47), ice blue (#7FD1E8 or #6EC6E8), orange (#F58220), cream (#FFE8C2), white.

Let me draft the owl:

Body: path or ellipse. Ellipse cx=200 cy=240 rx=75 ry=90.
Tufts: path triangles at (140,150) and (260,150).
Eyes: circles at (172, 210) and (228, 210), r=22, white fill, pupil r=9 dark, small highlight.
Beak: small triangle at (200, 235).
Wings: ellipses rotated on sides: left wing ellipse cx=140 cy=255 rx=18 ry=48 rotate(15), right mirrored.
Chest feathers: scallops: series of small arcs. Maybe 3 rows of scallop arcs.
Feet: small shapes at bottom (180, 335) and (220, 335) - orange triangles/lines.

Hockey sticks behind: group with two sticks rotated.

Stick path: shaft is a rounded rectangle: x from -7 to 7, y from -190 to 110, rx=7. Blade: path M -7 110 L 7 110 L 7 128 Q 7 140 -? Actually hockey blade: shaft goes down then bends horizontally. Path: M -6 -190 L -6 105 Q -6 125 8 128 L 42 132 Q 52 134 52 126 L 52 118 ... hmm, simpler: blade as a rounded rect rotated slightly: from (-6, 105) extending horizontally to the right 40px with height 12.

Let me do: shaft: rect x=-6 y=-185 width=12 height=295 rx=6. Blade: path "M -6 100 L -6 120 Q -6 134 8 134 L 44 134 Q 54 134 54 124 L 54 118 Q 54 110 46 110 L 6 110 Z" — something like a horizontal blade. Actually simpler: rect x=-6 y=108 width=58 height=14 rx=7, so blade horizontal extending right from bottom of shaft. With shaft at x=-6..6, blade from x=-6 to 52. That reads as a stick.

Then rotate each stick group around (200, 230) by +32° and -32°.

Colors: sticks orange (#F58220) with navy blade? Or ice blue shaft with orange blade. Let's make shaft navy with white tape stripes? Keep simple: shaft #F58220 (orange), blade dark navy.

Text: "OWAYO EULERS" at bottom, y= around 470. Font: bold sans-serif. Use font-family="Arial Black, Arial, sans-serif" font-weight="900". Letter spacing. Two lines maybe: "OWAYO" and "EULERS"? Team name "Owayo Eulers" — could do one line "OWAYO EULERS" with font-size 34. Width 400, text length: "OWAYO EULERS" is 12 characters; at font-size 30 with letter-spacing 2, roughly 12*20 = 240px, fits.

Add a small banner/ribbon? Maybe a hockey puck? Could add a small puck at bottom with text. Keep it clean.

Maybe add a subtle circular outline around the emblem (like a sports logo badge) without filled background — a stroke circle or two arcs. The user said background single-colored or no background. A ring stroke is fine (not a background fill). I'll add double ring? Actually hockey sticks stick out beyond a ring... I could keep sticks inside a ring. Alternatively no ring, sticks extend diagonally. That looks dynamic. I'll skip the ring or add thin ring. Let's add a thin dashed ring? Hmm. Keep it clean: no ring, just owl + sticks + wordmark + maybe small star separators.

Let me also add "EST. 2025"? Not requested; skip or add subtle. Keep minimal.

Let me write the SVG carefully.

Structure:
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 560">
  <defs> maybe gradients? Flat design is modern; use flat colors with slight stroke. I'll use flat fills with darker stroke outlines (stroke-width 4, stroke #0E2A47) for cartoon style.

Actually a nice approach: flat cartoon with dark outline (stroke) gives a sticker look. Let's do that.

Palette:
- Navy: #12284B (dark)
- Teal/Ice: #57C7E3 or #6FD3E7
- Orange: #F5832A
- Cream: #FFE3B3 / #FFD98A
- White: #FFFFFF

Background: none. But maybe include a white sticker-like outline around the whole emblem? Too complex. Skip.

Design layout (viewBox 0 0 400 560):
- Sticks cross centered at (200, 235). Shaft length: from y=-185 to y=+120 in local coords; rotated ±33°.
- Owl occupies center.
- Wordmark at y=480ish: "OWAYO EULERS".
- Small hockey puck or star at top? Maybe small star at top center (200, 30). Or two small stars flanking wordmark.

Let me define stick local group centered at (0,0) where owl center is:

<g transform="translate(200 225) rotate(33)">
  <rect x="-7" y="-190" width="14" height="300" rx="7" fill="#F5832A" stroke="#12284B" stroke-width="4"/>
  <path d="..." blade fill="#12284B"/>
</g>

Blade: from shaft bottom (y=110 area) horizontal extension. Local: shaft bottom y=110. Blade: path M -7 96 L -7 118 Q -7 132 7 132 L 46 132 Q 58 132 58 122 L 58 112 Q 58 100 46 100 L 7 100 Z — that gives a horizontal bar at bottom extending right from x=-7 to 58. Hmm with stroke. Simpler: rect x="-7" y="98" width="70" height="16" rx="8" fill="#12284B" stroke="#12284B". That reads as a blade. Then the shaft overlaps. Order: draw blade first, then shaft on top.

Actually draw blade behind shaft: blade rect from x=-7 to x=63 (width 70), shaft rect from -7 to 7 over it, both stroked. The blade will peek to the right. 

Stick 1 rotated +33°, stick 2 rotated -33°; for stick 2 the blade should extend to the other side? If mirrored rotation only, blades will both extend in a diagonal direction—rotating -33° makes the blade point down-left side. That's fine, looks like crossed sticks. To be symmetric, maybe blade for stick 2 should be horizontally mirrored. With rotate(-33), the blade extends along local +x direction which after rotation -33° points to the right-down in rotated frame... Let me think: rotation by θ maps +x axis to (cosθ, sinθ). For +33°, +x maps to down-right. Blade extends down-right. For -33°, +x maps to down-right too? cos(-33)=cos33>0, sin(-33)=-sin33<0 → +x maps to up-right. Hmm, that would make blades both sticking to the right side, which looks like crossed sticks still (one from upper-left to lower-right, other from upper-right to lower-left) — the blades at the bottom would both point... Let's compute where shaft bottom goes: local bottom (0, 120) rotated +33°: (x', y') = (0*cos33 - 120*sin33, 0*sin33 + 120*cos33) = (-65.5, 100.5). Rotated -33°: (0*cos - 120*(-sin33)... let me redo: rotation by θ: x' = x cosθ − y sinθ; y' = x sinθ + y cosθ. θ=-33°: x' = 0*cos(-33) − 120*sin(-33) = +120*sin33 ≈ +65.5; y' = 0*sin(-33) + 120*cos(-33) ≈ 100.6. So stick1 shaft bottom at (-65, 100) relative to center, stick2 at (+65, 100). Good, V shape. Blade extends along local +x: stick1 blade direction (cos33, sin33) ≈ (0.84, 0.55): down-right from shaft bottom → pointing under owl to the right-down. Stick2 blade direction (cos(-33), sin(-33)) ≈ (0.84, -0.55): up-right from its shaft bottom → pointing right-up, away from owl. That looks asymmetric and a bit odd.

Better: for stick2, scale x by -1 or rotate the blade the other way. Use transform="translate(200 225) rotate(-33) scale(-1 1)" — then the whole stick is mirrored: shaft stays vertical (centered), blade extends local +x which now maps to mirrored... With scale(-1,1), local +x maps to world (cosθ*(-1), sinθ*(-1))... hmm getting confusing. Simpler approach: draw two sticks as explicit paths. Or: for the second stick, rotate(+33) with scale(1,-1)? No.

Alternative: make the second stick's blade point left by drawing the blade on the left (rect x="-63" width="70"). Then with rotation ±33, both blades point outward at bottom. Let's do that: stick group drawn once, used twice with <use> and different transforms; but blade side must differ. So define two stick groups, or use one definition and mirror via scale(-1,1) applied inside the rotate.

Simplest robust: write sticks manually with explicit coordinates. Let me define stick along a line.

Stick A: from top-left (95, 45) to bottom-right (295, 415)? That's a long diagonal. Blade at bottom-right end extending horizontally right. Hmm, hockey stick blade is perpendicular-ish to shaft at the bottom.

Manual approach is doable but the group+rotate approach is cleaner. Let me just define stick as its own group twice:

<g transform="translate(200 232) rotate(34)">
  [stick shape with blade to the right]
</g>
<g transform="translate(200 232) rotate(-34) scale(-1 1)">
  [same stick shape]
</g>

Let's check stick2 mapping: transform order: translate, then rotate(-34), then scale(-1,1) — transforms apply left to right in SVG (i.e., the rightmost is applied first to the geometry). Scale(-1,1) flips x about local origin (the shaft axis). Then rotate(-34) rotates. So blade originally extending local +x now extends local -x, then rotated -34°: local -x axis maps to -(cos(-34), sin(-34)) = (-0.829, +0.559) → down-left. Shaft bottom local (0, 120) maps after scale to (0,120), rotate(-34): x' = -120*sin(-34)= +120*0.559=+67; y' = 120*cos(34)=99.6 → bottom at (+67, +100) relative → world (267, 332). Blade extends down-left from that point toward lower-left. Stick1 bottom at relative (-67, +100)?? Wait stick1 rotate(+34): bottom (0,120) → x' = -120*sin34 = -67; y' = 120*cos34 = +99.5 → world (133, 331). Blade extends local +x rotated +34: (cos34, sin34) = (0.829, 0.559) → down-right from (133,331) toward (170, 357)-ish. Hmm, so both blades point inward-ish toward each other at bottom? Stick1 blade from (133,331) toward down-right (toward center-bottom). Stick2 blade from (267,331) down-left toward center-bottom. That looks like an X with blades pointing inward under the owl — plausible and neat! Actually typical crossed-sticks logo: blades at the bottom pointing outward. But inward blades look like a nice emblem. Hmm, maybe better outward: flip blades so stick1 blade extends local -x (down-left) and stick2 extends local +x after mirror... 

Alternatively use scale(-1 1) inside both rotations but keep stick1 rotate(34) and blade pointing left: then stick1 bottom at relative (-67,100), blade direction local -x rotated +34: -(cos34,sin34) = (-0.829,-0.559)? No wait, scale(-1,1) flips blade to local -x, then rotation +34 maps -x to -(cos34, sin34)=(-0.829, -0.559) → up-left. That's wrong; blade should point outward-down at bottom.

Let's think again: at bottom, I want blades pointing roughly outward horizontally: stick1 (bottom at left) blade pointing left; stick2 (bottom at right) blade pointing right.

Stick1: bottom at relative (-67, +100), meaning stick rotated +34°. Shaft direction: top at relative (67, -100)... shaft runs from upper-right to lower-left. Blade at bottom should point left: direction (-1, small +). Local +x after rotate(+34) is (0.829, 0.559) down-right. So blade should be on local -x side for stick1: local -x direction after rotate is (-0.829, -0.559) → up-left. Hmm that's up-left, not left-down. A blade pointing up-left along the shaft-ish... A hockey blade is roughly perpendicular to the shaft. Shaft direction angle: shaft runs along local y-axis; after rotate(34), local +y maps to (-sin34, cos34) = (-0.559, 0.829): down-left. Perpendicular directions: local +x = (0.829, 0.559) down-right, or local -x = (-0.829, -0.559) up-left. Blade perpendicular will extend either down-right or up-left from the shaft bottom. Down-right from stick1's bottom (at left) = pointing toward center — inward. Up-left = pointing outward... but up-left is along "above" the blade junction.

Hmm, actually a real crossed-stick logo: sticks crossed, blades both at bottom. Typical design: stick1 goes from top-left to bottom-right with blade at bottom-right pointing right; stick2 from top-right to bottom-left with blade at bottom-left pointing left. So stick1's bottom is the RIGHT side. That means stick1's rotation has bottom at +x side: bottom (0,120) → (+67, +100) requires x' = -120 sinθ = +67 → sinθ = -0.557 → θ ≈ -34°. So stick1: rotate(-34), blade on local +x side (extends (0.829, -0.559): up-right — hmm, that's up-right, not right-down).

Wait, I need to reconsider: the blade should be roughly perpendicular to shaft. With θ=-34, shaft direction local +y maps to (sin(-34)?? Let me redo carefully.

Rotation by θ: point (x,y) → (x cosθ − y sinθ, x sinθ + y cosθ).
θ = -34: cos = 0.829, sin = -0.559.
Local +y (0,1) → (0*0.829 − 1*(−0.559), 0*(−0.559) + 1*0.829) = (0.559, 0.829): down-right. So shaft runs down-right; shaft bottom (0, 120) → (0.559*120, 0.829*120) = (67, 99.5). Good, bottom at right. Local +x (1,0) → (0.829, -0.559): up-right. So a blade extending local +x points up-right from bottom — that's wrong; I want it pointing right-ish/down-ish... Actually a hockey blade is almost perpendicular: perpendicular to shaft is ±local x. Shaft down-right direction angle = atan2(0.829, 0.559) ≈ 56°. Perpendicular directions: 56° − 90° = -34° (up-right) or 56° + 90° = 146° (down-left). A blade pointing down-left from the bottom-right junction would extend back under the owl — inward again. A blade pointing up-right extends outward from junction. Hmm! Actually in a real hockey stick, the blade extends horizontally and the shaft is roughly perpendicular — the blade is at the END of the shaft, extending perpendicular. If shaft goes from upper-left to lower-right steeply (near vertical), the blade extends mostly horizontally, roughly perpendicular. Down-left from bottom-right junction = pointing toward center-bottom = inward. Up-right = pointing out into empty space to the right... but up-right of the junction at (267, 331) would extend to (300, 310)-ish — outward (right side, lower area). Actually that's "outward" in the sense of away from center-x? The junction at x=267 (right of center 200): extending right to x=300 is away from center. Yes! Pointing down-left would go toward center (x=267→230). Pointing up-right goes outward. OK so blade extending local +x for stick with θ=-34 works: it points outward-right. But slightly upward — the blade will look like it's angled. In reality, the blade is perpendicular to the shaft, so yes it'll be angled if shaft is steep. That's fine and looks dynamic.

Stick2: mirror: rotate(+34), scale(-1 1) → shaft down-left? Local +y (0,1) with scale(-1,1) → (0,1) (unchanged). Then rotate(34): (0,1) → (−sin34, cos34) = (−0.559, 0.829): down-left. Shaft bottom (0,120) → (−67, 99.5): bottom at left. Blade originally local +x, after scale(-1,1) → local −x = (−1,0), then rotate(34): (−cos34, −sin34) = (−0.829, −0.559): up-left. From junction at (133, 331), extends up-left → outward-left. 

So:
- Stick A: transform rotate(-34), blade to local +x. Bottom at right, blade points up-right outward.
- Stick B: transform rotate(34) scale(-1 1), blade same shape. Bottom at left, blade points up-left outward.

Wait let me double check scale usage: transform="translate(200 232) rotate(34) scale(-1 1)" — geometry is scaled first (rightmost first): point (1,0) → scale → (−1,0) → rotate(34): (−cos34, −sin34) = (−0.829, −0.559). Yes as computed. Good.

Alternatively, to have blades pointing generally outward and slightly down (more natural hockey look), I can rotate blade itself slightly. Not necessary; keep simple.

Actually, you know, maybe cleaner visual: sticks NOT crossed at this steep angle but more upright, crossing behind the owl. Angle 34° from vertical is decent (67° between the two shafts).

Let me also add small rounded "tape" stripes on shafts? Could add two white-ish bands across the shaft at top. Use small rects rotated with group. Nice detail: at local y=-160 and y=-140, a band: rect x="-7" y="-160" width="14" height="8" fill white-ish. With stroke none. Cute.

Owl design detail (flat cartoon with navy outlines):

- Ear tufts: path at top-left and right: e.g., left tuft: M 145 148 L 132 108 L 178 136 Z — triangle-ish. Right tuft mirrored: M 255 148 L 268 108 L 222 136 Z. Fill teal, stroke navy.
- Body: ellipse cx=200 cy=235 rx=78 ry=92, fill teal (#57C7E3)? Or make body cream/orange for owl. Let's do owl body in warm amber/cream (#F5B95E?) Hmm. Palette: owl body navy-ish? Let's use warm orange-brown owl to pop against navy sticks/orange blades.

Palette decision:
- Sticks: shaft orange (#F5832A), blade navy (#12284B), tape cream.
- Owl body: cream/amber #F4C87A? Or teal body. Sports vibe: navy + teal + orange. Owl in teal with cream chest, navy outlines, big white eyes, orange beak/feet — nice.
- Chest: lighter cream scalloped feathers.

Owl parts:
- Body ellipse: cx=200 cy=238 rx=76 ry=90, fill #57C7E3 (teal), stroke #12284B, sw=5.
- Tufts: fill #57C7E3 with navy stroke, positioned behind body top: draw before body.
- Inner belly/chest: ellipse cx=200 cy=265 rx=48 ry=62, fill #FFE9C4, stroke navy sw=4. Then scallop feather lines: three rows of arcs. Scallop path: e.g., row1: M 162 245 q 9 12 18 0 q 9 12 18 0 q 9 12 18 0 q 9 12 18 0 → wavy line across chest. Similarly at y=275, y=305 with increasing width. Stroke navy sw=3, fill none.
- Eyes: big circles at (172, 195) r=24 and (228, 195) r=24, fill white, stroke navy sw=4. Pupils: circles r=10 fill navy at same centers maybe slightly down. Highlight: small white circle r=3.5 at offset (+4,-4)? Pupil is dark with white dot: pupil navy r=10, highlight r=3 white at (-3,-3) relative... place highlight at (pupil cx -3, pupil cy -3).
- Eye rings: maybe add navy thick ring = the stroke.
- Beak: path M 200 215 L 190 232 L 210 232 Z → small triangle pointing down. Fill #F5832A, stroke navy sw=3, linejoin round. Or beak pointing down between eyes lower. Eyes at y=195, beak at y=215-235. Good.
- Wings: left wing: path from body side: ellipse rx=20 ry=55 at cx=132 cy=255 rotate(18) — draw before body? If wings behind body, they peek out at sides. Draw wings before body: left wing ellipse cx=131 cy=250 rx=22 ry=58 rotate(16 131 250), fill #2FA8C9 (darker teal), stroke navy sw=4. Right mirrored. Then body drawn over. Wings peek out at lower sides. 
- Feet: at bottom: two small orange shapes: e.g., left foot: three-pronged? Simple: path M 172 322 l -6 14 l 8 -6 l 6 10 l 6 -12 ... too fiddly. Simpler: rounded rects or three short lines (toes). Draw: ellipse cx=176 cy=326 rx=14 ry=8 fill #F5832A stroke navy sw=3.5; same at cx=224. Under body (draw before body? body bottom is at y=328 (238+90)). Feet at y=322 would be inside body area if drawn before body → mostly hidden. Instead draw feet after body at y≈325, they overlap body bottom — looks like feet peeking below. Or place owl body slightly higher and feet below. Body ellipse cy=230 ry=88 → bottom 318. Feet ellipses cy=322, rx=15 ry=9 → they stick out below to y=331. Good. Draw feet after body so they're visible.

- Chest scallops inside chest ellipse area, stroke navy.

- Text: "OWAYO EULERS" centered x=200, y=470, font-size=34, weight 900, letter-spacing=3, fill #12284B. Add a subtle orange highlight underline? Maybe two small stars at sides. And maybe a line: small navy hockey-puck? Let me add a small puck under text? Keep simple: text plus two small orange diamonds flanking.

Also top small detail: maybe a tiny hockey puck or star above owl? Sticks already fill the top. Leave top open.

Check overlaps: sticks rotate ±34, shaft length top at local (0,-190) → rotated ±34: position relative: x' = -(-190) sinθ? Compute for θ=-34 (stick A): (0,-190) → x' = 0*0.829 − (−190)(−0.559) = −190*0.559 = −106.2; y' = 0*(−0.559) + (−190)(0.829) = −157.5. World: (200−106, 232−157) = (94, 75). Top of sticks at y≈75, x≈94 (stick A extends top-left? wait stick A is rotate(-34): its top at x=94 (left), bottom at right x=267). Hmm earlier I said stick1 bottom right — yes consistent: top-left, bottom-right. Good.

Stick B (rotate 34, scale -1): top local (0,-190) → scale unchanged (0,-190) → rotate(34): x' = −(−190)*sin34 = +106.2; y' = (−190)*cos34 = −157.5 → world (306, 74.5): top-right. Bottom at (133, 331)? Wait earlier I computed stick2 bottom relative (−67, +99.5) → world (133, 331.5). Yes bottom-left. Blades: stick A blade extends local +x from (267, 331) direction (0.829,−0.559) — up-right → toward (290, 315)-ish. Stick B blade extends local... scale(-1,1) then rotate(34): blade local +x → (−0.829, −0.559) → down... world from (133, 331): direction (−0.829,−0.559) → toward (108, 317)-ish: up-left. OK blades outward and slightly up — fine visually (blades angled).

Hmm, blades pointing slightly upward might look a bit odd. Alternative: make blade shorter/thicker and accept. Or change rotation to 42° so blades more horizontal? At θ=-42: blade dir local +x → (cos42, −sin42) = (0.743, −0.669): still up-right steep. The blade direction angle relative to world is always "perpendicular to shaft", so as shaft steepens (near vertical), blade approaches horizontal... wait shaft near vertical → perpendicular nearly horizontal. Shaft direction local +y rotated θ: (−sinθ, cosθ)... for θ=-34: (0.559, 0.829) angle ≈ 56° from horizontal. Perpendicular ≈ −34° from horizontal. For θ=-50: shaft dir (0.766, 0.643) angle 40°; blade dir angle = 40−90 = −50°?? No: blade dir local +x rotated −50: (cos(−50), sin(−50)) = (0.643, −0.766): angle −50°, steeper. Hmm so larger rotation steepens blade? Let me think: shaft near vertical means θ near 0 (rotate(0) = shaft vertical). Blade then points horizontal (local +x rotated 0 = (1,0) horizontal). Yes! θ=0: shaft vertical (top at (0,−190) world (200,42)), blade horizontal to the right from bottom. So to get nearly horizontal blades with crossed look, use smaller rotations, e.g., ±22°: shaft dir (sin22, cos22)?? For rotate(−22): shaft dir local+y → (sin22, cos22) = (0.375, 0.927): angle ≈ 68°. Blade dir local +x rotated −22: (cos22, −sin22) = (0.927, −0.375): angle −22°: moderately horizontal. Good. Stick extents: top at relative (−(−190)(−sin22)?? recompute: top (0,−190), rotate(−22): x' = 0*0.927 − (−190)(−0.375) = −71.3; y' = 0 + (−190)(0.927) = −176. World top: (129, 56). Bottom (0,120): x' = 120*0.375 = 45; y' = 120*0.927 = 111.2 → world (245, 343). Shaft length: from (129,56) to (245,343): fine.

Hmm, but with only 22° the cross is subtle. 30° is a nice middle: top (0,−190) rotate(−30): x' = −190*... x' = −(−190)(−0.5) = −95; y' = (−190)(0.866) = −164.5 → world (105, 67.5). Bottom: x' = 120*0.5=60, y' = 120*0.866 = 103.9 → world (260, 336). Blade dir angle = −30°: moderately horizontal, slightly up. Acceptable — hockey blades in logos often drawn at angle.

Actually, you know what, let me reconsider the classic look: crossed sticks with blades at the BOTTOM pointing outward horizontally, shafts crossing in the middle. If I rotate shaft so blade is horizontal: rotate θ means blade dir angle = θ (local +x rotated θ → (cosθ, sinθ)). Blade horizontal requires θ=0 → shaft vertical → no crossing. So blades are always at angle θ. Fine—accept or draw blades as explicit horizontal shapes at shaft bottoms. Actually I can draw the blade as a separate element: compute junction point and draw an axis-aligned rounded rect blade at that point. That's more work but the result looks more like a real hockey logo (blades horizontal).

Let me just compute coordinates manually for θ=±30°:

Stick A: rotate(−30). Local (0, y). World = (200 + y*sin30?? Let's use formula x' = x cosθ − y sinθ; y' = x sinθ + y cosθ, θ=−30°: cos=0.866, sin=−0.5. (0, y) → x' = −y*(−0.5) = 0.5y; y' = 0.866y. So point (0,y) local → world (200 + 0.5y, 232 + 0.866y).

Top of shaft (0, −190): (105, 232 − 164.5) = (105, 67.5).
Bottom of shaft (0, 118): (200+59, 232+102) = (259, 334).
Blade: axis-aligned rounded rect starting at junction (259, 334) extending right: rect x=259−7? Blade should extend perpendicular-ish to shaft visually — but axis-aligned horizontal looks crisp: rect x from 259 (shaft center-ish) to 259+46 → x=259..305? With height 14, centered on y=334: y=327..341. Actually blade usually starts slightly before the shaft center and extends one direction. Rect x=252 y=326 width=56 height=16 rx=8 → extends from x=252 to 308, centered y=334. The shaft (as a thick line) passes through it diagonally — fine, draw blade first then shaft? If shaft drawn after blade, shaft's rounded end covers blade start. Draw blade first, then shaft rect on top, but shaft is rotated rect... The blade junction: shaft end rounded cap at (259,334). Blade rect y 326..342 x 252..308. Shaft rotated rect covers diagonal area over the blade's left part. Looks like a stick. 

Alternatively simpler and still very good: keep the rotated-group approach with blades angled at 30°. Visually it's fine and very "sports poster". Actually many real hockey logos show angled blades. Let me do rotated approach but slightly adjust blade: in local coords, blade rect x=-7 (align with shaft left edge? ) hmm.

Let me just go with rotated group, blade = rect from x=-8 to x=56 (width 64), y=96, height=17, rx=8.5, navy fill, navy stroke... and draw blade before shaft so shaft cap sits on top. Shaft: rect x=-7 y=-190 width=14 height=310 rx=7 (bottom at y=120). Blade at y=96..113. Shaft bottom rounded at y=120 — covers blade center. Blade extends right from shaft bottom. Total stick looks like a hockey stick with blade angled 30°. OK good enough.

Hmm wait, actually let me reconsider — maybe blades should angle the other way so they're parallel to each other like typical logo. In crossed sticks logos, blades often angle symmetrically outward. Our blades: stick A rotated −30 → blade dir angle −30° (up-right). Stick B (rotate 30, scale(−1,1)): blade dir: scale maps local +x → −x; rotate(30): −(cos30, sin30) = (−0.866, −0.5) → angle 180+30=210° i.e. pointing up-left at 30° above horizontal. Symmetric. Blades point outward-up. Slightly unusual but fine — it reads as crossed sticks clearly.

Alternatively rotate so blades point outward-down: stick A rotate(−30) with blade on local −x side: blade dir = rotate(−30)(−1,0) = (−0.866, 0.5) → down-left?? From junction at bottom-right at (259, 334): down-left = toward center → inward. No.

OK final: sticks angled as described; blades outward slightly up. Good enough, dynamic.

Actually, one more consideration: maybe rotate sticks wider, like ±38°, for more spread. Shaft top at (105,67) for 30°; for 38°: top x' = −(−190)(−sin38) = −190*0.616 = −117 → world 83; y' = −190*0.788 = −149.7 → world y=82. Bottom (0,118): x' = 118*0.616 = 72.7 → world x=272.7; y' = 118*0.788 = 93 → y=325. Blades dir angle −38°: (0.788,−0.616) — more diagonal. Fine. I'll use 34°.

Compute for 34°: cos=0.829, sin=0.559.
Stick A (rotate −34): top (0,−190): x' = −(−190)(−0.559) = −106.2 → world (93.8, ?) y' = (−190)(0.829) = −157.5 → world y = 232−157.5 = 74.5. Bottom (0,118): x' = 118*0.559 = 66 → world (266, 232+97.8=329.8). Blade from there.
Stick B mirrored: top (306, 74.5), bottom (134, 329.8).

Sprite layout: owl center (200, 232). Owl body rx=76: spans x 124..276 — overlaps sticks area nicely.

Now the full SVG. Let me write it.

Also maybe add small stars: e.g., two small orange 4-point stars flanking text or top corners. Add text below: y=460 "OWAYO" and y=495 "EULERS"? Two lines at font-size 38 each: with the 400-width canvas, "OWAYO EULERS" one line at font-size 30 letter-spacing 2: approximate width: Arial Black average char width ~0.75em for caps → 12 chars * 0.75*30 = 270 + letter spacing 11*2=22 → ~292. Fits within 400 with margins. One line keeps it clean. y=465.

Add small puck icon between top corners? skip.

Add scalloped/ribbon? Keep clean minimal.

Maybe add a thin double-ring badge around everything? The sticks extend to x≈94..306 and y≈62..340; a ring around center (200, 232) radius ~150 would enclose most; sticks top at y=74 → distance from center: sqrt(106² + 157²) = sqrt(11236+24649)=sqrt(35885)≈189. Ring r=195? That encloses everything, but r=195 badge in 400-wide canvas: diameter 390 fits. Ring stroke navy 6px + inner ring orange? That gives a circular badge look — nice for a sports logo. The user said background should be single-colored or none; a ring is a decorative element, not a background. I'll add a ring: circle cx=200 cy=225 rx=182 ry=182? Hmm, sticks vertical extent: top y=74.5, bottom blade end ~y=345 (blade extends up-right from (266,330) toward (266+63*cos34, 330−63*sin34) = (266+52, 330−35) = (318, 295)). Distance from (200,225) to (318,295): sqrt(118² + 70²) = sqrt(13924+4900)=137.2. Distance to top (94,74.5): sqrt(106² + 150.5²) = sqrt(11236+22650)=sqrt(33886)=184. So ring r=195 would enclose. Circle r=190, stroke navy width 5, at center (200, 222)? Then ring bottom at y=412. Text below at y=470. Nice.

But wait — do we want the ring? The sticks extend beyond circle otherwise. Ring enclosing both makes it a proper emblem badge. Ring with dashed style? Solid fine. Actually let me use a thick outer ring (navy, 8px) and thin inner ring (orange, 3px) for badge feel. Hmm, might get busy. Let's do single ring: stroke #12284B width 6.

Alternatively skip ring — many logo rasters have no ring. Ring adds sports-badge character. I'll include it; it doesn't violate "no background".

Layout with ring: viewBox 0 0 400 560.
- Ring center (200, 218), r=178: spans y 40..396, x 22..378. Sticks: top y=74.5 inside (dist 184 > ... wait dist from (200,218) to (94,74.5): sqrt(106² + 143.5²) = sqrt(11236+20592) = sqrt(31828) = 178.4 — right at the ring. Tight. Let me shift ring center to (200, 225) and radius 182: distance to top: sqrt(106²+150.5²)=184 > 182 — pokes slightly outside. Slight overhang is fine actually (dynamic badge), but cleaner to enclose. Set radius 190: spans y 35..415. Sticks inside. OK: ring cx=200 cy=225 r=190, sw=6.

Hmm, with ring r=190 the owl inside has lots of room. Maybe fine.

Text: y=465 "OWAYO EULERS". Stars/diamonds: small orange diamonds at (57, 460) and (343, 460)? Actually center text width ~290 → spans x 55..345. Skip flanking diamonds; instead add a small centered diamond above text at... skip.

Add subtitle small text: "HOCKEY" or "EST. 2025"? Maybe "OWAYO EULERS" then below "HOCKEY CLUB" small navy letters? That's inventing info — "Eishockeymannschaft" is hockey team; "HOCKEY CLUB" generic is fine but adds unverified facts. Keep just the name. Maybe a tiny puck at very bottom center (200, 505)? Cute: black rounded rect puck. Let me add small puck: rect x=170 y=495 width=60 height=22 rx=6 fill navy + a lighter stripe. Actually cute and thematic. y: text at 460, puck at ~500. Good.

Now write final SVG with nice details. Also add subtle emboss: maybe owl with slight drop shadow? Avoid filters? Filters are allowed (no external resources). But keep crisp flat style — no filters.

Font: use font-family="'Arial Black', Arial, sans-serif" font-weight="900". Letter-spacing 3.

Let me write out the SVG:

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 560">
  <!-- ring -->
  <circle cx="200" cy="225" r="190" fill="none" stroke="#12284B" stroke-width="6"/>
  <circle cx="200" cy="225" r="178" fill="none" stroke="#F5832A" stroke-width="3"/>

Wait — if I include filled ring regions, no. Ring strokes are fine.

Hmm, actually should I add a faint inner fill like very light blue? That would violate "no background" spirit. Keep transparent.

Sticks group:

<g transform="translate(200 225) rotate(-34)">
  <rect x="-8" y="94" width="66" height="17" rx="8.5" fill="#12284B"/>
  <rect x="-7" y="-192" width="14" height="308" rx="7" fill="#F5832A" stroke="#12284B" stroke-width="4"/>
  <rect x="-7" y="-168" width="14" height="9" fill="#FFE9C4"/>  <!-- tape -->
  <rect x="-7" y="-148" width="14" height="9" fill="#FFE9C4"/>
</g>

Wait the tape rects: inside the rotate group, x=-7..7 — they overlay the stroked shaft; shaft has stroke navy 4 centered on path... rect with stroke: stroke straddles the edge (2px inside, 2px outside). Tape rect x=-7 width=14 has no stroke, fill cream — will cover the shaft's center but not its navy edge outline. Looks fine (cream tape bands).

Blade: rounded rect from x=-8 to 58, y=94..111, fill navy. Then shaft rect drawn after covers x=-7..7 region (y=-192..116), covering blade's left part. Blade extends right to x=58. Total stick length: top −192 to blade bottom 111; fine.

Stick B: transform="translate(200 225) rotate(34) scale(-1 1)" same content.

Owl group (draw after sticks):

Wings (behind body):
<ellipse cx="131" cy="255" rx="20" ry="56" transform="rotate(18 131 255)" fill="#2FA3C7" stroke="#12284B" stroke-width="4"/>
<ellipse cx="269" cy="255" rx="20" ry="56" transform="rotate(-18 269 255)" fill="#2FA3C7" stroke="#12284B" stroke-width="4"/>

Ear tufts (behind body):
<path d="M 142 158 L 128 100 L 182 144 Z" fill="#57C7E3" stroke="#12284B" stroke-width="4" stroke-linejoin="round"/>
<path d="M 258 158 L 272 100 L 218 144 Z" fill="#57C7E3" stroke="#12284B" stroke-width="4" stroke-linejoin="round"/>

Body:
<ellipse cx="200" cy="228" rx="76" ry="90" fill="#57C7E3" stroke="#12284B" stroke-width="5"/>

Chest:
<ellipse cx="200" cy="262" rx="48" ry="62" fill="#FFE9C4" stroke="#12284B" stroke-width="4"/>
Chest scallops: 
<path d="M 163 250 q 9.5 13 19 0 q 9.5 13 19 0 q 9.5 13 19 0 q 9.5 13 19 0" fill="none" stroke="#12284B" stroke-width="3" stroke-linecap="round"/>
Row1: from x=163 to x=163+4*19=239. q 9.5/2 increments... the path: start (163,250), each q moves +19 x: after 4 q's ends at x=239, y=250. Good, but width: chest rx=48 → spans 152..248. Row1 from 163..239 within width. OK.
Row2 at y=280: width larger: x=157..243: M 157 280 q 11.5 13 23 0 x2 → 157+23+23+... let's do 4 segments of 21.5: x from 157 to 243 (86 wide) → 4 segs of 21.5. Messy decimals; simpler rows:
Row1: 4 segs of 19 (76 wide): x 162..238.
Row2: 4 segs of 19 at wider? Row2 y=282, x 157..243 (86): use 3 segs of 28.7? Use 4 segs: spacing 21.5; M 157 282 q 10.75 13 21.5 0 ... decimals fine.

Simpler: three rows, each 4 humps of 19: y=250, 278, 306? Bottom of chest: 262+62=324, but body bottom at 318; chest ellipse bottom y=324?? Chest ry=62 → 200..324. Body bottom 318. Chest pokes below body — adjust: chest cy=255 ry=55 → 200..310, inside body (bottom 318). Scallops at y=240, 268, 296.

Row1: M 163 240 q 9.5 12 19 0 ×4 → ends 239.
Row2: M 160 268 q 10 12.5 20 0 ×4 → ends 240.
Row3: M 168 296 q 8.5 11 17 0 ×3. 2?? For x 168..? 4 segs of 17 → 168..236.

Hmm wait, q with relative coords: "q 9.5 12 19 0" means control point (9.5,12) relative, endpoint (19,0) relative → hump dips down 12-ish. Good.

Wing feathers detail: small lines on wings: e.g., <path d="M 124 230 q 8 30 6 52" stroke navy> skip — keep clean.

Eyes:
<circle cx="170" cy="186" r="24" fill="#FFFFFF" stroke="#12284B" stroke-width="4"/>
<circle cx="230" cy="186" r="24" fill="#FFFFFF" stroke="#12284B" stroke-width="4"/>
<circle cx="170" cy="188" r="10" fill="#12284B"/>
<circle cx="230" cy="188" r="10" fill="#12284B"/>
<circle cx="166.5" cy="184" r="3.5" fill="#FFFFFF"/>
<circle cx="226.5" cy="184" r="3.5" fill="#FFFFFF"/>

Wait eyes and beak: beak at center lower between eyes: beak triangle pointing down: M 200 206 L 188 224 L 212 224 Z — hmm eyes at y=186 r=24 → bottom of eyes at y=210. Beak at y 204..224 overlapping eye bottoms slightly — fine. Fill orange, stroke navy, linejoin round.

Also add unibrow/eyebrow arcs above eyes? Skip.

Feet: two feet at bottom:
<ellipse cx="172" cy="316" rx="16" ry="9" fill="#F5832A" stroke="#12284B" stroke-width="3.5"/>
<ellipse cx="228" cy="316" rx="16" ry="9" fill="#F5832A" stroke="#12284B" stroke-width="3.5"/>
Body bottom = 228+90=318. Feet at cy=316, ry=9 → span 307..325, sticking below body to 325. But chest bottom 310 overlaps feet? Chest is inside body; feet drawn after body, will cover chest bottom edge — ok, looks like feet in front.

Hmm, maybe give feet toe lines: small vertical navy lines: skip.

Text:
<text x="200" y="468" text-anchor="middle" font-family="'Arial Black', Arial, sans-serif" font-weight="900" font-size="31" letter-spacing="3" fill="#12284B">OWAYO EULERS</text>

Compute width: chars "OWAYO EULERS" = 12 glyphs. Arial Black avg ~0.78em → 12*0.78*31 ≈ 291 + 11 gaps*3 = 324. Slightly wide for 400 but fits (margins 38). Hmm risky; reduce letter-spacing to 2 and font-size 29: 12*0.78*29 ≈ 272 + 22 = 294. Fine. Or two lines: "OWAYO" / "EULERS" — more balanced logo look. Two lines:

<text x="200" y="452" font-size="40" letter-spacing="4" ...>OWAYO</text>
<text x="200" y="494" font-size="40" ...>EULERS</text>

Width: 5 glyphs * 0.78 * 40 = 156 + 4*4=172 each — very comfortable. Add a small orange star/diamond between? Add small orange rule line above text? Let's do: centered small orange diamond at (200, 418)? Space between ring (bottom 415) and text. Maybe skip.

Alternatively keep one line "OWAYO EULERS" size 27 letter-spacing 2.5: 12*0.78*27=252+27=279 fits. One clean line, less clutter. Then a tiny puck at y=500. ViewBox height 560 — enough.

Actually let me do two-line version for badge feel? Hmm. One line is cleaner; go with one line and a small puck below.

Puck: <rect x="172" y="492" width="56" height="20" rx="6" fill="#12284B"/> <rect x="172" y="499" width="56" height="4" fill="#2E4670" stroke="none"/> Actually puck is a cylinder: draw rect with slightly rounded, plus top ellipse: 
<ellipse cx="200" cy="494" rx="28" ry="6" fill="#2E4670" stroke="#12284B" stroke-width="3"/>
<rect x="172" y="494" width="56" height="14" ... with stroke? Hmm simpler: single rounded rect navy with a lighter stripe.

<rect x="170" y="492" width="60" height="20" rx="7" fill="#12284B"/>
<rect x="170" y="500" width="60" height="5" fill="#F5832A"/>  — stripe orange across puck. Cute.

Wait, should the puck be filled? It's an element not background. Fine.

Alternatively add tiny stars at top-left and top-right of ring? Leave.

Order: ring behind sticks? Ring is decorative around everything: draw ring first (behind), then sticks, owl, text, puck.

Double-check owl vertical placement inside ring: owl top tufts at y=100, ring inner top at y=225−182=43. Tufts inside. Body bottom 318 + feet to 325; ring bottom 225+182=407 — plenty of room. Hmm, that leaves ring mostly empty at bottom. Rebalance: ring center shift down? Set ring cy=235, r=178: spans y 57..413. Text at 470 below ring. Bottom of owl 325 → gap 86 to ring bottom 413?? No wait, ring center 235, r=178 → bottom at 413, owl bottom 325: gap 88 — too much. Better make ring tighter: cy=232, r=165: spans y 67..397. Owl top tufts y=100 (distance from (200,232): sqrt(?, ) top tuft at (128..182, 100..158) center ~ (150,130): distance sqrt(50²+102²)=113 < 165 ✓. Wings left at (131,255) distance sqrt(69²+23²)=72.7 ✓. Sticks: top (94,74.5): distance sqrt(106² + 157²) = sqrt(11236+24649)=sqrt(35885)=189 > 165 ✗ sticks poke out! And bottom blades (318, 295): distance sqrt(118²+63²)=134 ✓.

So ring r must be ≥190 to enclose stick tops. Ring r=190, center (200,225): grips. Then bottom empty band 325..415. To fill, could add small orange diamonds/stars inside ring bottom corners? Or move owl up and shrink? Alternative: drop the ring entirely and let sticks be the frame, add text. That's cleaner and truly "no background". The sticks + emblem + wordmark look dynamic. Honestly, I think no ring is cleaner and satisfies "gar keinen Hintergrund". The user explicitly prefers no background — I'll skip any ring and avoid any fills of large shapes. Sticks and emblem on transparency.

Final layout without ring:
- viewBox 0 0 400 560.
- Sticks centered at (200, 225), blades as computed (world coords auto).
- Owl at center ~ (200, 228).
- Text "OWAYO EULERS" at y=468? Owl bottom 325, sticks bottom 340ish — text at y=462. Puck at y~500.

Add subtle accents: two small orange 4-point stars flanking the text at (62, 458) and (338, 458): star path like M 0 -10 L 2.5 -2.5 L 10 0 L 2.5 2.5 L 0 10 L -2.5 2.5 L -10 0 L -2.5 -2.5 Z — a 4-point sparkle. Place at x=58 and x=342, y=460.

Wait: text at 27px spans x≈60..340; stars at 58/342 would collide. Text font-size 27, letter-spacing 2: ~279 wide → x from 60.5 to 339.5. Stars overlap. Reduce font-size to 26, letter-spacing 2.5, estimated width 12*0.78*26=244+27=271 → x 64..336. Stars can't fit flanking. Skip flanking stars; instead put small diamond under text? We have puck. Leave as is: name + puck.

Or put the puck ABOVE the owl? No — keep bottom.

Double-check sticks don't collide with text: blade bottom y ~ 334+8=342; text baseline 462 with font-size 27 → top ≈ 437. OK.

Also the blades: blade rect local y=94..111 → world y at bottom junction 225+0.866*118≈?? For stick A (rotate −34): point (x, y) local → world (200 + x*cos34 − y*sin... let me not overcompute; trust the design.

Blades extension: local +x direction for stick A = (cos34, −sin34)?? rotate(−34): point (1,0) → (cos(−34), sin(−34)) = (0.829, −0.559): up-right. So blade from junction (≈(266,330)) extends to (266+0.829*64, 330−0.559*64) = (319, 294). In viewBox x≤400 ✓ y≥0 ✓.

Stick B blade from (134,330) extends to (134−53, 330−36) = (81, 294) ✓.

Shaft tops: A: local (0,−192) → world (200 + 0.559*192?? compute: rotate(−34): x' = x cos(−34) − y sin(−34) = 0*0.829 − (−192)(−0.559) = −107.4; y' = x sin(−34) + y cos(−34) = 0 + (−192)(0.829) = −159. 

This is getting verbose but fine. Top of sticks ≈ (93, 66) and (307, 66).

Tape bands at local y=−170 and −150: world x' = 0.559*170?? Actually point (0, y): x' = −y sin(−34) = y*sin(34)?? Let me redo: x' = x cosθ − y sinθ with θ=−34: sinθ = −0.559; −y sinθ = −y*(−0.559) = 0.559y. For y=−170: x' = −95. y' = x sinθ + y cosθ = −170*0.829 = −141. world (105, 84)?? wait cy=225: y' = −170*0.829 = −141 → world y = 84. x' = −95 → world x = 105. Hmm earlier I computed stick top at (94, 66) with y=−192: x' = −192*0.559 = −107.3 → 92.7; y' = −192*0.829 = −159 → 66. ✓.

Good enough — the visual will be symmetric.

Let me also consider adding subtle "ice skate"? No, keep sticks.

Write final SVG now. Ensure proper XML escaping: quotes fine, # fine in attributes (no need to encode).

One more detail: add stroke-linejoin/linecap round on text? n/a.

Also overall crispness: add shape-rendering? leave default.

Let me finalize chest scallop paths coordinates:
Chest ellipse cx=200 cy=255 rx=48 ry=55 (spans x 152..248, y 200..310).
Row1 y=238: x from 164 to 236 → 4 humps of 18: M 164 238 q 9 11 18 0 q 9 11 18 0 q 9 11 18 0 q 9 11 18 0 → ends 236. 
Row2 y=266: x from 160 to 240 → 4 humps of 20: M 160 266 q 10 12 20 0 ×4 → ends 240.
Row3 y=292: x from 168 to 232 → 4 humps of 16: M 168 292 q 8 10 16 0 ×4 → ends 232.

Stroke navy 3, linecap round, fill none.

Wings detail lines: left wing ellipse cx=131 cy=252 rx=20 ry=56 rotate(16 ...): wing spans x 111..151 — body left edge at x=124. Peeks out ~13-20px on each side. Good.

Maybe add little wing feather arcs: <path d="M 122 230 q 10 22 8 44" ...> skip, keep clean.

Text: 
<text x="200" y="470" ... font-size="29" letter-spacing="3" fill="#12284B">OWAYO EULERS</text>
Estimated width 292+33=325 — fits 400 (margins ~37). Slightly wide but okay. Reduce to font-size 28 letter-spacing 2.5: ~281+27=308. OK.

Puck at y=498.

Also maybe a very small navy star above owl? No.

Final: also add small laurel/arc? No.

Write it.

One more thought on eye positions relative to body: body ellipse cy=228 ry=90 → top of body at y=138. Tufts from y=100 (above body) overlapping body top: tuft path M 142 158 L 128 100 L 182 144 Z — tuft occupies x 128..182, y 100..158. Body top region at y=138 center-x 200; at x=150, body top edge y ≈ 228 − 90*sqrt(1−((200−150)/76)²) = 228 − 90*sqrt(1−0.43) = 228 − 90*0.755 = 228−68 = 160. So tuft bottom edge at y 144..158 tucks behind body top (body drawn after tuft) ✓.

Eyes at y=186: within body (top 138) ✓. Beak y 205..225: below eyes (eyes bottom 210) overlapping slightly ✓.

Feet at cy=316: body bottom 318; feet drawn after body, overlap the bottom edge, visible below to y=325 ✓.

Everything checks. Compose the code.

Actually, also consider adding tiny orange accent stripes on the owl? e.g., teal body + orange crest? Keep.

Also — should I include a title/desc for accessibility? Add <title> for niceness. Fine.

Final answer: single code block with svg.

### Antwort

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 560">
  <title>Owayo Eulers – Eishockeylogo</title>

  <!-- Überkreuzte Eishockeyschläger -->
  <g transform="translate(200 225) rotate(-34)">
    <rect x="-8" y="94" width="66" height="17" rx="8.5" fill="#12284B"/>
    <rect x="-7" y="-192" width="14" height="308" rx="7" fill="#F5832A" stroke="#12284B" stroke-width="4"/>
    <rect x="-7" y="-172" width="14" height="9" fill="#FFE9C4"/>
    <rect x="-7" y="-152" width="14" height="9" fill="#FFE9C4"/>
  </g>
  <g transform="translate(200 225) rotate(34) scale(-1 1)">
    <rect x="-8" y="94" width="66" height="17" rx="8.5" fill="#12284B"/>
    <rect x="-7" y="-192" width="14" height="308" rx="7" fill="#F5832A" stroke="#12284B" stroke-width="4"/>
    <rect x="-7" y="-172" width="14" height="9" fill="#FFE9C4"/>
    <rect x="-7" y="-152" width="14" height="9" fill="#FFE9C4"/>
  </g>

  <!-- Flügel -->
  <ellipse cx="131" cy="252" rx="20" ry="56" transform="rotate(16 131 252)" fill="#2FA3C7" stroke="#12284B" stroke-width="4"/>
  <ellipse cx="269" cy="252" rx="20" ry="56" transform="rotate(-16 269 252)" fill="#2FA3C7" stroke="#12284B" stroke-width="4"/>

  <!-- Ohrfedern -->
  <path d="M 142 158 L 128 100 L 182 144 Z" fill="#57C7E3" stroke="#12284B" stroke-width="4" stroke-linejoin="round"/>
  <path d="M 258 158 L 272 100 L 218 144 Z" fill="#57C7E3" stroke="#12284B" stroke-width="4" stroke-linejoin="round"/>

  <!-- Körper -->
  <ellipse cx="200" cy="228" rx="76" ry="90" fill="#57C7E3" stroke="#12284B" stroke-width="5"/>

  <!-- Brust -->
  <ellipse cx="200" cy="255" rx="48" ry="55" fill="#FFE9C4" stroke="#12284B" stroke-width="4"/>
  <path d="M 164 238 q 9 11 18 0 q 9 11 18 0 q 9 11 18 0 q 9 11 18 0" fill="none" stroke="#12284B" stroke-width="3" stroke-linecap="round"/>
  <path d="M 160 266 q 10 12 20 0 q 10 12 20 0 q 10 12 20 0 q 10 12 20 0" fill="none" stroke="#12284B" stroke-width="3" stroke-linecap="round"/>
  <path d="M 168 292 q 8 10 16 0 q 8 10 16 0 q 8 10 16 0 q 8 10 16 0" fill="none" stroke="#12284B" stroke-width="3" stroke-linecap="round"/>

  <!-- Augen -->
  <circle cx="170" cy="186" r="24" fill="#FFFFFF" stroke="#12284B" stroke-width="4"/>
  <circle cx="230" cy="186" r="24" fill="#FFFFFF" stroke="#12284B" stroke-width="4"/>
  <circle cx="170" cy="188" r="10" fill="#12284B"/>
  <circle cx="230" cy="188" r="10" fill="#12284B"/>
  <circle cx="166.5" cy="184" r="3.5" fill="#FFFFFF"/>
  <circle cx="226.5" cy="184" r="3.5" fill="#FFFFFF"/>

  <!-- Schnabel -->
  <path d="M 200 205 L 188 224 L 212 224 Z" fill="#F5832A" stroke="#12284B" stroke-width="3" stroke-linejoin="round"/>

  <!-- Füße -->
  <ellipse cx="172" cy="316" rx="16" ry="9" fill="#F5832A" stroke="#12284B" stroke-width="3.5"/>
  <ellipse cx="228" cy="316" rx="16" ry="9" fill="#F5832A" stroke="#12284B" stroke-width="3.5"/>

  <!-- Schriftzug -->
  <text x="200" y="470" text-anchor="middle" font-family="'Arial Black', Arial, sans-serif" font-weight="900" font-size="28" letter-spacing="2.5" fill="#12284B">OWAYO EULERS</text>

  <!-- Puck -->
  <rect x="170" y="492" width="60" height="20" rx="7" fill="#12284B"/>
  <rect x="170" y="501" width="60" height="5" fill="#F5832A"/>
</svg>
```
