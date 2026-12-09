# qwen4-35b-a3b-dflash - logo-owayo-eulers (2026-12-09T22:05:21)

## Antwort (58796 Tokens, 201.824 s, Ende: stop)

### Denkphase

The user wants an SVG logo for "Owayo Eulers" — a hockey team with owl and hockey sticks. Monochrome or no background. Let's design a decent SVG: an owl head/body holding crossed hockey sticks, team name text.

Let's make a shield-ish? No background — just the logo elements with team name text below.

Design: circular emblem? That might count as background shape... "Hintergrund einfarbig" — the logo background should be a solid color, preferably no background at all. So just draw the owl + crossed sticks, no enclosing shape, with the name text.

Let me create an owl: body as rounded shape, big eyes, ear tufts, beak, wings, talons gripping crossed hockey sticks.

I'll draw with paths. Let's plan coordinates in a 800x800 viewBox, with owl centered around (400, 330), text at bottom around y=700.

Owl design (front facing):
- Ear tufts: two triangles at top.
- Head/body: a single shape like an egg: ellipse-ish with pointed top. Use path: body from (400,120) top, curving out to width ~260 at bottom (y~480).

Let me define body path:
M400,130 C 300,130 250,220 250,330 C250,450 320,520 400,520 C480,520 550,450 550,330 C550,220 450,130 400,130 Z

Hmm that's just an ellipse-ish. Add ear tufts: left tuft triangle from (270,215) up to (245,110) to (340,175). Right mirrored.

Eyes: large circles white with dark outline, at (340,300) r=62 and (460,300) r=62. Pupils dark r=30 with highlight.

Facial disc: owl faces — draw two overlapping circles as face disc in lighter color behind eyes.

Beak: diamond/triangle at (400,360): M400,340 L425,375 L400,415 L375,375 Z.

Belly: lighter shape with feather scallops: path from (330,420) to (470,420) down to (400,510). Add chevron pattern.

Wings: two shapes on sides: left wing path M262,340 C 250,420 285,490 330,515 ... hmm keep simpler: wings as curved shapes overlapping the body edges in darker color.

Talons: two feet at bottom gripping sticks: at (355,515) and (445,515).

Crossed hockey sticks: two sticks crossing behind the owl forming an X. Stick: long shaft with blade. Draw stick 1 from top-left (200,120) going down-right to (560,470) then blade curving. Stick 2 mirrored.

Let's construct a stick as a group with transform rotate. Simpler: define one stick path in local coordinates pointing down, then place two with rotations about the crossing point (400,400).

Stick local: shaft as rectangle from (-14,-260) to (14, 60) with rounded, then blade extending: path from (14,60) curving right to (140,95) etc. Let's define stick pointing downward with blade at bottom-right:

Shaft: M-13,-280 L13,-280 L13,80 L-13,80 Z (rounded ends maybe use rect). Blade: M-13,80 L13,80 L13,95 C 40,120 110,130 150,110 L 165,80 ... hmm let's make blade like a hockey stick blade: goes from shaft bottom, sweeps out.

Simple approach: blade path: M13,70 L13,100 C 60,130 140,135 180,105 L 175,75 C 140,95 70,95 40,72 Z — approximate. Hmm.

Alternatively make the blade a thick path with stroke: use stroke-linecap and a path with stroke width 26. That's easier and looks clean.

Stick as stroked path: M0,-290 L0,85 Q 5,110 40,120 L 150,132 — with stroke-width 26, stroke dark, fill none, stroke-linecap round. Then blade looks like a hockey stick blade. But blade should be wider than shaft; use two paths: shaft stroke width 24, blade stroke width 34 tapering... Simpler: blade stroke width 30 with round caps. Fine.

Actually a hockey blade is flat and wide. Use filled shape:
Blade: M -12,70 L -12,95 C -12,125 20,140 60,142 L 150,140 C 165,140 172,132 172,122 L 172,110 ... Let's not over-engineer. I'll do:

<path d="M-14,-290 L14,-290 L14,78 C 20,110 55,128 100,132 L 168,136 L 170,104 L 104,98 C 74,94 60,84 56,72 L 56,-290 Z"? Hmm, this makes blade a hook shape. Let's think: shaft width from x=-14 to 14, vertical. At the bottom the shaft transitions into the blade which extends to the right and slightly down. The blade is like a wide flat part roughly 35 units tall.

Path: start top-left of shaft (-14,-290) → down to (-14, 90) → then blade: curve out to the right and down: (-14,90) to (30,130) to (120,145) → blade tip (175,140) → up to (172,110) → back left along the top of blade: (110,112) to (40,105) ... then back to shaft right side at (14,90)? That would create a filled hook region. Hmm the top edge of the blade connects back to the shaft's right side near y=90, so blade thickness at tip is 140-110=30 units. Good.

Path:
M -14,-290
L -14,85
C -14,115 15,138 60,144
L 160,148
Q 176,148 176,133
L 176,118
Q 176,106 162,106
L 70,102
C 40,99 14,88 14,60   -- hmm this returns to shaft right side at (14,60) then
L 14,-290
Z

Wait but then between (14,60) and (14,-290) is the shaft right edge; and the blade's top edge goes from (162,106) leftward to around (40,100) then meets shaft at (14,60)? That means the blade region: from shaft at y 60–85 down and to the right. Actually that yields blade starting at the shaft bottom-left. It's fine visually — the hook.

Let me simplify: I'll draw shaft as a rect and blade as a separate filled path, both same fill color, overlapping. Cleaner and less error-prone.

Shaft: <rect x="-13" y="-290" width="26" height="390" rx="8"/> → spans y -290 to 100.
Blade: path starting near (0,60) sweeping to the right:
M -13,60 L -13,92 C -13,124 18,146 62,150 L 158,154 C 172,155 180,146 180,134 L 180,120 C 180,110 172,102 160,102 L 72,96 C 44,93 20,82 16,60 Z

Hmm the "16,60" then close back to (-13,60). It's a shape whose top-right goes to blade top. Let me just check that the blade looks like it curves: from (-13,60) down the left side to (-13,92) then curve right-down to (62,150) then to tip (180,~134) then up and back left along top to (72,96) then curve to (16,60) then close. Yes, plausible hook/blade.

Add tape lines on blade (white/light stripes) maybe. Keep it simple: add two thin stripes.

Now the crossed sticks: Place group transform rotate(35, 400, 400) and rotate(-35, 400, 400), each translated so they cross. Actually easier: define stick with origin at the crossing point? Let's place: <g transform="translate(400,360) rotate(30)"> stick with shaft from y=-300 to 100 ... The blade would be near bottom. For a crossed-sticks look behind an owl, typically sticks form an X behind with blades near bottom-left and bottom-right, shafts going up to top-left and top-right. So: stick A: shaft goes from top-left to bottom-right → rotate(30) from vertical means top tilts... Let's think: a vertical stick rotated by -30° (counterclockwise? in SVG rotate positive = clockwise). Vertical line rotated clockwise by 30° → top goes right, bottom goes left. So stick with rotate(30): shaft top to the right, bottom to the left, blade pointing... the blade at bottom extends to the right in local coords; after rotate(30) it points down-right-ish. Hmm.

Let's do: Stick 1: transform="rotate(28 400 340)" applied to a stick whose shaft is vertical through x=400 from y=40 to y=620, blade at bottom. Then blade goes... complicated.

Alternative simpler and clean design: single hockey stick behind owl diagonally? Or crossed sticks forming X with blades at bottom crossing near owl's talons. Common logos: two sticks crossed behind, blades at bottom left/right, handles at top. I'll do that.

Define stick group in local coords where the stick is vertical with origin at the blade/shaft junction near bottom: shaft from (0,-320) to (0,0), blade extends to +x.

Stick local path:
- shaft: rect x=-13 y=-330 w=26 h=340 rx=6
- blade: M -13,-2 L -13,26 C -13,54 14,72 52,76 L 140,80 C 152,81 160,73 160,62 L 160,50 C 160,41 153,34 142,34 L 62,29 C 38,26 18,17 14,-2 Z

Then place stick left: origin at (430, 560), rotate by -25 (counterclockwise) so the top tilts left... rotate(-25) rotates counterclockwise in SVG (since positive is clockwise, negative is counterclockwise). Vertical shaft with rotate(-25): top goes left, bottom goes right. Blade extends +x which after rotate(-25) points right and up slightly. Hmm.

For left stick: we want handle top-left, blade bottom-right? Or blade bottom-left? Typically crossed sticks: both blades near the bottom, one pointing left, one pointing right, handles up-left and up-right.

Left stick: handle at top-left, shaft going down-right to blade at bottom-center-right pointing left. If local blade points +x (right), then for the left stick we want the blade to point left → mirror: scale(-1,1) then rotate.

Let me do: left stick: transform="translate(370,560) scale(-1,1) rotate(25)" — hmm getting complicated. Let's compute explicitly.

Approach: stick 1 (right stick): place origin (blade junction) at (300, 600). Shaft direction: from origin toward upper-right: direction angle = up and right. Local shaft direction is -y (up). Rotate by +20 (clockwise) turns "up" into up-and-right? Rotating vector (0,-1) by +20° clockwise: rotation matrix for SVG rotate(a): x' = x cos a - y sin a, y' = x sin a + y cos a. For (0,-1), a=20: x' = 0*cos20 - (-1)*sin20 = sin20 = 0.342; y' = 0 + (-1)*cos20 = -0.94. So (0.342, -0.94) → up and right. Yes, rotate(+20) tilts top to the right. Blade local +x direction (1,0) → (cos20, sin20) = (0.94, 0.342) → right and slightly down. 

So stick1: translate(320,600) rotate(20): shaft goes up-right from (320,600) to (320+0.342*330, 600-0.94*330) = (433, 290). Blade extends to the right from (320,600) toward (320+150*0.94, 600+150*0.342)=(461,651). Hmm, blade pointing right and down — okay, looks like the blade at bottom right. But shaft passing through the owl's body. Since owl is drawn on top, it's fine — sticks behind.

Actually a nicer classic: sticks cross behind the owl with shafts forming an X above/around and blades at the bottom left and right, near the bottom of the emblem. Let me instead put both sticks' blades at the bottom, one pointing left, one pointing right, and shafts crossing high.

Stick L: origin (blade) at (250, 620), shaft up-right: rotate(20) → shaft top at (250+113, 620-310) = (363, 310). Blade points... for left stick we want blade pointing left: local blade +x, so use scale(-1,1) with rotate. Let's define stickL: transform="translate(255,615) scale(-1,1) rotate(20)". Under scale(-1,1), local +x becomes -x. Combined: point p → translate(S(-1,0;0,1) R(20) p). Shaft local (0,-1): R20 → (0.342,-0.94); scale(-1,1) → (-0.342,-0.94) → up-left. Blade local (1,0)→(0.94,0.342)→(-0.94,0.342) → left and down. Good: left stick has handle going up-left, blade pointing left-down. But we want the left stick's handle going up-RIGHT so that sticks cross in an X. Hmm. Actually for an X crossing: one stick from top-left to bottom-right, the other from top-right to bottom-left. So:

Stick A: handle top-left, blade bottom-right pointing right. Stick B: handle top-right, blade bottom-left pointing left. They cross in the middle.

Stick A: origin at blade position (330, 630)?? Let's place: stick A origin at (300, 640), shaft up-left: shaft local (0,-1) → need direction up-left = (-0.34,-0.94). With rotate(-20): (0,-1)→ (x' = -(-1)*sin(-20)= ... let me compute: a=-20: x' = 0*cos(-20) - (-1)*sin(-20) = sin(-20) = -0.342; y' = 0*sin(-20) + (-1)cos(-20) = -0.94. Yes up-left. Blade local +x (1,0) → (cos(-20), sin(-20)) = (0.94,-0.342) → right and up. Hmm blade pointing right and slightly up. To have blade point right and down (natural, flat on the ground), I'd want the blade direction to be right and slightly down: that means rotate(-20) gives up-right which is a bit odd but okay? Real crossed-stick logos: blades typically point outward and slightly upward? Let's look: e.g., NHL-ish crossed sticks: the blades at bottom point outward/down.

Honestly, precise realism isn't crucial. Let me use a cleaner construction: sticks nearly vertical-ish crossed at a wide angle, blades at bottom pointing outward and down.

Stick A (blade at bottom-left, pointing left): shaft from top-right down to bottom-left; blade extends further left and curls. Let me use rotate(-25)?? Let's think about a single stick: it's an "L" shape (shaft + blade at 90°). If the shaft tilts with the top to the right (rotate +25 → shaft direction up-right at 25° from vertical), the blade direction is (cos25, sin25) = right and down 25°. So the blade goes down-right. So: Stick with rotate(25), origin at blade junction placed at, say, (300, 590): shaft goes up-right (top at 300+139=439, 590-299=291), blade goes down-right to about (300+150*0.906, 590+150*0.423) = (436, 653). So this stick's blade is at bottom-right pointing right-down, and its handle at upper right. Hmm both blade and handle on the right side. That means the whole stick sits to the right.

For a mirrored stick, mirror horizontally: transform="translate(500,590) scale(-1,1) rotate(25)" → shaft up-left, blade left-down.

Then do these two sticks cross? Stick 1 occupies right region, stick 2 left region — they wouldn't cross in an X; they'd be like "\/" mirrored → forming a "V"? Let's see: stick1 shaft goes from bottom-left (300,590) to top-right (439,291): that's a "/" line. Stick2 shaft from (500,590)... wait stick2 mirrored: origin (500,590), shaft goes up-left: top at (500-139, 291) = (361,291). So shaft2 is "\" line from (500,590) to (361,291). Line1: (300,590)→(439,291); Line2: (500,590)→(361,291). Do they cross? Line1 goes from bottom-left to top-right, Line2 from bottom-right to top-left. They should cross in the middle. Let's check: at y=440 (midpoint-ish): Line1: parametrize: from (300,590) to (439,291): t where y=440 → t=(590-440)/299=0.50 → x=300+0.50*139=369.5. Line2: from (500,590) to (361,291): t=0.50 → x=500-0.5*139=430.5. Hmm at y=440, line1 x=369.5, line2 x=430.5 → line1 is left of line2. At y=590: line1 x=300, line2 x=500 → line1 left. At y=291: line1 x=439, line2 x=361 → line1 is right of line2. So they cross between y=291 and 440. Find crossing: line1 x=300+ (590-y)/299*139 = 300 + 0.4649*(590-y). Line2 x = 500 - 0.4649*(590-y). Set equal: 300+0.4649d = 500-0.4649d → 0.9298d = 200 → d=215 → y=590-215=375, x=400. So they cross at (400,375). 

So the X crosses at (400,375), which is where the owl's chest is. The owl will be drawn on top, covering the middle. Blades at bottom-left and bottom-right around y=590-655. Handles at top around y=291... but the owl head is up there. Actually handles would be hidden behind owl head (owl spans y 130-520). Hmm, the sticks would be almost entirely hidden. I need the sticks bigger and extending beyond the owl: owl body x from 250 to 550, y from 130 to 520. Sticks should extend beyond, e.g., handles at y~120 near x~230 and 570, blades at bottom y~640.

Let me recompute with a longer stick: shaft length 480 in local coords, blade extends 190.

Place: stick1 origin (blade junction) at (280, 620), rotate(30): shaft direction (sin30, -cos30) = (0.5,-0.866). Top at (280+0.5*480, 620-0.866*480) = (520, 204). Blade direction (cos30, sin30)=(0.866,0.5): blade tip at (280+190*0.866, 620+190*0.5) = (445, 715). Hmm blade goes to the right, crossing under the owl center. That's like stick1: blade bottom-center-right, handle top-right. Both right side again. Mirror stick2: origin (520,620), shaft to top-left (280,204), blade to bottom-left (355,715). They'd cross at (400, ~?) Let's compute: line1: (280,620)→(520,204); slope: dx/dy = 240/(-416) = -0.577. At y: x = 280 + (620-y)*0.577. line2: x = 520 - (620-y)*0.577. Cross when 280+0.577d = 520-0.577d → 1.154d=240 → d=208 → y=412, x=400. So they cross at (400,412) — behind the owl's belly. Handles emerge at top-left (280,204) and top-right (520,204) — those are outside/behind the owl body which spans x 250-550 at y~300 but narrower at top. At y=204 the owl body is around x 300-500 maybe. Hmm, so handles at x=280 and 520 at y=204 are just outside the owl. Not great.

Let me make the sticks wider angle and extend further: rotate 40°, shaft length 520.
Stick1 origin (255, 640): top at (255+0.643*520, 640-0.766*520) = (255+334, 640-398) = (589, 242). Blade tip: (255+0.766*200, 640+0.643*200) = (408, 769). Hmm blade too low, going to y=769 which conflicts with the text. 

Maybe better composition: sticks crossed behind the owl with blades at the bottom pointing outward-left and outward-right, and the handles crossing above the owl's head forming an X above? Actually a classic: two sticks crossed forming an X, with the owl perched/sitting in front, blades at bottom. Let me reduce stick size and place the whole thing so the X is visible around the owl's head and the blades at the sides bottom.

Alternative cleaner composition: Owl sitting on a single puck? No—need two sticks (plural "Eishockeyschläger" — plural, at least one? "eine Eule und Eishockeyschläger" — ambiguous plural). I'll do crossed sticks, looks better.

Let me restructure: put the owl smaller and higher, sticks crossing behind with blades at the bottom corners, handles at top corners, forming a big X that the owl sits in the middle of. ViewBox 800x900 maybe with text at bottom.

Layout:
- Owl centered at (400, 380), size ~ width 260 (x 270-530), height 130-540.
- Sticks: cross at (400, 400). Stick A: handle top-left (150, 120), shaft down-right through (400,400) to (620, 660) where the blade turns. Stick B mirrored: handle top-right (650,120) down-left to (180,660) with blade.

Wait but blades: stick A's blade at bottom-right would point... the shaft direction is down-right at ~40° from vertical; blade perpendicular: down-left or up-right? For a hockey stick the blade extends perpendicular to the shaft in the plane. If shaft goes down-right (direction (0.64,0.77)), blade perpendicular options: (0.77,-0.64) [up-right] or (-0.77, 0.64) [down-left]. Real stick: the blade continues the "L" shape—looking at a stick lying with the handle up-left and shaft going down-right, the blade at the bottom curves toward... it's ambiguous but typically the blade points away, continuing roughly in a direction. In crossed-stick logos, the two blades usually point outward at the bottom (one left, one right) forming a nice symmetric look.

Let's define stick A (left stick): handle top-left, shaft going down-right, blade at bottom pointing left. Hmm then it would go back under. Ugly.

Simplest classic: The two sticks each have handle at top corner and blade at bottom on the SAME side as the handle: i.e., stick A handle top-left, blade bottom-left pointing left. Shaft goes down and slightly... that's not an X then.

OK here's the standard "crossed sticks" logo (e.g., many hockey logos): two sticks forming an X where each stick's blade is at the bottom, pointing outward. So stick A: shaft from top-right (handle) down to bottom-left, then blade extends left horizontally. Wait no, the blade is perpendicular-ish to the shaft, so if the shaft comes down-left at 40° from vertical, the blade points... perpendicular = down-left or up-right. Hmm. The blade is roughly perpendicular to the shaft. So a stick with shaft at 40° tilt will have a blade at 40° from horizontal.

Let me just look at typical rendering: In many logos, the crossed sticks look like: two sticks whose shafts form the X and whose blades are near the bottom, pointing outward-downward at an angle. E.g., stick with handle at top-left, shaft down-right at 30°, blade at the bottom bending to point right-downward at 30° below horizontal? Let's compute properly: shaft direction d = (sin30, cos30) = (0.5, 0.866) [going down-right]. Blade perpendicular: p1 = (cos30, -sin30) = (0.866, -0.5) [right-up], p2 = (-0.866, 0.5) [left-down]. So blade either right-and-up or left-and-down. If blade is p2 (left-down), the stick shape looks like: shaft going down-right, then blade flipping back to the left — that's like the shape of a stick viewed with the blade behind: Actually yes! Think of a hockey stick held vertically with blade at bottom pointing right: it's an "L" reversed. Tilt it clockwise 30°: shaft top goes right... hmm.

Take vertical stick: shaft from (0,-1) [up] to (0,0), blade from (0,0) to (1,0) [right]. Rotate the whole thing by angle θ clockwise: blade direction becomes (cosθ, sinθ) i.e., right and down for θ>0. Shaft top direction becomes (sinθ, -cosθ): right and up. So the stick's handle leans right, blade points right-down. If instead θ = 150°? Then blade direction (cos150, sin150) = (-0.866, 0.5): left and down. Shaft up direction (sin150, -cos150) = (0.5, 0.866) → down-right, meaning the handle is at the bottom-right?? No: the handle direction from origin is (sinθ, -cosθ) = (0.5, 0.866) which points DOWN-right. That's wrong—handle would be below. So for handle up and blade down-left we need... let's parametrize: handle direction h = (sinθ, -cosθ). For handle up-left: h = (-0.5,-0.866) → sinθ=-0.5, -cosθ=-0.866 → θ = -30° (sin(-30)=-0.5, cos(-30)=0.866). Then blade direction = (cos(-30), sin(-30)) = (0.866,-0.5) = right-up. So handle up-left with blade pointing right-up — that's a stick rotated -30°, meaning the blade is at the top-right?? No wait, the blade direction from the junction point: junction is where shaft meets blade. The shaft extends from junction toward handle (up-left). The blade extends from junction toward (0.866,-0.5) — right and up. Hmm that means the blade is above the junction on the right. That looks like the stick is rotated so much it's nearly horizontal? -30° is not much. Let's recheck with θ=0: handle up (0,-1) ✓, blade right (1,0) ✓. θ=-30 (counterclockwise 30°): handle up-left at 30° from vertical ✓, blade right but tilted up 30° ✓ (rotating CCW tilts the +x axis upward). OK so yes, a CCW-rotated stick has handle top-left, blade right-and-slightly-up. So the blade is on the right side, extending rightward and slightly up. That looks fine actually: like a stick lying with the shaft leaning left and blade pointing right. Hmm, but then for an X, the other stick would have handle top-right and blade left-and-slightly-up. Then the two blades meet near the center-bottom and point outward-left and outward-right at slight upward angle. The shafts cross. That's the classic look! Blades near the bottom, pointing outward with slight upward tilt. Hmm, but usually the blades look like they're on the ground pointing outward, tilted... whatever, close enough. Actually the classic look has blades pointing outward and slightly downward or horizontal. Let's use a modest angle: θ = ±20 for a nearly horizontal blade? Let's think again: blade tilt angle above horizontal = |θ|. With θ = -20 → handle at 20° from vertical leaning left, blade 20° above horizontal pointing right. Hmm, blade 20° up looks odd; blade should be roughly horizontal-to-down when resting.

Alternative: Make the sticks crossed like an X where handles are at the bottom (like planted) and blades at the top? No.

You know what, a very common and clean design: two sticks crossed forming an X with the blades at the TOP (like crossed swords!). Crossed swords have blades up and hilts down. Crossed hockey sticks in logos: often handles down, blades up? No...

Let me reconsider: I recall many hockey logos: two sticks crossed behind a mascot, with the shafts forming an X and the blades at the bottom-left and bottom-right, angled ~45°, blade pointing down-outward. This corresponds to: for the left stick, handle at top-right going down-left, blade at bottom-left pointing... Let's take the vertical stick and rotate it by θ = -120°? Handle direction (sin(-120), -cos(-120)) = (-0.866, 0.5) → down-left. No.

Try θ = 210°? Equivalent to -150°.

Hmm. Let's approach differently: choose blade direction to be down-left at 30° below horizontal: b = (-0.866, 0.5). Blade direction from junction: (cosθ, sinθ) = (-0.866, 0.5) → θ = 150°. Handle direction: (sin150, -cos150) = (0.5, 0.866) → down-right. So handle is down-right and blade up-left... no wait, the handle is at direction (0.5,0.866) from the junction which points DOWN-right. So this configuration has the handle at the bottom and the blade at the top-left. That's like crossed swords: blades up, handles down!

So: Crossed-sticks with handles at the bottom (feet near the text) and blades at the top corners? That's a valid look but unusual for hockey.

Honestly, let me choose the practical approach used in many simple logo SVGs: sticks crossed with handles at the top (upper-left and upper-right), shafts crossing in the middle behind the mascot, and blades at the lower-left and lower-right, angled. I'll just construct each stick as a custom path rather than a rotated rect, using the "blade pointing outward and slightly downward" look, accepting that the blade-shaft angle isn't exactly 90° — visually fine and it's a stylized logo.

Actually simplest robust approach: draw each stick as a thick stroked polyline:
Stick A (right-hand one): points: handle top (560, 130) → down-left through crossing → (250, 620) → blade: from (250,620) to (150, 660)? That gives a blade going down-left. Hmm the blade should be roughly perpendicular... In a polyline (250,620)→(150,660), the blade direction (-100,40), and the shaft direction from (560,130) to (250,620) = (-310,490) normalized ~(-0.53,0.84). Dot product with (-0.93,0.37): 0.49+0.31=0.8 → 37° angle between them. Too sharp.

Fine. Let me do: shaft direction down-left steeply, blade pointing LEFT nearly horizontally. Shaft: from (520,120) to (300,600): direction (-220,480) → (-0.415,0.906). Blade from (300,600) to (150,625): (-150,25) → (-0.986,0.164). Dot = 0.409+0.148=0.557 → 56°. Reasonable-ish for a stylized hockey stick blade (real blade is ~90-100° to the shaft, but visually 56° reads okay? hmm).

Let me instead use angle closer to perpendicular: shaft direction (-0.415, 0.906); perpendicular pointing left-down: (-0.906, -0.415) [left-up] or (0.906, 0.415) [right-down]. Perpendicular left means blade pointing left-and-up. So a stick with shaft going down-left must have its blade pointing left-up or right-down. So if I want the blade at the bottom-left of the emblem, it should point left and slightly UP. And the handle is at top-RIGHT.

So: Left-side blade stick: handle top-right, shaft down-left, blade pointing left and slightly up (i.e., tilted). And the other stick: handle top-left, shaft down-right, blade pointing right and slightly up. So both blades are at the bottom, pointing outward and slightly up, handles at top. The shafts cross in the middle. This is exactly consistent with the rotation math from earlier (θ=-30 style). Let's use θ = ±35°:

Stick L: junction at (300, 610), θ = -35 (CCW 35°): handle direction (sin(-35), -cos(-35)) = (-0.574, -0.819) → up-left. Hmm wait, I want the LEFT blade stick to have its handle at top-RIGHT for the X crossing. Let me redo: for the X crossing we need one stick with handle top-left and the other handle top-right. Stick with handle top-left: θ = -30ish gives handle up-left and blade pointing right-and-up. So its blade is on the right side of the emblem, pointing right. The other stick (mirrored): handle top-right, blade pointing left.

So both blades are near the bottom-center-ish? No: stick A: junction at (Jx,Jy), shaft extends up-left to handle, blade extends right-up from junction. If junction is at bottom-left area (300, 620) and blade extends right-up to (300+200*0.866, 620-200*0.5) = (473, 520)... that blade is at mid-height on the right side, pointing up-right. Hmm, that doesn't look like blades at the bottom.

I think the issue: with a big tilt, the blade goes up. With a small tilt (θ=20), handle nearly vertical leaning left, blade nearly horizontal pointing right with slight up tilt. Then the X crossing angle between two sticks would be only 40° — a narrow X, like "\/" ... no: stick A handle up-left (leaning 20° left), shaft going down-right to junction at bottom-right? Let's set concretely:

Stick A: junction (blade start) at (330, 620). Shaft length 470 in direction up-left at 20°: handle at (330 - 470*0.342, 620 - 470*0.940) = (330-161, 620-442) = (169, 178). Blade: length 190 in direction (cos(-20), sin(-20)) = (0.940, -0.342): tip at (330+179, 620-65) = (509, 555).

Stick B (mirror about x=400): junction (470, 620), handle (631, 178), blade tip (291, 555).

Now the two shafts: A from (330,620) to (169,178); B from (470,620) to (631,178). These diverge going up — they don't cross! Because A's junction is left and its handle is further left; B's junction right and handle further right. So they form a "\ /" ... no, they form a "V" opening upward: bottoms close, tops far apart. They don't cross at all. Hmm, and the blades: A's blade goes right from (330,620) to (509,555) and B's blade goes left from (470,620) to (291,555) — these two blades cross each other near (400, 590)! So the X is formed by the blades, and the shafts form a V. That's wrong.

I had it backwards. For the shafts to cross in an X, the handles must be at the TOP and far apart, and the junctions at the BOTTOM close together (blades near each other), OR handles at top close together and junctions far apart.

So: shafts cross: stick A handle top-left, junction bottom-right → shaft direction down-right. Blade perpendicular: right-up or left-down. If the junction is at bottom-right (say (500,600)) and the blade points left-down: (−0.906, 0.415)*? Let's compute for handle up-left at 35° from vertical: handle direction (-0.574,-0.819). Shaft direction (from handle to junction) = (0.574, 0.819) down-right. Perpendiculars: (-0.819, 0.574) [left-down] or (0.819,-0.574) [right-up]. Blade pointing left-down from junction (500,600): tip at (500 - 190*0.819, 600 + 190*0.574) = (344, 709). Hmm, that blade points back to the left and down, crossing under the middle. Combined with the mirror stick: junction (300,600), blade tip (456,709). The two blades would cross around (400, 665). And the shafts cross at the center around y=400ish. This is like an asterisk-ish? Actually this yields: shafts forming X (crossing at center), blades at bottom pointing inward-down, crossing each other below. Messy.

Alternatively blade pointing right-up from junction (500,600): tip (500+156, 600-109) = (656,491) — blade at the right side, mid-height. Mirror: blade at left mid-height (144,491). So: the emblem would have two shafts crossing in an X, and the blades sticking out at the left and right at mid-lower height pointing outward-up... Hmm, that's actually a known look! Like crossed sticks where the blades are at the sides. Hmm.

OK, let me simplify and go with a well-known clean composition: Two sticks crossed forming an X, handles at top-left and top-right, blades at the bottom pointing outward and downward — I'll accept the blade-shaft angle being obtuse rather than 90°, drawn as a smooth curve. Many stylized logos do exactly this: shafts crossing, then each curving outward at the bottom into a blade that looks like a hockey stick blade. The transition is a smooth curve, not a sharp corner. This will read well.

Concretely, one stick as a filled path with a curve: shaft from top going down, then curving outward into the blade. Let me define a stick as a thick stroked path with round caps and separate blade shape:

Left stick: path M 250,140 L 330,560 then curve C ... into blade pointing left: from (330,560) curve to (250, 640) then to (150,650)? That's an L bend of about 100°. Let's compute directions: shaft direction (80,420) → mostly down, slightly right. Then blade from (330,560) sweeping left-down to (160,655): direction roughly (-170,95). Angle between (0.187,0.98) and (-0.87,0.49): dot = -0.163+0.48 = 0.317 → 71°. Good enough, and with a smooth curve it'll look like a proper hockey stick. 

Hmm, but the shaft is nearly vertical (only 11° tilt) — then the two shafts (mirror: 11° tilt the other way) would only cross if their tops are far apart and bottoms close. Left stick: top (250,140), bottom-ish (330,560). Right stick: top (550,140), bottom (470,560). They diverge downward?? No: left stick goes from x=250 at top to x=330 at bottom (moving right), right stick from x=550 top to x=470 bottom (moving left). So they converge downward and would cross around y where x equal: left: x = 250 + (y-140)*(80/420) = 250+0.1905(y-140). right: x = 550 - 0.1905(y-140). Equal: 250+0.1905d = 550-0.1905d → 0.381d=300 → d=787 → y=927. Way below the canvas. So they cross way below — they don't cross within the logo. Not an X.

For a real X within the emblem, the shafts need to tilt more. Let's make the tilt ~35°: left stick top (200,150), bottom junction (410, 620)? That's direction (210,470) → 24° tilt. Hmm, I want the left stick's handle at top-LEFT and its shaft going down-RIGHT to cross the other. Yes.

Let's set: left stick: handle (185, 155), junction (400, 545) — wait, if the left stick's shaft ends at the center bottom (400,545) and the right stick's shaft also ends near (400,545), they touch but the blades then both point... left blade: from (400,545) sweep left-down to (215,650); right blade from (400,545) sweep right-down to (585,650). That's symmetric and clean! The shafts: left stick from (185,155) to (400,545); right stick from (615,155) to (400,545). They meet at the bottom center, forming a "V" not an X. But with the blades going outward, it looks like a "V" with wings. Hmm, that's more like a "V shape" which is fine but not crossed.

To get a real X, the shafts must cross: left stick from top-left (185,155) down-right to (560,600) with blade sweeping to... then the blade would extend from (560,600) leftward or rightward.

Alright: left stick: handle top-left (170,150), shaft down-right to (520,570), then blade sweeping right-down to (640,640)?? direction from (520,570) to (640,640): (120,70) - that's continuing roughly the same direction as the shaft (350,420)... the bend is small.

I think I'm overcomplicating. Let me pick the classic emblem: crossed sticks where each stick is drawn with the handle at the top and the blade at the bottom, and the two sticks cross at ~40-50° total angle, with the blades on the outer bottom sides. That means:

Left stick: handle top-LEFT at (150,150); shaft down-right; junction at (430, 590); blade pointing RIGHT and slightly down to (620, 640)? But then the blade occupies the right-bottom, and the right stick's blade occupies the left-bottom → they overlap/cross. Bad.

Left stick: handle top-RIGHT at (650,150); shaft down-LEFT to (200,560); blade pointing LEFT-and-down... but the blade must be perpendicular to the shaft: shaft direction (-0.70,0.71) (45° down-left); perpendiculars: (-0.71,-0.70) [up-left] or (0.71,0.70) [down-right]. So blade either up-left or down-right. Down-right means from (200,560) to (200+140*0.71, 560+140*0.70) = (300,658) — pointing down-right, i.e., inward. Up-left means from (200,560) to (100,460) — the blade goes up-left, at mid-left height.

So with a 45° shaft, the blade is at ~45° too. In real crossed-stick logos, I believe the arrangement is: handles at the top, blades at the bottom pointing outward, with the blades roughly horizontal-ish and the shafts tilted ~30-45°, and the blade-shaft junction looks like an obtuse angle (like 100-120°) which is actually realistic! Because in a real stick, the blade is nearly perpendicular to the shaft, but the shaft's bottom end (the heel) curves — the blade extends from the heel in the direction perpendicular to the shaft... 

Ugh. Let me just look at it practically: I'll draw a stick shape as a filled path resembling a hockey stick (like the letter "L" with a curved heel and flat blade), and then place two of them rotated ±25° about a common crossing point, positioned so the composition looks good. I'll trust the geometry loosely — it's a stylized logo and will read as "crossed hockey sticks".

Plan: Define a stick in local coordinates, origin at the middle of the shaft (crossing point):
- Shaft: from (0,-260) [handle end, up] to (0, 200) [heel], width 26.
- Blade: from heel (0,200) extending in +x: a shape going right and slightly down, ending at (170, 250) with a rounded tip, thickness ~30.

Blade path: M -13,180 L -13,215 C -13,240 10,255 45,258 L 150,262 C 168,263 176,254 176,242 L 176,230 C 176,220 168,212 155,211 L 60,205 C 30,202 14,195 12,180 Z

Hmm, let me simplify: blade as a stroked path: M 0,195 Q 0,235 40,242 L 160,252 with stroke-width 30, linecap round, fill none. That gives a smooth curved heel and blade of thickness 30. Combined with shaft rect (width 26, from y=-260 to y=200) it looks like a hockey stick. Good, simple, and the blade curves smoothly. Actually to look more like a blade, make the blade thicker (34) and longer, with a slight downward slope at the end.

So stick group:
<g class="stick">
  <rect x="-14" y="-265" width="28" height="470" rx="10" fill="#..."/>
  <path d="M -2,190 Q -2,238 46,246 L 158,258" fill="none" stroke="#..." stroke-width="34" stroke-linecap="round"/>
</g>

Hmm the blade path starting at (-2,190) with stroke-width 34 → covers x from -19 to 15 at the start. Fine, blends with shaft.

Then handle grip tape at the top: a few small light rectangles across the shaft near the top.

Now place two sticks with a common crossing at (400, 420):
Stick R: transform="translate(400,420) rotate(-25)" → shaft top tilts left (since rotate(-25) CCW: up direction becomes up-left ✓), blade direction (cos(-25), sin(-25)) = (0.906,-0.42) → right and up. So the blade goes to the upper-right. Hmm, again blade up. With rotate(-25), the blade tilts up 25° from horizontal. So the blade tip: junction at local (46,246)... let's compute the tip in global: local point (158,258) → rotate -25: x' = 158*cos(-25) - 258*sin(-25) = 158*0.906 + 258*0.4226 = 143 + 109 = 252; y' = 158*sin(-25)+258*cos(-25) = -66.8 + 233.8 = 167. So the tip is at (400+252, 420+167) = (652, 587). And the handle end local (0,-265) → x' = 0 - (-265)(-0.4226)= -112; y' = -265*0.906 = -240 → (288, 180). So stick R: handle at top-left (288,180), shaft down to heel at local (46,246) → x'=46*0.906+246*0.4226=41.7+104=145.7, y'=-19.4+223=203.6 → (546, 624); blade from there to (652,587) — the blade points right and slightly UP (from (546,624) to (652,587)). Hmm the blade going up-right at 20°. It looks like the stick is tilted a lot. The overall look: shaft from (288,180) down to (546,624), blade flicking up-right to (652,587). It reads as a hockey stick, tilted. Actually this resembles how a player holds a stick? Eh.

Maybe better: rotate less, like ±18°, and make the sticks longer so they extend beyond the owl. Let's try rotate(-18) for stick R with crossing at (400, 430):
- handle end local (0,-300): x' = -(-300)*sin(-18)... compute: cos18=0.951, sin18=0.309. rotate(-18): x' = x*cos18 + y*sin18, y' = -x*sin18 + y*cos18. (Using rotation matrix for angle a=-18: x' = x cos a - y sin a = x cos18 + y sin18; y' = x sin a + y cos a = -x sin18 + y cos18.)
- handle (0,-300) → x' = -300*0.309 = -92.7; y' = -300*0.951 = -285 → (307, 145).
- heel (46,246) → x' = 43.7 + 76 = 119.7; y' = -14.2+234 = 219.8 → (520, 650).
- blade tip (158,258) → x' = 150.3 + 79.7 = 230; y' = -48.8 + 245.4 = 196.6 → (630, 627). Blade direction from heel (520,650) to (630,627): right and slightly up (12°). OK.

Stick L mirrored about x=400: handle at (493,145), heel (280,650), blade tip (170,627).

Shafts: stick R shaft from (307,145) to (520,650) [down-right]; stick L shaft from (493,145) to (280,650) [down-left]. They cross: R: x = 307 + (y-145)*(213/505) = 307+0.4218(y-145). L: x = 493 - 0.4218(y-145). Equal: 307+0.4218d = 493-0.4218d → 0.8436d = 186 → d=220.5 → y=365.5, x=400. ✓ They cross at (400, 365). Good, an X at (400,365), which is behind the owl's chest. The handles emerge at the top (307,145) and (493,145) — these are near the owl's head area (owl spans x 270-530, y 130-540). The handles at x=307 and 493 at y=145 would be hidden behind the owl's head/tufts. Hmm. I should make the sticks longer so the handles extend higher and wider: increase shaft length and use a bigger tilt.

Let's reconsider the composition scale: viewBox 800 x 860. Owl smaller: owl spans x 290-510 (width 220), y 170-520. Sticks: crossing at (400, 340), tilt such that handles reach (140,120) and (660,120), blades at bottom (620,700) and (180,700).

Let's construct stick L (handle at top-left... no wait). Decide: stick A has handle top-left and blade bottom-right; stick B handle top-right and blade bottom-left. Then shafts cross at the center; blades at bottom-right and bottom-left respectively, pointing outward-down. Blade direction for stick A: from heel pointing right and down? Let's just define the stick shape directly in global coords as a path (no transforms) — full control.

Stick A (handle top-left → blade bottom-right pointing right/outward):
Shaft line: from (140,120) to (560,560) [direction (420,440) ≈ 43.6° down-right].
At the heel (560,560), the blade curves and extends to the right and slightly down: from (560,560) curve to (640,640) then flat right to (720,660)? Blade length ~170. Direction of blade ≈ (0.87,0.5) initially then flattening. The angle between the shaft direction (0.69,0.72) and the blade direction (0.87,0.5): dot = 0.6+0.36 = 0.96 → 16°. Too straight; the blade would look like a continuation of the shaft.

The problem: for the blade to bend ~90° from the shaft, if the shaft points down-right at 45°, the blade points either up-right (perp) or down-left (perp). "Outward-down-right" is impossible with a 90° bend. So real crossed-stick logos with shafts at 45° must have blades pointing up-right/down-left etc.

Conclusion: In real logos, the sticks are crossed at a shallower angle (shafts more vertical, like 15-25° from vertical), and the blades at the bottom point outward, nearly horizontal or slightly down. Let's check the geometry: shaft direction (from handle down to heel) = (sin15, cos15) = (0.26, 0.97). Blade perpendicular options: (0.97,-0.26) [right-up] or (-0.97, 0.26) [left-down]. So the blade for a stick whose handle is top-left (shaft going down-right) would point right-up or left-down. If pointing right-up from the heel: the blade goes right and up 15° — that looks like the blade of a stick held with the toe up. Meh, but at 15° it's nearly horizontal so it looks acceptable!

And for the X crossing with shallow shafts, the handles must be far apart at the top and the heels close at the bottom: e.g., stick A: handle (250,120) top... hmm wait. If the shaft is only 15° from vertical, then for a nice X the sticks need to be tall. Handle A at (250,130), heel A at (250 + 500*0.26, 130+500*0.97) = (380, 615). Handle B at (550,130), heel B at (420,615). Shafts cross: A: x = 250+0.26t... parametrize by y: A: x = 250 + 0.268(y-130) [since dx/dy = 0.26/0.97=0.268]. B: x = 550 - 0.268(y-130). Equal: 250+0.268d = 550-0.268d → d = 560 → y = 690. Below the heels. So they don't cross within the sticks. Right: with A's heel at x=380 and B's heel at x=420, A is left of B everywhere in the sticks' range. They only meet at y=690.

So for a shallow-angle X, the handles must be crossed over: handle A on the RIGHT at the top, heel A on the LEFT at the bottom? No: shaft A goes down-left then: handle A top-right (550,130) → heel A bottom-left (420,615). Shaft B: handle B top-left (250,130) → heel B bottom-right (380,615). Then: A: x = 550-0.268(y-130); B: x = 250+0.268(y-130). Equal at d=560 → y=690. Same problem! Because the horizontal offsets at the top (300) are much bigger than the total horizontal travel (130 each).

Hmm right: two lines tilted ±15° from vertical, starting 300 apart at the top, converge only if each moves 150 horizontally. Each moves 130 over 485 vertical → they'd meet at d = 300/(2*0.268) = 560 → y = 690. So if I extend the sticks so their heels are at y=690, i.e., shaft length ~640, they'd just meet at the crossing point at the heels. That's not an X crossing; that's a V.

So the X must be formed with the crossing point in the middle: handles apart at the top and heels apart at the bottom, crossing in the middle. That means: shaft A: handle top-left (150,130), heel bottom-right (620,640). Shaft direction (470,510) → ~43° from vertical. And then the blade at the heel must bend ~90°: pointing up-right (perp (0.72,-0.69)) or down-left. Blade pointing down-left from (620,640) would go to (620-140*0.72, 640+140*0.69) = (520,737) — inward-down. Blade pointing up-right from (620,640) → (720,543) — out to the right, mid-height.

So a proper X with 43° shafts gives blades at the sides. Hmm, OR: I could just accept a non-90° blade angle for stylization. Many stylized logos do this: shaft goes down-right, then the blade sweeps outward with a bend of maybe 60°, looking like a hockey stick. I think that's totally fine visually! The key visual cue for "hockey stick" is: long thin shaft + wide flat blade at the end with a curved heel. The exact angle isn't critical.

Decision: Draw sticks as stylized: shaft from top-outer corner down to bottom-center-inner, then blade sweeping outward-down. Wait, let me settle the final layout by thinking about what looks good:

Composition idea: The owl sits in the middle. Behind it, two sticks cross forming a large X, with handles at the top-left and top-right corners (above/behind the owl's head, sticking out at the sides of the head), and blades at the bottom-left and bottom-right, near the bottom, angled outward-down. The blades' tips point away from the center.

Stick A: handle at (170,110), shaft goes down-right to (430,470) [crossing region], continues to (560,610) [heel], then blade sweeps from (560,610) outward: curve to (640,660) → (700,668) with thickness. Total blade direction from heel: right-down. Angle between shaft (0.67,0.74) and blade (0.94,0.34): dot = 0.63+0.25 = 0.88 → 28° bend. Too subtle.

Alternatively, make the shaft steeper and the blade more horizontal: shaft from (250,110) to (430,560): direction (180,450) → 21.8° tilt, dx/dy = 0.4. Blade from (430,560) sweeping right: curve to (540,640) then (640,655). Blade direction from heel: (210,95) → 24° below horizontal. Bend angle: shaft direction (0.37,0.93), blade direction (0.91,0.41): dot = 0.337+0.381 = 0.718 → 44° bend. Acceptable-ish for stylization! And this stick: handle at top (250,110), heel at (430,560), blade extending right to (640,655).

Stick B mirrored: handle (550,110), heel (370,560), blade extending left to (160,655).

Do shafts cross? A: x = 250+0.4(y-110). B: x = 550-0.4(y-110). Equal: 0.8d=300 → d=375 → y=485, x=400. ✓ They cross at (400,485) — behind the owl's lower body. Then the blades: A's blade from (430,560) going right-down to (640,655); B's blade from (370,560) going left-down to (160,655). These blades are on opposite sides — good, they don't overlap (A's blade is on the right, B's on the left). But wait, A's shaft continues from the crossing point down-left... no, A's shaft at y=560 is at x=430 (right of center), and B's shaft at y=560 is at x=370. Fine.

Hmm, but the crossing at y=485 and the handles at y=110 means the X's upper part spans the owl's head region (owl head y 170-350). The handles at (250,110) and (550,110) — the owl head spans x 290-510, so the handles stick out on both sides of the head at the top. Actually at y=110, x=250 and 550 are outside the owl (which starts at y~170). So the handles are visible at the top-left and top-right. 

The blades at the bottom: (640,655) and (160,655) - outside the owl's width (owl bottom at y~520). Visible. 

The middle section of the sticks (y from ~350 to ~560) is hidden behind the owl's body. Good.

So this composition works. Let me now define the stick as a filled path (thicker, more logo-like) or as thick strokes. I'll use filled paths for a crisper look... Actually strokes are simpler and look fine with round caps. Let's do:

Stick shaft: <path d="M250,110 L430,560" stroke width 26, round cap, fill none>.
Blade: <path d="M430,555 Q470,620 560,640 L640,650" stroke width 34, round caps... hmm the transition: shaft ends at (430,560); blade starts at (430,555) curving down-right.

Let me define the blade as a single path with a curve then straight: 
M 424,548 C 448,606 500,634 560,642 L 645,650 — stroke-width 34, linecap round, linejoin round. Hmm, the start of the blade should overlap the shaft's end. Since the shaft ends at (430,560) with a round cap of radius 13, and the blade starts at (424,548) with a round cap of radius 17, they'll overlap nicely.

Actually, better: make the blade a filled polygon for the "flat blade" look, which reads more clearly as a hockey stick. Let me do a filled blade:

Blade (stick A, pointing right-down):
M 415,535
L 447,522   (top edge start? hmm)

Let me construct: the blade is a thick curved band. Centerline: from P0=(430,555) curving to P1=(560,642) to P2=(655,652). Thickness 32. I'll construct the filled outline manually:

Top edge: from (416,540) → curve to (556,626) → (655,636)
Bottom edge (return): from (655,668) → curve back to (566,660) → (444,570)... 

Let me define with a smooth approach: use a path with stroke but also add a "toe" — nah, keep strokes. Simpler and safe. I'll use two overlapping stroked paths per stick:

<g stroke="#1b3a5c" fill="none" stroke-linecap="round">
  <path d="M250,112 L432,558" stroke-width="27"/>
  <path d="M424,545 C452,608 505,637 566,644 L650,652" stroke-width="33"/>
</g>
Plus tape accents at the blade (light color stripes) and grip near the handle.

Hmm, the blade with stroke-width 33 and a curved heel will look like a hockey stick blade reasonably.

Let me also add a puck? Not required. Skip, or maybe the owl stands on a puck — the prompt doesn't ask. Keep focused: owl + sticks + name.

Now the owl. Colors: Let's pick a palette: deep navy (#123B63), teal/ice blue (#2E9BD6 or #4FC3F7), white (#F5FAFF), accent orange/amber (#F2A63B) for the beak/eyes? Owls: let's do a snowy owl / pygmy owl in ice blues with amber eyes. Colors:
- Body: navy #14395E
- Belly/face: light ice #E8F4FB
- Eyes: amber #FFB93E with dark pupils
- Beak: #FFB93E or darker #E08A1E
- Sticks: dark navy #0E2A47 with light blade tape? Let's make sticks wood-ish? For a modern logo, keep sticks navy with white/ice highlights.
- Wings: mid navy #1D4E7E or ice blue #2F86C8.

Text: "OWAYO EULERS" — navy, bold, letter-spaced. Maybe place it as two lines or one line: "OWAYO" bigger and "EULERS" below? Or single line "OWAYO EULERS". I'll do "OWAYO EULERS" in one line with bold sans, letter-spacing, plus maybe a thin divider. Use font-family="Arial Black, Arial, Helvetica, sans-serif" with font-weight bold — since fonts aren't guaranteed, that's a risk but acceptable; the user asked for no external resources, so system fonts are the only option. To be safe, keep the text reasonably sized with textLength? textLength could distort. I'll use a <text> with font-family list and font-weight 800. Maybe use letter-spacing and text-anchor middle.

Also add "griffin"? No.

Let me now write the owl in detail.

Owl geometry (front-facing, perched):
Center x = 400.
- Ear tufts: 
  Left: M 305,215 L 285,120 L 360,175 Z (a triangle). Hmm, let me make tufts as curved shapes:
  Left tuft: M 310,220 C 300,180 292,150 283,118 C 315,140 345,165 362,182 Z
  Right tuft: mirrored: M 490,220 C 500,180 508,150 517,118 C 485,140 455,165 438,182 Z

- Body/head outline: A shape like a rounded egg with a slightly pointed top:
  M 400,140 C 470,140 520,195 528,265 C 536,335 530,410 512,462 C 494,512 452,540 400,540 C 348,540 306,512 288,462 C 270,410 264,335 272,265 C 280,195 330,140 400,140 Z

  Check: the top at (400,140), sides out to x=528/272 at y~265-300, bottom at y=540. Width 256, height 400. Good.

- Facial disc (light): two circles overlapping in the head area:
  Left: circle cx=352 cy=270 r=76; Right: circle cx=448 cy=270 r=76. Fill light ice #E9F5FC. Plus maybe a heart-shaped facial area. Simpler: use a path or just two circles + a connecting shape. I'll draw a single path forming the owl's face plate (heart shape):
  M 400,352 C 350,352 300,330 292,272 C 285,215 330,182 372,192 C 388,196 396,205 400,212 C 404,205 412,196 428,192 C 470,182 515,215 508,272 C 500,330 450,352 400,352 Z
  Hmm that's a heart-ish/face plate. Then eyes on top.

- Eyes: 
  Outer ring (dark navy): circles cx=355,cy=268,r=52 and cx=445,cy=268,r=52.
  Iris (amber): r=40.
  Pupil (dark): r=20, cx same, maybe slightly offset.
  Highlight (white): small circle at (cx-14, cy-14) r=9.
  Actually for a fierce hockey look, maybe half-closed eyelids (angry brows). Let's add eyebrow shapes: dark angled shapes above the eyes to give a determined look:
  Left brow: M 300,222 L 372,240 L 366,258 L 296,244 Z? Hmm. Better: an angled lid over the top of each eye:
  Left lid: path M 303,250 C 315,215 350,205 385,215 L 385,240 C 355,232 325,240 303,262 Z — meh.

  Simpler fierce look: eyes as circles with an angled dark "brow" wedge overlapping the top-outer part of each eye. I'll do:
  Left brow: M 300,225 Q 350,205 392,228 L 392,250 Q 348,228 300,250 Z? 

  Let's instead draw the eyes as "angular" shapes: an owl with a V-shaped forehead marking. I'll include a "V" marking on the forehead in a lighter color between the eyes: M 400,250 L 385,200 L 400,215 L 415,200 Z — small.

  I think clean big round eyes with amber irises and dark brows will look good. Let me do brows as thick angled strokes:
  Left brow: <path d="M300,232 L382,214" stroke navy width 14 linecap round> — hmm that's above the eye, and the eye is at (355,268) r=52 → top of eye at y=216. So a brow line from (300,232) to (382,214) would cut across the eye top. Good for an angry look: it covers the top-outer part of the eye. Actually for "angry", the inner part should be lower: for the left eye, the inner side is toward x=400 (right side). Angry = inner lower. So left brow should go from outer-high to inner-low: from (300,220) to (385,245). Right brow mirrored: (500,220) to (415,245).

  Let me draw brows as filled wedges:
  Left brow: M 292,214 L 392,246 L 392,266 L 292,236 Z — a slanted band. Hmm, it would cover the eye's upper-left. But the eye circle spans x 303-407, y 216-320. The band from (292,214)→(392,246)→(392,266)→(292,236) covers a region... it will overlap the eye's top-left. But since the eye's outline ring is navy anyway, a navy band merges with it — fine, it'll look like an angry lid. But it might look odd. Alternative: draw the eyes as almond/angled shapes instead:

  Eye shape (left): a path like a rounded shape with an angled top edge:
  M 310,258 C 315,222 350,208 385,222 C 400,229 405,248 400,268 C 392,300 360,318 332,308 C 312,300 306,282 310,258 Z
  That's an oval tilted. Eh.

Let me keep it simpler and cuter-cool: big round eyes, white/ice face plate, dark navy ring, amber iris, black pupil with white glint, plus small dark "brow" triangles above the eyes pointing inward-down. I'll draw the brows as triangles that sit above the eye circles (not overlapping):
Left brow triangle: points (296,208), (388,240), (300,232)? A thin sliver. Hmm.

Alternative approach: Skip the brows; instead give the owl a determined look with a slight frown beak and strong ear tufts. That's safer. I'll add small dark "eyelid" arcs at the top of each eye as part of the eye design: a navy shape covering the top ~20% of each eye with a slanted lower edge:
Left: M 305,240 A 52,52 0 0 1 407,240 → arc across the top of the eye... but I want a slanted edge: path M 303,258 C 320,214 390,214 407,258 → hmm that's an arc following the top. Let me define the eyelid as: M 303,250 Q 355,205 407,250 Q 355,232 303,250 Z → a lens shape across the top of the eye with a slant? Not slanted.

Simplest angry lids: use a rotated rectangle? Let's do: for the left eye, a navy path: M 300,236 L 410,206 L 410,240 L 300,268 Z with clipping to the eye circle? Without clipping, the band would extend outside the eye circle over the face plate. If I keep the band within the eye's x-range and the face plate is light, a navy band across the top of the eye extending slightly beyond would look like a brow. That could work: it's a brow that overlaps the eye's top. Let me define left brow: 
path d="M 298,228 L 402,246 L 402,262 L 298,244 Z" — from (298,228) to (402,246): slope down to the right (inner side lower) ✓ angry. Thickness 16. It sits over the top-left of the eye. The eye circle: center (355,268) r=52 → topmost point (355,216). At x=298 (the circle's left extreme), y=268. So the brow at (298,228)-(298,244) is above/left of the circle's edge → over the face plate. Fine, it'll read as a brow. Actually it might look disconnected from the eye. Hmm, at x=355 the circle's top is y=216, and the brow at x=355 spans y≈237-253 → inside the circle, over the iris (iris r=40 → spans y 228-308). So the brow overlaps the iris top. Good, that's the angry lid look. At x=402 the circle's edge: dx=47, so y = 268 ± sqrt(52²-47²)= ±21.6 → y from 246 to 290. The brow at x=402 spans y 246-262 → inside the eye. Good. So the brow band goes from outside-upper-left into the eye's right-inner region. Looks like a diagonal lid. It should read fine.

Hmm, this is getting complex but let's go. Actually, maybe simpler and cleaner: draw the eyes with a "fierce" look by making the top of each eye a straight slanted edge — i.e., draw the eye as a shape: circle but with the top cut diagonally. I can do this with a path:

Left eye white/sclera... owls don't show sclera. Design: 
1. Eye base: circle r=52 fill #0E2A47 (navy ring/dark)
2. Iris: circle r=41 fill amber
3. Pupil: circle r=19 fill #0E2A47
4. Glint: circle r=8 fill white at offset (-13,-13)
5. Lid: path over the top: for the left eye: M 303,252 A 52,52 0 0 1 407,252 L 407,252 ... plus slant. Let me define the lid as a path that covers the top of the circle with a slanted bottom edge:
   Start at the circle's left point (303,268), arc up over the top to the circle's right point (407,268) (that's the top half), then a straight line back from (407,268) to (303,268)?? That covers the whole top half. To make it slanted, instead: arc from (303,258) over the top to (407,282)?? Points must be on the circle: at x=303 the circle only has y=268. Let me parametrize the circle: center (355,268), r=52. Angle 180° = (303,268); 90° (top) = (355,216); 0° = (407,268); Let's use the lid covering from angle 190° to angle 340°? Hmm.

   Use: lid path = M 305,247 A 52 52 0 0 1 404,240 L 404,252 Q 355,268 305,259 Z — I'd need the arc endpoints on the circle. Let's compute points at angles: Using standard math angle measured from center with y up... in SVG y is down, so let's define point(θ) = (355 + 52 cos θ, 268 - 52 sin θ) with θ in degrees, θ=90 → top.
   θ=160°: (355-48.9, 268-17.7) = (306.1, 250.3)
   θ=20°: (355+48.9, 268-17.7) = (403.9, 250.3)
   For a slanted lid, I want the arc from θ=170° to θ=45°... The lid's lower edge is a slanted chord. Let's do: arc from θ=168° (left, near horizontal) over the top to θ=30° (right), then a straight line from that point back to the start: 
   θ=168°: (355+52*cos168, 268-52*sin168) = (355-50.9, 268-10.8) = (304.1, 257.2)
   θ=30°: (355+45.0, 268-26) = (400, 242)
   Chord from (400,242) to (304.1,257.2): slanted (right side higher? y=242 at right, 257 at left → the right/inner side is HIGHER, which gives a "sad/worried" look for the left eye? For angry, the inner (right for left eye) should be LOWER. So I want the chord's right end lower: use θ=168° on the left and θ=10° on the right: θ=10°: (355+51.2, 268-9) = (406.2, 259). Chord from (304.1,257.2) to (406.2,259) — nearly horizontal. Hmm, for a slant I need a bigger asymmetry: left at θ=150° → (355-45, 268-26) = (310, 242); right at θ=20° → (403.9, 250.3). Chord from (310,242) to (403.9,250.3): right end lower by 8 → slight angry slant ✓. And the arc from (310,242) over the top to (403.9,250.3) covers most of the top of the eye. Hmm, but if the lid covers from θ=150 to θ=20 the chord passes near the center-ish? The chord from (310,242) to (404,250) — the eye center (355,268) is below the chord (distance ~24). So the lid covers the top ~... it covers from the chord upward: that's a bit less than half. Fine, that's a nice "focused" lid.

   Lid path: M 310,242 A 52,52 0 0 1 403.9,250.3 L 310,242 Z — wait, the arc from (310,242) to (404,250.3) going over the top: sweep flag? In SVG, for the arc to go over the top (counterclockwise in screen terms from left point up over to the right point)... Let's think: starting at (310,242) [upper-left], ending at (404,250.3) [upper-right]. Going over the top means passing through (355,216). In SVG coordinates, moving from upper-left up over the top and down to the right = clockwise? Let's see: screen: left point → top point → right point. Direction of travel: from left going right and up, then right and down. That's clockwise (in standard screen orientation with y down, clockwise means... consider a clock: 9 o'clock → 12 o'clock → 3 o'clock is clockwise ✓). So sweep-flag=1 (SVG sweep=1 means the arc is drawn in the "positive angle direction" = clockwise in the standard SVG coordinate system where y is down). Yes, sweep-flag=1 gives clockwise. So: A 52,52 0 0 1 403.9,250.3 then Z closes with a straight line back to (310,242). The large-arc-flag: the arc over the top spans from θ=150° to θ=20°, going clockwise (decreasing θ) = 130° of arc < 180 → large-arc-flag=0. 

   Then the lid shape (chord + arc) is the region above the chord — filled navy. Then I should draw the lid AFTER the iris/pupil so it covers them. And the amber iris (r=41) top would be covered. Good.

Hmm, but this adds complexity and risk. I'll include it but keep it simple: I'll draw the eye as: navy circle (r=52), amber circle (r=41), navy pupil (r=18), white glint, then the lid path (navy) on top. Actually if the lid is navy and the ring is navy, the merged shape looks like an almond eye with a slanted top. Good.

Simpler alternative that definitely looks good: skip lids, add "V" brow marks on the forehead in a lighter tone. I'll include the lids — they add character. Actually, risk: if the lid geometry is slightly off it might look weird but not broken. Let's keep it.

- Beak: centered at (400, 300)-ish. The eyes are at y=268 with r=52, so they span y 216-320, x 303-407 and 393-497. The beak should be between/below the eyes: at (400, 330) downward. Beak shape: M 400,318 L 424,340 L 400,392 L 376,340 Z (a diamond/kite). Fill amber-dark #E2952B with a darker outline. Hmm, the beak tip pointing down. Let's do: M 378,332 Q 400,318 422,332 L 400,388 Z — a triangle with a rounded top. Good.

- Belly: light ice shape with feather chevrons:
  Belly path: M 400,360 C 350,360 320,395 320,440 C 320,490 355,522 400,522 C 445,522 480,490 480,440 C 480,395 450,360 400,360 Z — an oval from y=360 to 522, x 320-480. But the face plate covers down to y~352, so the belly starts right below. Maybe merge: make the face plate and belly one continuous light region? Typical owl logo: light face + light belly with the dark body around. I'll make the light region a single path covering the face and chest:

  Light region: M 400,186 C 340,186 292,220 288,275 C 284,330 310,360 320,395 C 305,430 312,480 340,510 C 362,532 438,532 460,510 C 488,480 495,430 480,395 C 490,360 516,330 512,275 C 508,220 460,186 400,186 Z — complicated. 

  Let me simplify: face plate = two overlapping circles (as a path or just two <circle> elements with the same fill, drawn adjacent). Two circles: (352,272) r=74 and (448,272) r=74 → spans x 278-522, y 198-346. The body spans x 272-528 at that height, so the face plate nearly fills the head width — that's fine (like a snowy owl face). But then the body outline's navy shows only as a thin border. Maybe reduce the face circles to r=66: (356,274) r=66 → x 290-422; (444,274) r=66 → x 378-510. Combined: x 290-510, y 208-340. Body at y=274 spans about x 268-532. So a ~22px navy border. Good.

  Belly: ellipse cx=400 cy=440 rx=88 ry=82 → x 312-488, y 358-522. The body's bottom at y=540 with x range... at y=500 the body is maybe x 300-500. So the belly ellipse leaves a navy border. Good.

  Feather chevrons on the belly: a few V shapes in a mid tone (#C9E4F5): 
  e.g., M 350,410 L 375,430 L 400,410 L 425,430 L 450,410 (stroke, width 7, no fill, linecap round, linejoin round) and repeat at y+40, y+80? Let's place 3 rows: y=412, 452, 492 with decreasing width. Clip? The chevrons should stay inside the belly ellipse. At y=492, the ellipse half-width = 88*sqrt(1-((492-440)/82)²) = 88*sqrt(1-0.402)= 88*0.773=68 → x from 332 to 468. So chevrons at y=492 spanning x 360-440 fit. Good.

  Let me define chevron rows as paths:
  Row1 (y base 405): M 344,398 L 372,420 L 400,398 L 428,420 L 456,398 → hmm the V shapes point down: from (344,398) down to (372,420) up to (400,398) down to (428,420) up to (456,398). Yes, a zigzag = feather row. Stroke #A9D6EE width 8, fill none, round joins.
  Row2 (y+42): M 340,440 L 370,462 L 400,440 L 430,462 L 460,440
  Row3 (y+84): M 352,482 L 376,500 L 400,482 L 424,500 L 448,482

  Check row3 against the belly ellipse at y=500: half-width 88*sqrt(1-(60/82)^2)=88*sqrt(1-0.535)=88*0.682=60 → x 340-460. The chevron endpoints at 352 and 448 with y=482 (half-width at 482: 88*sqrt(1-(42/82)²)=88*sqrt(1-0.262)=88*0.859=75.6 → x 324-476 ✓). Fine.

- Wings: darker shapes on both sides of the body:
  Left wing: M 292,300 C 268,360 268,440 292,492 C 306,516 330,528 344,520 C 330,470 328,380 340,330 C 328,300 306,286 292,300 Z — hmm, the wing should hug the body's left edge. The body's left edge: at y=300, x≈268; at y=460, x≈285; bottom at (400,540).
  Let me define the left wing as a crescent along the body's left edge:
  M 274,286 C 258,340 258,430 282,486 C 296,516 322,534 340,528 C 320,486 312,400 318,340 C 320,312 300,272 274,286 Z
  Roughly: outer edge follows the body's left contour (slightly inside), inner edge curves. Fill: a mid tone like #1D5A93 (lighter navy) so it's visible against the navy body. Plus 3 feather lines.

  Mirror for the right wing: reflect x → 800-x.
  Right wing: M 526,286 C 542,340 542,430 518,486 C 504,516 478,534 460,528 C 480,486 488,400 482,340 C 480,312 500,272 526,286 Z

  Feather detail lines on wings: short strokes.

- Ear tufts should be behind the head (drawn before the body) so they look attached: draw tufts first, then the body on top.

- Feet/talons gripping the stick? The sticks are behind. Maybe skip talons for cleanliness, or add two small talons at the bottom of the body resting on a horizontal element. Since the sticks are behind and cross below, the owl can just sit. I'll skip the feet, or add simple feet at the bottom of the belly: two small amber shapes at (370,530) and (430,530) with 3 toes each. Let's add small feet for charm:
  Left foot: M 356,522 L 356,540 ... eh. I'll add simple talon shapes:
  <path d="M 352,520 q -6,18 4,26 q 8,-8 10,-26 z"/> hmm. Let's do: three toe shapes as rounded rects rotated. Simpler: two amber "feet" as paths:
  Left foot: M 348,516 C 340,534 344,548 356,550 C 366,552 374,544 376,532 C 378,522 372,514 364,512 Z — a blob. Plus toe lines.
  I think I'll include simple feet with 3 toes each using small ellipses:
  Left foot toes: ellipse at (350,532) rx 9 ry 14; (368,538) rx 9 ry 15; (386,532) rx 9 ry 14 — rotated? Just place three rounded shapes. Hmm, this may look messy. 

  Decision: Add a simple amber beak + amber "feet" hidden? I'll add feet as small three-toed shapes:
  Left foot: <path d="M 344,514 C 336,530 338,546 350,550 C 360,553 372,548 378,538 L 392,548 L 396,538 L 382,528 C 384,520 380,512 372,510 Z"/> — too fiddly.

  Let me skip feet entirely. The owl body bottom at y=540, and I can put the sticks' crossing below. Actually, having the owl "perched" on nothing is fine for a logo.

Alternatively the owl could be holding a stick with a wing? Too complex.

- Text: 
  "OWAYO" large + "EULERS"? The team name is "Owayo Eulers". I'll render "OWAYO EULERS" on one line at the bottom, y≈760, font-size 76, bold, letter-spacing 4, fill navy, centered at x=400. Total width estimate: 13 characters at ~0.62*76 = 47 → 610 + letter-spacing 13*4=52 → ~660. Fits in 800. Good. Maybe put a thin line/divider or small puck dots on either side. Let's add two small ice-blue diamonds at the sides of the text? Keep simple: maybe a subtle underline swoosh. I'll add a thin horizontal bar under the text in amber? Might look nice: a rect from (200,790) to (600,798) in amber? Hmm. Or nothing.

Let me finalize the viewBox: 0 0 800 860. Elements: tufts from y=110, sticks from y=110, blades to y≈670, text baseline at y≈770.

Wait, the blade tips at (650,652) and (150,652) — and the text at y=770 spanning x 70-730. OK, no overlap.

Let me now recompute stick positions with the owl's final size: owl spans x 268-532, y 110(tuft tip)-540. Sticks: 
Stick A: handle top-left (150,130)? But then the shaft must cross the center and the heel be at bottom-right (600,600) with the blade sweeping right. Let's reconsider: I earlier computed a good configuration:
Stick A: shaft from (250,112) to (432,558) [tilt ~21.8°], blade curving to (650,652).
Stick B: shaft from (550,112) to (368,558), blade curving to (150,652).
They cross at (400,485). Hmm, at y=485 the owl's body: at y=485 the body spans x ~290-510, so the crossing is hidden behind the owl's belly. The shafts emerge: stick A's shaft at the top (250,112) — is that outside the owl? At y=112 the owl is just the tufts (left tuft tip around (283,118)). So the shaft top at (250,112) is outside to the left ✓. Stick A's shaft at y=300: x = 250+0.4*(300-112) = 250+75 = 325 → that's inside the owl (hidden) ✓. Good.

Blade: stick A's blade from around (432,558) sweeping right-down to (650,652): at (550,640) etc. Outside the owl's lower right ✓. But hmm: stick A's shaft descends toward the center-bottom and then the blade sweeps outward-right, crossing under the owl's body region between x 432-500 at y 558-600 — below the owl's bottom (540) ✓ visible. Good.

Now the visual: the X crossing at (400,485) is hidden behind the owl, and the blades cross... stick A's blade goes right, stick B's blade goes left — no crossing of blades. Fine. The visible parts: two shafts entering from the top corners (behind the head), emerging at the bottom, and two blades sweeping out to the bottom-left and bottom-right. It'll read as crossed sticks behind an owl. 

Hmm, but the handles at the top (250,112) and (550,112) with the tufts nearby (tufts at x 283-360 and 440-517, y 118-220) — the handle at (250,112) is just left of the left tuft. Might look cluttered. Let me move the handles wider: (200,120) and (600,120), and make the shafts steeper? If the handle is at (200,120) and the heel at (432,558): direction (232,438) → tilt 27.9°, dx/dy = 0.53. Then stick B: (600,120) → (368,558). Crossing: A: x=200+0.53(y-120); B: x=600-0.53(y-120); equal: 1.06d=400 → d=377 → y=497, x=399.7 ✓. Crossing at (400,497) — behind the owl's lower belly ✓.

Then the blade of A starts at the heel (432,558). Let's define the blade path: from (424,545) curve C (452,606) (505,635) (566,642) L (652,650). Hmm let me make the blade bigger/bolder: heel at (432,558), blade extends to about (660,660), length ~230. Good, prominent.

Alternatively simpler: put the blades pointing outward more horizontally at the bottom. Let's define the blade centerline for stick A: start (430,556) → curve down-right → (520,624) → then nearly straight to (665,652). Using a stroked path: "M 428,548 C 450,600 486,622 530,630 L 660,650" with stroke-width 34, round caps.

Hmm, wait: The shaft of stick A goes down-right at 28°, ending at (432,558). The blade then curves to go right at ~12°. The bend is ~16°+... shaft direction (0.47,0.88) at the end; blade initial direction: from (428,548) toward the control point (450,600): (22,52) → (0.39,0.92)?? That's continuing almost straight! Because the curve starts tangent to the direction toward the first control point. I need the blade to bend sharply. So the control point should be positioned to make the curve turn. Let me use a Q curve: "M 424,540 Q 470,620 560,636 L 665,648" — tangent at the start toward (470,620): (46,80) → still downward-ish. Hmm. The tangent at the start of a quadratic curve is along the direction to the control point. To make the blade bend from "down-right at 28°" to "right at ~10°", the turn is only ~18° anyway! Because the shaft is nearly vertical (28° from vertical) and the blade is nearly horizontal — the angle between them is 62°, which IS a good hockey stick bend (real ~90°, stylized 62° is fine). The issue is only whether the curve looks smooth. With the shaft ending at (432,558) direction (0.47,0.88) and the blade's initial tangent (0.39,0.92) — those are nearly identical, meaning the transition is smooth but the blade initially continues downward then bends right. That's exactly what a hockey stick's heel looks like? A hockey stick: the shaft ends and the blade turns ~90°. If my blade's initial tangent continues down and then bends right to horizontal, the total bend is from 28°-from-vertical to ~horizontal = 62° bend spread over the curve. It'll look like a nice curved heel. Actually yes, that's good — hockey stick blades have a curved heel!

But hold on: the blade should be nearly perpendicular to the shaft near the heel for the classic look. My version has a smooth J-curve. I think it will read fine as a hockey stick, especially with the wide flat blade. Let me make the blade more distinct: make the blade a filled shape (flat, wide) rather than a round stroke, so it clearly reads as a blade:

Blade A (filled): 
Start at the heel top: (416,528) → the top edge goes right-down: C (470,600) (520,622) → (600,628) → toe top (668,634); then the toe end: down to (668,662); then back along the bottom edge: L (600,660) → C (520,656) (452,624) (410,556) → close to the start.
Hmm, I need to be careful that the shape closes nicely around the shaft.

Let me define the blade as a stroked path with a large width but also make the toe blunt with a "square" cap? Use stroke-linecap="round" and a thick width (40) for the blade and a thinner shaft (26). The blade will look like a rounded bar — acceptable, reads as a blade especially with tape stripes.

Actually here's a cleaner idea: give the blade a slight taper by drawing a filled shape with explicit points. Let me carefully construct blade A as a filled path:

Points (blade A, pointing right, slightly down):
- Heel top-left: (410,520)
- Top edge curve: C 448,586 500,612 566,618 → then line to toe top (672,626)
- Toe: line down to (674,660) (toe face, vertical-ish)
- Bottom edge back: from (674,660) line to (566,652) then C 500,646 452,616 430,556? then close to (410,520)? Hmm, the "top edge" and "bottom edge" separation should be ~34-38 units of thickness measured perpendicular. At the toe: top (672,626) and bottom (674,660) → thickness 34 ✓. At the heel: the shape near (410,520)-(430,556) is the transition into the shaft; the shaft is 26 wide and ends at (432,558) center... 

This is getting messy. Let me simplify the whole stick design: draw the stick as a filled path in LOCAL coordinates and place it with a transform. Local design:

Stick local (origin at the heel junction, shaft going up):
- Shaft: rectangle from (-13,-320) to (13,10), i.e., x∈[-13,13], y∈[-320,10].
- Blade: a filled path from the heel curving right:
  M -13,0 L 13,0 L 13,8 C 16,34 34,48 62,52 L 152,60 C 166,61 174,53 174,42 L 174,32 C 174,22 166,15 155,14 L 66,6 C 34,2 18,-8 13,-... 

hmm. Let me define the blade centerline locally: from (0,4) curving to (0,30) then to (60,52) then straight to (160,60). Thickness 36.

Filled outline (going clockwise): 
Start top-left of heel: (-18,0) → along the top/outer side: the outer side of the blade is the "bottom-left" side... ugh, orientation.

OK, decision: use strokes. Strokes are robust, look clean, and with round caps/joins read well as a modern logo. I'll use:
- shaft: <path d="..." stroke-width="26" stroke-linecap="round"/>
- blade: <path d="..." stroke-width="38" stroke-linecap="round"/> — thicker than the shaft so the blade reads as wider.
- Plus tape stripes on the blade: 3 short strokes across the blade in a light color, stroke-width 8.

Also I can make the blade even more blade-like: use two parallel strokes? No. Fine, go with strokes.

Final stick A definition (global coords):
shaft: M 200,120 L 432,556  (stroke-width 26, cap round)
blade: M 428,545 Q 452,606 512,624 L 648,646 (stroke-width 38, cap round, join round)

Wait, the blade path's start (428,545) is above the shaft's end (432,556) — good overlap.

Let me check the blade's end: (648,646) with a 38-wide round cap → extends to about (667,649). Total blade from the heel (~430,550) to (648,646) — length ~236. Good.

Stick B (mirror about x=400): 
shaft: M 600,120 L 368,556
blade: M 372,545 Q 348,606 288,624 L 152,646

Now, should the sticks be behind the owl? Yes: draw the sticks first, then the owl on top. But the blades at the bottom are outside the owl's silhouette, so they'll be visible. The shafts' visible portions: the top parts (from y=120 to where the owl begins) and... let's check stick A's shaft visibility: the owl's body left edge at y=300 is x≈268; stick A's shaft at y=300 is at x = 200+0.53*180 = 296 → inside the owl (hidden). At y=200: x = 200+0.53*80 = 242; the owl at y=200: the body's edge near x≈310 (upper body) and the tuft region 283-360. So x=242 is outside ✓ visible. So stick A's shaft is visible from (200,120) down to about y≈230ish, then goes behind the head/tuft. Good — it looks like the sticks are behind the owl.

Hmm, one concern: the shaft disappearing behind the owl's head then reappearing at the bottom might look odd, but it's the standard "mascot in front of crossed sticks" look. Fine.

Now colors and structure. Also add a subtle "no background" — I'll not include any background rect. Maybe include a comment that the background is transparent.

Let me also consider adding a puck under the owl? Not requested; skip.

Text: use two-tone: "OWAYO" in navy, "EULERS" in navy too? Or "OWAYO" navy + "EULERS" ice-blue with navy stroke. Let's do a single line: 
<text x="400" y="778" text-anchor="middle" font-family="'Arial Black','Helvetica Neue',Arial,sans-serif" font-size="72" font-weight="900" letter-spacing="3" fill="#123A5F">OWAYO EULERS</text>
Hmm, "Arial Black" with font-weight 900 — fine. Width check: Arial Black average char width ~0.72em for caps → 13 chars * 0.72*72 = 674 + spacing 12*3=36 → 710. Tight but fits in 800 (x from 45 to 755). Maybe reduce font-size to 66 → ~650. Safer. Or split into two lines:
"OWAYO" at y=740 (font-size 84) and "EULERS" at y=800 (font-size 54, letter-spacing 8)? That's a nice lockup. Let's do that? Hmm, a single line is cleaner. I'll do one line at font-size 64, letter-spacing 4, and add small accent diamonds/puck dots at both ends.

Actually, let me do a two-part lockup for style: 
Line 1: "OWAYO" big (font-size 88, navy, letter-spacing 6) at y=730.
Line 2: "EULERS" (font-size 46, ice-blue with navy... ) at y=784, letter-spacing 14.
Hmm, that might look nice: "OWAYO" over "EULERS" centered. But the total height goes to 800 → viewBox 0 0 800 840.

I'll go with a single line, simpler and safe: "OWAYO EULERS" font-size 66. Plus a thin amber bar underneath from x=190 to 610 at y=796, height 8, rounded. Actually, let me add a subtle underline: <rect x="170" y="792" width="460" height="10" rx="5" fill="#F2A63B"/>. Hmm, is it needed? It adds a finished look. I'll include it maybe as two short amber bars flanking. Let me just do a simple underline bar in ice blue... I'll include a single amber bar under the text.

Let me reconsider the viewBox height: elements: tufts 110, sticks 120-667, text baseline ~770, bar ~790-800. So viewBox="0 0 800 830".

Let me write the final SVG.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 830" width="800" height="830" role="img" aria-label="Logo der Owayo Eulers: eine Eule vor gekreuzten Eishockeyschlägern">
  <title>Owayo Eulers</title>
  <defs>
    ... maybe gradients? Keep flat (no gradients needed, but allowed). I'll use flat colors for a clean logo look.
  </defs>
  
  <!-- Sticks -->
  <g fill="none" stroke="#12395F" stroke-linecap="round" stroke-linejoin="round">
    <!-- left-hand stick (blade points right) -->
    <path d="M200,120 L432,556" stroke-width="26"/>
    <path d="M428,545 Q452,606 512,624 L648,646" stroke-width="38"/>
    <!-- right-hand stick -->
    <path d="M600,120 L368,556" stroke-width="26"/>
    <path d="M372,545 Q348,606 288,624 L152,646" stroke-width="38"/>
  </g>
  <!-- tape / grip accents -->
  ...
```

Hmm wait: "M428,545 Q452,606 512,624 L648,646" — the L after Q creates a corner at (512,624) with the join; direction changes from tangent-at-end-of-Q (toward (512,624) from control (452,606): (60,18) → 17° below horizontal) to (136,22) → 9°. Small corner, fine.

Tape stripes on the blade: for stick A's blade, place 3 short strokes perpendicular to the blade near the toe. The blade near (600,638) direction ~(1,0.16); perpendicular ≈ (-0.16,1). Stripes: from (600-?..). Let's define stripes as short strokes crossing the blade: at x=560: blade centerline point ~(560,630)? Let me compute the blade's centerline for the L segment: from (512,624) to (648,646): parametrize. Points at t: (512+136t, 624+22t). At t=0.3: (553, 630.6); t=0.6: (594, 637); t=0.9: (634, 644).
Stripe: a short segment perpendicular to the blade, length ~34 (blade width 38): direction (−0.16, 0.986)*34/2 = (-5.4, 33.5)/... perpendicular unit ≈ (-0.159, 0.987). Half-length 15: offset (±(-2.4), ±14.8). So a stripe at t=0.3: from (553+2.4, 630.6-14.8) = (555, 616) to (553-2.4, 630.6+14.8) = (551, 645). Use stroke-width 9, light ice color #E8F4FB. Similarly at t=0.6: center (594,637): from (596.4,622) to (591.6,652). Hmm these are nearly vertical lines — they'd look like tape wraps ✓.

Actually, maybe simpler: put the tape only on the toe end: one wide stripe. Or use a white "grip" on the shaft near the handle. Let me add:
- Grip tape on the shaft near the top: 3 short perpendicular strokes on stick A's shaft near (230,175) and stick B's near (570,175). Stick A shaft direction: (232,436) normalized (0.47,0.884); perpendicular (−0.884,0.47). A stripe centered at point P on the shaft with half-length 16: from P+16*(0.884,-0.47) to P−16*(0.884,-0.47) → offset (14.1,-7.5). At P=(240,190): stripe from (254,182.5) to (226,197.5). Another at P=(262,232): from (276,224.5) to (248,239.5). Another at P=(284,273): from (298,265.5) to (270,280.5). These would be partially hidden by the owl. Hmm, the owl's head starts around y=200. So the grip at y=190-280 is mostly hidden. Let me place the grips higher: P=(212,152), (232,190)... Actually the visible shaft is from (200,120) to about (245,200). Put two grip stripes at P=(215,160) and (232,190)? Only one would be visible. 

Simplify: skip the shaft grips; add a light "tape" band near each blade toe: one stripe at the toe of each blade, in ice blue. And maybe a small dark outline... Let's add tape stripes: two per blade near the toe. Actually let me skip tape entirely for cleanliness and instead make the blade a lighter color (ice blue) than the shaft (navy)? That could look nice: navy shafts with ice-blue blades? Hmm, inconsistent. 

Alternative: make the sticks white/ice with navy outline? Let's keep it simple: sticks in navy #12395F, blades with a couple of ice-blue tape stripes near the toe. I'll add them; it's a nice detail.

Now let's write the owl.

Order of drawing:
1. Sticks (behind).
2. Ear tufts (behind head).
3. Body (navy).
4. Wings (mid navy, on top of the body edges).
5. Face plate (two circles, ice).
6. Belly (ellipse, ice) + chevrons.
7. Eyes (navy circle, amber iris, pupil, glint, lid).
8. Beak (amber).
9. Maybe a small forehead marking.
10. Text + bar.

Colors:
- navy dark: #10314F (body outline / sticks)
- body navy: #17466F? Let's define: body #164A76? I want good contrast with the ice face.
  Let me use:
  --navy: #0F3A5F (main body)
  --navy-dark: #0A2740 (eyes, sticks, outlines)
  --wing: #1B5C8C (wings, lighter blue)
  --ice: #EAF6FC (face, belly)
  --ice-mid: #BFE2F5 (chevrons)
  --amber: #F5A623 (beak, eyes iris)
  --amber-dark: #D9821A

Actually for eyes: white sclera would be more striking? Snowy owls have yellow eyes. Amber iris with a dark pupil and a white glint works.

Hmm, maybe make the eyes white/ice with dark pupils for a fiercer look? Let's do: eye outer ring navy-dark (r=54), iris amber (r=42), pupil navy-dark (r=19), glint white (r=9). Plus lid.

Let me write the body path carefully:

Body: 
M 400,148
C 462,148 508,186 522,246
C 534,298 534,372 524,428
C 514,486 470,540 400,540
C 330,540 286,486 276,428
C 266,372 266,298 278,246
C 292,186 338,148 400,148 Z

Check symmetry: left/right control points mirrored about 400 ✓ (522↔278, 534↔266, 524↔276, 470↔330, 508↔292, 462↔338). Good. The shape: top at (400,148), widest around x 266-534 at y~350, bottom rounded at y=540. Good.

Ear tufts: 
Left tuft: M 316,208 C 300,178 288,146 280,112 C 312,128 344,152 366,178 C 348,188 330,196 316,208 Z
Hmm, let me make it a pointed tuft: apex at (272,108):
Left tuft: M 330,196 C 312,176 292,146 272,106 C 300,120 336,146 362,174 C 352,182 340,188 330,196 Z
The tuft's base is attached around (330,196)-(362,174) inside the head ✓, apex at (272,106) ✓.
Right tuft (mirror x→800-x): M 470,196 C 488,176 508,146 528,106 C 500,120 464,146 438,174 C 448,182 460,188 470,196 Z

The tufts are drawn in navy (same as body or slightly darker). Use the same navy so they merge; drawn before the body so the body covers the base.

Face plate: two circles: (354,272) r=68 and (446,272) r=68 → combined x 286-514, y 204-340. The body at y=272: from the path, the left edge is around x≈270 → so the face plate's left edge at 286 leaves a 16px navy border ✓. Top of the face plate at y=204; the head top is at 148 → a big navy forehead ✓ good.

Hmm, but two overlapping circles create a visible "seam"? With the same fill color and no stroke, overlapping circles of the same color render seamlessly (no opacity issue) ✓. But if there's a stroke, it would show. I'll use fill only, no stroke. Actually I might want a subtle outline around the whole logo? Let's not use strokes on the face.

But wait: the eyes at (354,272) and (446,272) with r=54 → the eyes span x 300-408 and 392-500; the face plate spans 286-514 ✓ eyes fit inside with a margin of ~14. Good. And vertically: eyes y 218-326; the face plate y 204-340 ✓.

The eyes are close together (centers 92 apart, r=54 each → they overlap by 16!). Overlapping eyes look bad. Let's separate: eye centers at (348,272) and (452,272), r=50 → they span 298-398 and 402-502 → gap of 4 between them ✓. Face plate circles at (352,272) r=70 and (448,272) r=70 → span 282-522 and 378-518. Hmm, the face plate would then extend to x=522 while the body at y=272 goes to ~532 → only a 10px border. Let me use face r=66 at (352,272) and (448,272): span 286-518. Body edge ~532 → 14px border ✓.

Eyes: r=50 at (348,272) and (452,272). Iris r=38, pupil r=17, glint r=8 at (348-13, 272-13)=(335,259) and (439,259).

Lids (angry): for the left eye, covering the top with a slanted lower edge, lower on the inner (right) side. Circle: center (348,272), r=50. Points at angle θ (measured with y up): point = (348+50cosθ, 272-50sinθ).
Left lid: from θ=155° → (348-45.3, 272-21.1) = (302.7, 250.9) over the top to θ=25° → (348+45.3, 272-21.1)=(393.3,250.9). That's symmetric (horizontal chord). For a slant, use θ=155° on the left (y=250.9) and θ=40° on the right → (348+38.3, 272-32.1) = (386.3, 239.9) — that's HIGHER (smaller y) on the right/inner side → that gives the "sad" look. I need the inner side LOWER: so the right end should be at a smaller θ... θ=10° → (348+49.2, 272-8.7) = (397.2, 263.3). And the left end at θ=160° → (348-47, 272-17.1) = (301, 254.9). So the chord from (301,254.9) to (397.2,263.3): the right end is lower by 8.4 ✓ angry (inner-lower). The arc from (301,254.9) over the top (θ=160° → 90° → 10°) is 150° of arc → large-arc-flag=0? 150 < 180 → 0. Direction: from θ=160 decreasing to θ=10 is clockwise on screen? Let's verify: θ=160 is upper-left, θ=90 is top, θ=10 is right-slightly-up. Going upper-left → top → right = clockwise ✓ sweep-flag=1.

Left lid path: M 301,254.9 A 50,50 0 0 1 397.2,263.3 Z — closes with a straight line back to the start. Wait: does Z close from (397.2,263.3) to (301,254.9)? Yes, straight line ✓. And the fill will be the region bounded by the arc (over the top) and the chord. ✓

Right lid (mirror about x=400): M 499,254.9 A 50,50 0 0 0 402.8,263.3 Z — mirror: the arc goes from the upper-right over the top to the left, which is counterclockwise → sweep-flag=0. Endpoints: (499,254.9) and (402.8,263.3) ✓.

Hmm wait, mirroring the left lid: the left lid's arc has sweep=1 (clockwise from left to right over the top). Mirrored, going from right to left over the top = counterclockwise → sweep=0 ✓.

But careful: the lids are navy (#0A2740) same as the eye ring, so they merge into a nice almond/angled eye shape ✓.

Now, is the lid too aggressive? The lid covers the top portion from the chord up. The iris (r=38) top is at y=234; the chord at the eye center x=348 is y≈259 → so the lid covers the iris from 234 down... no: the lid covers ABOVE the chord (y < chord y). The iris spans y 234-310. The lid covers the iris's part above the chord → from 234 to ~259 in the middle. So the top ~25px of the iris is covered. Combined with the amber iris visible below → looks like a focused/half-lidded eye ✓.

Beak: at (400, 320)-ish. Between the eyes: the eyes' inner edges at x=398 and 402, y range 222-322. The beak should sit below the eyes' meeting point: place the beak top at y=300, tip at y=372? But the face plate's bottom is at y≈338 (circle bottom at 272+66=338). So the beak from y=300 to 360 would extend below the face plate onto the navy body. That's OK (the beak is amber, visible on navy). Hmm, aesthetically the beak usually sits within the face disc. Let's set: beak from (400,296) top to (400,356) tip, width ±26 at the top.
Beak path: M 374,300 C 384,288 416,288 426,300 L 400,358 Z — a triangle with a curved top. Fill amber #F5A623, plus a darker lower-half? Add a small highlight line? Let's add a darker outline: draw a slightly larger navy shape behind? Or just fill amber with a navy stroke of width 4. Let's do: <path d="..." fill="#F5A623" stroke="#0A2740" stroke-width="4" stroke-linejoin="round"/>. Hmm, mixing stroked and unstroked is fine.

Actually for consistency, I'll give the beak a navy stroke of 5.

Also add nostrils? Skip.

Wings: Let me define the left wing to sit along the body's left side, from the shoulder (y≈300) down to the bottom (y≈500):
Body's left edge: from the path: at y=300, x≈268; at y=420, x≈277 (approx from the curve C 514,486... let me estimate: the left contour points: (278,246) → C (266,298) (266,372) (276,428) → then C (286,486) (330,540) (400,540). So the left edge: at y=246 x=278; y=300 x≈268; y=372 x≈266; y=428 x=276; then curving in toward the bottom: at y=486 x≈286+, at y=520 x≈330ish.

Left wing shape: outer edge slightly inside the body's left contour, inner edge curving up-right toward the shoulder:
M 292,282 
C 272,330 268,400 278,452
C 284,486 302,516 328,528
C 322,470 320,380 330,320
C 332,300 314,268 292,282 Z
Let me sanity check this shape: starts at (292,282) [upper area, near the body's left edge], goes down along a curve to (278,452), then to (328,528) [bottom-left area], then the inner edge goes back up: (322,470) (320,380) (330,320), then closes to (292,282). The wing's width: at y=400, the outer edge is x≈268 and the inner edge x≈321 → width ~53. OK. Fill: #1B5C8C (lighter blue) with navy feather lines.

Wing feather lines (navy strokes): 3 short curved lines inside the wing:
M 290,400 C 300,420 306,440 306,458
M 300,352 C 310,378 314,404 313,428
Hmm, these should be inside the wing region. The wing spans x 268-330 at various y. Let's add 2 lines:
M 296,340 C 304,376 306,412 302,448
M 288,392 C 292,424 296,452 304,478? 
Let me keep it simple: 2 curved navy lines per wing, stroke-width 6, opacity 1, color #0A2740.

Right wing (mirror x→800-x):
M 508,282 C 528,330 532,400 522,452 C 516,486 498,516 472,528 C 478,470 480,380 470,320 C 468,300 486,268 508,282 Z

Wait, mirroring properly: for the left wing path "M 292,282 C 272,330 268,400 278,452 C 284,486 302,516 328,528 C 322,470 320,380 330,320 C 332,300 314,268 292,282 Z", the mirror (x' = 800 - x):
M 508,282 C 528,330 532,400 522,452 C 516,486 498,516 472,528 C 478,470 480,380 470,320 C 468,300 486,268 508,282 Z ✓ (that's what I wrote).

Belly: ellipse cx=400, cy=436, rx=86, ry=88 → spans x 314-486, y 348-524. The face plate's bottom is at y=338, so there's a gap of 10 between the face plate and the belly — the navy shows through as a band. Hmm, might look like a collar. Better: overlap them: belly ellipse cy=430 ry=95 → y 335-525. Then the face plate (bottom 338) overlaps the belly slightly ✓ continuous light region. But then the light region is a big blob covering most of the front — that's typical for owls. However, the wings overlap the belly's sides? The wings' inner edges are at x≈320-330, and the belly spans 314-486 → the wings (drawn before the belly) would be covered by the belly at the overlap. Order: draw the wings, then the belly on top → the belly covers the wing inner edges, making the belly look like a clean oval. Or draw the belly first, then the wings on top so the wings overlap the belly's edges (looks like folded wings over the chest). I think drawing the wings on top of the belly's sides looks better (more depth). Let's do: body → belly+chevrons → wings on top. But then the chevrons near the belly's edges would be covered by the wings — my chevrons span x 340-460, and the wings' inner edges are at ~320-330 (left) and 470-480 (right) → no overlap ✓.

Hmm, but wait: if the wings are drawn on top of the belly, and the belly spans 314-486 while the wings' inner edges are at 320 (left) and 480 (right), the wings would cover the belly from 314-320 → negligible. Fine either way. I'll draw the wings after the belly.

Chevron rows: let me redo them to fit the belly (cx 400, cy 430, rx 86, ry 95):
Row 1 at y≈390: zigzag from x=344 to 456.
  M 344,382 L 372,404 L 400,382 L 428,404 L 456,382
  Check the belly's boundary at y=404: dy=26 from center → half-width = 86*sqrt(1-(26/95)²)=86*0.962=82.7 → x 317-483 ✓.
Row 2 at y≈428: M 340,424 L 370,446 L 400,424 L 430,446 L 460,424
Row 3 at y≈466: M 348,462 L 374,484 L 400,462 L 426,484 L 452,462
  At y=484: dy=54 → half-width = 86*sqrt(1-(54/95)²)=86*sqrt(1-0.323)=86*0.823=70.8 → x 329-471 ✓ (452 < 471 ✓).
Row 4? Maybe a partial row 4 at y≈502: M 366,498 L 386,514 L 406,498? Hmm at y=514: dy=84 → hw = 86*sqrt(1-0.783)=86*0.466=40 → x 360-440 ✓ (366-426 fits, but tight). Let me include row 4: M 364,500 L 384,516 L 404,500 → hmm asymmetric. Let's do: M 362,500 L 382,518 L 402,500 L 422,518 L 442,500? At x=442, y=500: dy=70 → hw = 86*sqrt(1-0.543)=86*0.676=58 → x 342-458 ✓ 442 ok. But the bottom points at y=518 with x=382 and 422: dy=88 → hw=86*sqrt(1-0.858)=86*0.377=32 → x 368-432 → 382 and 422 are inside ✓ barely. The stroke width 8 might poke out slightly. Let's skip row 4 to be safe, or move row 4 up. I'll use 3 rows plus maybe a smaller 4th row. Let's do 3 rows (cleaner).

Actually, more feather rows look nicer. Let me do 4 rows with tighter spacing:
Row1: y0=372: M 348,366 L 374,386 L 400,366 L 426,386 L 452,366
Row2: y0=408: M 342,402 L 370,422 L 400,402 L 430,422 L 458,402
Row3: y0=444: M 344,438 L 372,458 L 400,438 L 428,458 L 456,438
Row4: y0=480: M 356,474 L 380,492 L 404,474 → hmm asymmetric again. Let's make row4: M 358,474 L 380,492 L 402,474 L 424,492 L 446,474. Check at (446,474): dy=44 → hw=86*sqrt(1-0.215)=86*0.886=76 → x 324-476 ✓. At (380,492): dy=62 → hw=86*sqrt(1-0.427)=86*0.757=65 → x 335-465 ✓.
Good, 4 rows. Stroke: #BFE2F5, width 7, linecap round, linejoin round, fill none.

Hmm, but the face plate's bottom is at y=338 and row 1 at y=366-386 is on the belly ✓.

Wait: is the beak (tip at y=358) overlapping row 1 (y=366)? The beak tip at (400,358) and row 1's peak at (400,366) — very close. Let me shorten the beak: tip at (400,348) and move the belly rows down a bit. Beak: M 374,296 C 384,284 416,284 426,296 L 400,348 Z. Rows start at y=372 → OK, 24px gap. Fine.

Hmm, actually the beak tip at y=348 while the face plate bottom is 338 → the beak extends slightly below the face plate onto the navy body. Acceptable.

Let me also add a subtle navy outline around the whole owl? The body is navy on a transparent (possibly white) background, so no outline needed. But the wings are lighter blue on the navy body ✓ visible. The face plate ice on navy ✓.

Now: the team name. Also maybe add "EST." or nothing. Keep it clean.

Text:
<text x="400" y="760" text-anchor="middle" font-family="'Arial Black','Arial Bold',Arial,Helvetica,sans-serif" font-weight="900" font-size="66" letter-spacing="4" fill="#0F3A5F">OWAYO EULERS</text>

Estimated width: Arial Black caps average advance ≈ 0.72em? For Arial Black, "O" ~ 0.78em, "W" ~ 1.0em, "A" ~ 0.74em, "Y" ~0.72, "E"~0.66, "U"~0.75, "L"~0.63, "S"~0.68, "R"~0.72. Let's estimate for "OWAYO EULERS": O .78 W 1.0 A .74 Y .72 O .78 space .28 E .66 U .75 L .63 E .66 R .72 S .68 = sum: .78+1.0+.74+.72+.78 = 4.02; +.28 = 4.30; +.66+.75+.63+.66+.72+.68 = 4.10 → total 8.40em. At 66px → 554px + letter-spacing 4*12 = 48 → ~602px. Fits nicely in 800 ✓. Good, maybe even bump to 70 → 588+48=636 ✓. I'll use 68.

Fallback fonts (if Arial Black isn't available, DejaVu Sans Bold etc.) would be narrower or wider; 68px is safe enough.

Underline accent: <rect x="180" y="786" width="440" height="10" rx="5" fill="#F5A623"/> — centered on 400 ✓ (180+220=400 ✓, 440 wide → 180-620 ✓).

Hmm, maybe two small ice-blue diamonds flanking the text instead. I'll go with the amber bar; simple.

Let me reconsider: should the text be inside the "logo"? Yes, team name in the logo is expected.

Now also consider adding a subtle dark outline to the sticks so they read on a light background — they're navy, fine.

One more consideration: the user said the background should be a solid color, preferably no background. So transparent = fine. I'll mention nothing in the SVG (no background rect). Maybe add a comment `<!-- Transparenter Hintergrund -->`.

Let me assemble the full SVG.

Also add grip tape near the handles? The visible shaft portion is short. Let me add one amber "grip band" near each handle for a pop of color: 
Stick A shaft from (200,120) to (432,556). A band perpendicular at P=(230,175): direction (0.47,0.884), perp (-0.884,0.47); half-length 15 → offset (±(-13.3), ±7.05). Band from (230-13.3,175+7.05)=(216.7,182) to (243.3,168). Stroke amber width 14, round caps? The band would extend slightly beyond the shaft's edges (shaft width 26 → half 13; band half-length 15) → it slightly overhangs, which looks like tape ✓ fine, maybe use 13.5.
Stick B mirrored: from (583.3,182) to (556.7,168).

Hmm, is the handle band worth it? It adds a nice detail. Let's include it, using amber #F5A623, stroke-width 15, linecap butt (so it's a clean band). With round caps it would bulge. Use default (butt).

Actually, wait. With a butt cap, the band's ends are exactly at ±13.3 from the centerline while the shaft's half-width is 13 — the band covers the full shaft width, slightly overhanging by 0.3. Fine.

Also add blade tape: two ice-blue stripes near each blade's toe. Stick A blade: the L segment from (512,624) to (648,646). Stripes at t=0.45: center (573,634); perpendicular: direction (136,22)/137.8 = (0.987,0.16); perp = (-0.16,0.987); half-length 20 (blade width 38 → half 19) → offset (±(-3.2), ±19.7). Stripe from (573-3.2, 634+19.7)... let me define: from (573-3.2,634-19.7)=(569.8,614.3) to (573+3.2,634+19.7)=(576.2,653.7). Stroke ice #EAF6FC width 9.
Second stripe at t=0.75: center (614,640.5): from (610.8,620.8) to (617.2,660.2).
Hmm, these two stripes near the toe look like tape wraps ✓.

Stick B mirrored: blade L segment from (288,624) to (152,646). Stripes at mirrored positions: (227,614.3)-(230.2,653.7)... let me mirror: x'=800-x: stripe1: from (230.2,614.3) to (223.8,653.7); stripe2: from (189.2,620.8) to (182.8,660.2).

Alternatively skip the blade tape. I'll include it — small detail, adds "hockey" feel. Actually tape on the blade is usually white ✓ ice color works.

Let me now double check the blade paths render sensibly. Stick A blade: "M 428,545 Q 452,606 512,624 L 648,646" with stroke-width 38, round caps/joins. The curve from (428,545) to (512,624) with control (452,606): this is a fairly tight turn. The tangent at the start: toward (452,606): (24,61) → 74° from horizontal (steeply down) ✓ continuing the shaft direction (28° from vertical = 62° from horizontal) roughly ✓ smooth-ish. The tangent at the end: from (452,606) to (512,624): (60,18) → 17°. So the curve bends from 74° to 17° over that span ✓ nice J. Then the straight to (648,646) at 9°. Total: the blade sweeps from down to right ✓ looks like a hockey stick blade with a curved heel ✓.

Blade length: from (428,545) to (648,646) ≈ 243. Shaft length: from (200,120) to (432,556) ≈ 493. Ratio looks reasonable for a stick (blade ~half the shaft) ✓.

Now, does stick A's blade overlap stick B's shaft? Stick B's shaft goes from (600,120) to (368,556) — at y=556, x=368. Stick A's blade region: x 428-667, y 526-670. Stick B's shaft at y=556 is at x=368 → no overlap with the blade (which starts at x≈410). Hmm, but stick B's shaft ends at (368,556) with a round cap (radius 13) → x from 355 to 381. Stick A's blade near (428,545) has a half-width of 19 → x from ~409. So there's a ~28px gap between the tips of the two shafts at the bottom. Since they're drawn as separate sticks, that's fine — they don't touch, and the owl covers the middle anyway.

Hmm, actually, do the two shafts visually cross? Yes at (400,497) — computed earlier: A: x=200+0.53(y-120); at y=497: x=200+199.7=399.7 ✓. B: x=600-0.53(y-120) = 600-199.7 = 400.3 ✓. But is the crossing point at y=497 inside the owl's silhouette? The owl's body at y=497: from the body path, the bottom is at 540 and the contour at y=497 is roughly x 300-500 → yes, the crossing at (400,497) is hidden behind the owl ✓. And the shafts continue below the owl? Stick A's shaft ends at (432,556) which is below the owl's bottom edge... The owl's bottom contour near x=432: the body path bottom "C 514,486 470,540 400,540" — at x=432, the body's bottom edge is around y≈528. So stick A's shaft end at (432,556) is below/outside the owl ✓ visible, and it connects to the blade ✓. 

So visually: from the top-left, the shaft emerges above the owl's head, disappears behind the head, reappears at the bottom, and curves into the blade pointing right-down. Same mirrored. That reads as crossed sticks ✓.

Hmm, one thing: the two shafts at the top (200,120) and (600,120) — are they far enough from the tufts (which reach x=272 and 528 at y=106)? The shaft at y=106 doesn't exist (starts at 120). At y=120, the shaft A is at x=200; the left tuft at y=120 spans roughly x 272-300 (near the apex). So the shaft is at 200, 70px away from the tuft ✓ fine.

Hmm, but the sticks' tops end abruptly at (200,120) and (600,120) with round caps floating in space. That's normal for such logos (the stick ends). ✓ Maybe add grip tape there, which I did.

Let me reconsider the vertical composition: the sticks' blades extend to y≈665 (bottom of the blade cap: 646+19 = 665) and the x extents: 667 and 133. The text at y=760 (baseline), font-size 68 → the cap height top is at ~760-49=711. So the gap between the blades (665) and the text (711) is 46 ✓.

The overall bounding box: x from 133 to 667 (sticks) and the text ~600 wide (100-700). y from 106 to 796 (the amber bar). viewBox "0 0 800 830" ✓ with a bit of margin. Let me use viewBox="0 0 800 820" and put the bar at y=780-790, text baseline at 754. Let's finalize:
- text baseline y=752, font-size 68.
- amber bar: x=180, y=778, width=440, height=10, rx=5.
- viewBox height: 810. Bottom margin: 788 → 22px. Fine. Use viewBox="0 0 800 812".

Let me write it all out now.

Also I should double-check the ear tufts' fill: use the same navy as the body #0F3A5F.

Let me write the final code:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 812" width="800" height="812" role="img" aria-labelledby="t d">
  <title id="t">Owayo Eulers</title>
  <desc id="d">Eishockey-Logo: Eule vor zwei gekreuzten Eishockeyschlägern, transparenter Hintergrund.</desc>

  <!-- ===== Gekreuzte Eishockeyschläger (Hintergrund) ===== -->
  <g fill="none" stroke="#0F3A5F" stroke-linecap="round" stroke-linejoin="round">
    <!-- linker Schläger (Schaft oben links, Klinge unten rechts) -->
    <path d="M200,120 L432,556" stroke-width="26"/>
    <path d="M428,545 Q452,606 512,624 L648,646" stroke-width="38"/>
    <!-- rechter Schläger -->
    <path d="M600,120 L368,556" stroke-width="26"/>
    <path d="M372,545 Q348,606 288,624 L152,646" stroke-width="38"/>
  </g>
  <!-- Klebeband an den Klingen -->
  <g fill="none" stroke="#EAF6FC" stroke-width="9">
    <path d="M569.8,614.3 L576.2,653.7"/>
    <path d="M610.8,620.8 L617.2,660.2"/>
    <path d="M230.2,614.3 L223.8,653.7"/>
    <path d="M189.2,620.8 L182.8,660.2"/>
  </g>
  <!-- Griffbänder -->
  <g stroke="#F5A623" stroke-width="16">
    <path d="M216.7,182 L243.3,168"/>
    <path d="M583.3,182 L556.7,168"/>
  </g>
  ...
```

Hmm, the grip band as a stroke with default butt caps ✓.

Wait, there's an issue: the tape stripes on the blade are drawn as strokes crossing the blade — they need to be perpendicular and slightly wider than the blade (38) → length ~40 ✓ I used ~39.6 ✓.

Now the owl:

```svg
  <!-- ===== Eule ===== -->
  <!-- Ohrbüschel -->
  <path d="M330,196 C312,176 292,146 272,106 C300,120 336,146 362,174 C352,182 340,188 330,196 Z" fill="#0F3A5F"/>
  <path d="M470,196 C488,176 508,146 528,106 C500,120 464,146 438,174 C448,182 460,188 470,196 Z" fill="#0F3A5F"/>

  <!-- Körper -->
  <path d="M400,148 C462,148 508,186 522,246 C534,298 534,372 524,428 C514,486 470,540 400,540 C330,540 286,486 276,428 C266,372 266,298 278,246 C292,186 338,148 400,148 Z" fill="#0F3A5F"/>

  <!-- Gesichtsscheibe -->
  <circle cx="352" cy="272" r="66" fill="#EAF6FC"/>
  <circle cx="448" cy="272" r="66" fill="#EAF6FC"/>

  <!-- Bauch -->
  <ellipse cx="400" cy="430" rx="86" ry="95" fill="#EAF6FC"/>

  <!-- Federsäume -->
  <g fill="none" stroke="#BFE2F5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M348,366 L374,386 L400,366 L426,386 L452,366"/>
    ...
  </g>
```

Hmm wait: the beak is drawn later, over the belly top. Fine.

Also I realize the face plate circles (r=66 centered at y=272) span y 206-338, and the belly ellipse spans y 335-525 → they just touch/overlap slightly at y≈335-338 ✓ continuous.

But there's a subtlety: the face circles at cx 352/448 r 66 → at y=335 the circle's half-width is sqrt(66²-63²)=sqrt(4356-3969)=sqrt(387)=19.7 → x from 332 to 372 (left circle) and 428-468 (right). The belly at y=335: dy=95 → width 0. So at y=336 the face circles are separate blobs and there's a navy gap in the middle (x 372-428). Hmm, so the "chin" area: the two face circles converge but leave a gap at the bottom center. Let me add a small connector: a path/ellipse between them, e.g., an ellipse at (400,300) rx=40 ry=50 filling the middle. Actually the face circles overlap in the middle already at y=272 (both circles cover x 382-418 region? left circle spans 286-418, right 378-514 → overlap 378-418 ✓). At y=300: left circle hw = sqrt(66²-28²)=sqrt(4356-784)=59.8 → x 292-412; right: 388-508. Overlap 388-412 ✓ still connected. At y=320: hw = sqrt(4356-2304)=45.3 → left 307-397, right 403-493 → gap between 397 and 403 (6px). At y=330: hw=sqrt(4356-3364)=31.5 → left 320-384, right 416-480 → gap 32px. So there's a small V-shaped navy notch at the bottom center of the face plate around y 320-338. Since the beak (tip at y=348) is drawn there in amber, the notch would be visible around the beak. Hmm. It might look like the beak sits in a notch — actually that's kind of natural for an owl's facial disc (the chin). But the belly ellipse top is at y=335, filling x 400±~30 at y=345... At y=338 the belly's half-width = 86*sqrt(1-(92/95)²) = 86*sqrt(1-0.937)=86*0.25=21.6 → x 378-422. So the belly fills the middle at y 335-345 partially. So the navy notch is a small region around (390-410, 320-335) — it will be behind the beak (the beak spans x 374-426 at y 296 and converges to (400,348)). At y=330, the beak's width: the beak path "M374,296 C384,284 416,284 426,296 L400,348 Z" — the sides go from (426,296) to (400,348) and (374,296) to (400,348). At y=330, the right side x = 426 + (330-296)/(348-296)*(400-426) = 426 - 34/52*26 = 426-17 = 409; left = 391. So the beak covers x 391-409 at y=330. The notch spans ~384-416 at y=330 → so 7px of navy visible on each side of the beak. That's fine/invisible-ish. Good, no problem. Actually it might create a slight dark spot near the beak. Let me just extend the belly ellipse upward: cy=424, ry=100 → top at 324. Then at y=330: hw = 86*sqrt(1-(94/100)²)=86*sqrt(1-0.884)=86*0.341=29 → x 371-429 ✓ covers the notch mostly. And the face circles at y=324: hw=sqrt(4356-2704)=40.6 → left 311-393, right 407-489; the belly covers 371-429 at y=330 → overlapping ✓ connected. OK let's set the belly: cx=400 cy=428 rx=86 ry=98 → spans y 330-526, x 314-486. And adjust the feather rows: they were at y 366-492; the belly bottom is now 526 ✓; row positions still fine. Let me re-verify row 4's bottom points (380,492),(424,492): dy=64 → hw = 86*sqrt(1-(64/98)²)=86*sqrt(1-0.426)=86*0.758=65 → x 335-465 ✓.

Eyes and lids:
Left eye: circle (348,272) r=50 fill #0A2740; iris circle r=38 fill #F5A623; pupil circle r=17 fill #0A2740; glint circle (335,259) r=8 fill #FFFFFF... hmm, glint on top of the pupil? Usually the glint is on the iris/pupil boundary. Place the glint at (336,258) r=8.5 fill #FFF — partially over the pupil ✓ nice.

Hmm, wait: the eye ring is #0A2740 (very dark navy) with the body being #0F3A5F — close but distinguishable. Maybe make the eye ring white/ice for contrast? Design choice: on the ice face plate, a dark eye ring reads best. Keep #0A2740.

Actually, let me reconsider: the face plate is ice (#EAF6FC) and the eye is a dark circle with an amber iris. Good contrast ✓.

Lids: fill #0A2740 (same as the ring) ✓.

Beak: amber #F5A623 with a #0A2740 stroke width 5. Hmm, the eyes' amber iris and the beak amber ✓ consistent.

Now let me reconsider the pupil position for a "focused" look: pupils centered, maybe slightly looking forward-down. Keep centered.

Let me write the wings:
Left wing: fill #1B5C8C. Path: M 292,282 C 272,330 268,400 278,452 C 284,486 302,516 328,528 C 322,470 320,380 330,320 C 332,300 314,268 292,282 Z

Check: does the wing stay within the body? The body's left contour: at y=300, x≈268 (from the cubic: (278,246) C (266,298)(266,372)(276,428)). Let me compute the actual body left edge at a few y values. The cubic: P0=(278,246), P1=(266,298), P2=(266,372), P3=(276,428). At t=0.25: x = (1-t)³*278 + 3(1-t)²t*266 + 3(1-t)t²*266 + t³*276 = 0.4219*278 + 3*0.5625*0.25*266 + 3*0.75*0.0625*266 + 0.0156*276 = 117.3 + 0.4219*266=112.2 + 0.1406*266=37.4 + 4.3 = 271.2; y = 0.4219*246 + 0.4219*298 + 0.1406*372 + 0.0156*428 = 103.8+125.7+52.3+6.7=288.5. So at y=288, x=271. At t=0.5: x = 0.125*278+0.375*266+0.375*266+0.125*276 = 34.75+99.75+99.75+34.5=268.75; y=0.125*246+0.375*298+0.375*372+0.125*428=30.75+111.75+139.5+53.5=335.5. So at y=335, x=269. At t=0.75: x=0.0156*278+3*0.0625*0.75*266+3*0.25*0.5625*266+0.4219*276 = 4.34+ 0.1406*266=37.4 + 0.4219*266=112.2 + 116.4 = 270.3; y = 0.0156*246=3.84+0.1406*298=41.9+0.4219*372=156.9+0.4219*428=180.6=383.2. So at y=383, x=270.

So the body's left edge is ~x 269-271 from y=290 to 390. My wing's outer edge: from (292,282) with control points (272,330),(268,400) to (278,452): at the start (292,282) — the body at y=282 is x≈272 → so the wing's start point (292,282) is 20px inside the body ✓ good. Then the curve goes to (278,452): the body at y=452 — need the lower-left contour: the cubic from (276,428) C (286,486)(330,540)(400,540). At t=0.25: x = 0.4219*276+0.4219*286+0.1406*330+0.0156*400 = 116.4+120.7+46.4+6.25=289.8; y = 0.4219*428+0.4219*486+0.1406*540+0.0156*540 = 180.6+205+75.9+8.4=470. So at y=470, x=290. At t=0.5: x=0.125*276+0.375*286+0.375*330+0.125*400=34.5+107.25+123.75+50=315.5; y=0.125*428+0.375*486+0.375*540+0.125*540=53.5+182.25+202.5+67.5=505.75. So at y=506, x=315.5.

My wing's outer point (278,452): the body at y=452 is around x≈283 (interpolating between (276,428) and (290,470)) → so the wing at (278,452) would be slightly OUTSIDE the body (278 < 283) by 5px. Minor — a 5px overhang of the wing outside the body silhouette. That's actually fine (wings can stick out slightly), but it might look sloppy. Let me adjust the wing's outer points to stay inside: change (278,452) → (288,452), and (268,400) → (276,398)? Let me redo the wing:

Left wing: 
M 296,286 
C 278,332 274,398 284,450
C 290,482 306,510 330,522
C 324,468 322,382 332,322
C 336,300 316,272 296,286 Z

Check the outer edge: at y=398, x≈276 (body edge at 398 is ~270.5) ✓ inside. At (284,450): the body edge at 450 ≈ 282 ✓ inside (by 2). At (330,522): the body at y=522: interpolating the lower contour: at t=0.75: x=0.0156*276+0.1406*286+0.4219*330+0.4219*400 = 4.3+40.2+139.2+168.8=352.5; y=0.0156*428+0.1406*486+0.4219*540+0.4219*540=6.7+68.3+227.8+227.8=530.6. So at y=530, x=352; at y=506, x=315. At y=522, x≈335. So the wing's point (330,522) is inside (330 < 335) ✓ barely. Good enough.

The wing's inner edge: from (330,522) up via C (324,468)(322,382) to (332,322), then C (336,300)(316,272) to (296,286). The inner edge at y=400 is x≈322 → the wing width at y=400: from 276 to 322 = 46 ✓.

The belly ellipse spans x 314-486, y 330-526. The wing's inner edge is at x≈322-332, so the belly (314) overlaps the wing's inner region slightly. Since I'll draw the wings AFTER the belly, the wings will cover the belly's left edge from 314 to 322 ✓ creating a nice layered look. But the feather chevrons at x 342-458 stay clear ✓.

Wing feather lines (navy #0A2740, width 6, round caps):
M 300,340 C 306,376 306,414 300,450  — hmm, should be inside the wing: the wing spans x 276-322 at y=400. A line at x≈300-306 ✓.
M 292,404 C 296,436 300,462 310,486 — the wing at y=470 spans x ~284-326 ✓ so (310,486): at y=486 the wing's inner edge ≈ 324? and the outer ≈ 286 ✓ so 310 is inside ✓.
Maybe just one or two lines. Let's do 2 per wing.

Right wing mirrored:
M 504,286 C 522,332 526,398 516,450 C 510,482 494,510 470,522 C 476,468 478,382 468,322 C 464,300 484,272 504,286 Z
Feathers: M 500,340 C 494,376 494,414 500,450 ; M 508,404 C 504,436 500,462 490,486.

Now let me double check the mirroring of the wing path: original left: "M 296,286 C 278,332 274,398 284,450 C 290,482 306,510 330,522 C 324,468 322,382 332,322 C 336,300 316,272 296,286 Z". Mirror x'=800-x:
M 504,286 C 522,332 526,398 516,450 C 510,482 494,510 470,522 C 476,468 478,382 468,322 C 464,300 484,272 504,286 Z ✓ matches.

Alright. Also, maybe add a small navy "V" marking on the forehead for character: a path between the eyes at the top: M 400,232 L 384,196 L 400,208 L 416,196 Z in a lighter blue? Or skip. Let's skip to avoid clutter. Hmm, the forehead is a big navy area (y 148-206). Maybe add a subtle lighter-blue "brow band"? I'll add a small ice-blue marking: two short strokes? Let me add a simple ice-blue crescent on the forehead? I'll skip; the design is already rich.

Hmm, actually a completely plain navy forehead might look empty. Let's add a modest feather marking: three small chevron strokes in #1B5C8C on the forehead:
M 368,186 L 384,200 L 400,186 L 416,200 L 432,186 — stroke #1B5C8C width 7. Hmm, that's within the head (the head's top at y=148, the face plate top at 206) → y 186-200 ✓ fits. But it's close to the face plate. Let's place it higher: M 366,172 L 383,186 L 400,172 L 417,186 L 434,172. The head at y=172: the body's width — at y=172 the body contour... the top cubic: (400,148) C (462,148)(508,186)(522,246) for the right side; the left mirror. At y=172, the body spans roughly x 340-460? Let me compute the left side: the cubic from (400,148) with control (338,148),(292,186) to (278,246): at t=0.25: x = 0.4219*400+0.4219*338+0.1406*292+0.0156*278 = 168.8+142.6+41.1+4.3=356.8; y = 0.4219*148+0.4219*148+0.1406*186+0.0156*246 = 62.4+62.4+26.2+3.8=154.8. At t=0.5: x=0.125*400+0.375*338+0.375*292+0.125*278=50+126.75+109.5+34.75=321; y=0.125*148+0.375*148+0.375*186+0.125*246=18.5+55.5+69.75+30.75=174.5. So at y=174, the left edge is x=321 → the head spans 321-479 at y=174 ✓. So the marking from x=366 to 434 at y=172-186 fits well inside ✓. 

Let me use color #1B5C8C for the marking so it's visible on navy.

OK. Also should I add the "owl" holding something? No.

Final check on the text: "OWAYO EULERS". Also maybe add a small "❄"? No.

One more thought: the user wants the logo background einfarbig (solid color) or none. Since I'm providing transparent, that's what they prefer. But maybe I should note that in the desc. Fine.

Let me also double check that the letter-spacing attribute works — yes, it's a valid SVG presentation attribute (CSS letter-spacing). Use letter-spacing="4".

Let me write the final SVG now, carefully ordered.

Also: should I add a very light background circle? No.

Final SVG:

<svg xmlns="http://www.w3.org/2000/svg" width="800" height="812" viewBox="0 0 800 812" role="img" aria-labelledby="title desc">
<title id="title">Owayo Eulers – Eishockey-Logo</title>
<desc id="desc">Eine Eule vor zwei gekreuzten Eishockeyschlägern. Kein Hintergrund (transparent).</desc>

<!-- Schläger -->
...
</svg>

Let me write it fully and double check every path.

I'll also group with ids for readability.

One last consideration on the blade tape: the stripes for stick A at (569.8,614.3)-(576.2,653.7) — is this within the blade? The blade's L segment goes from (512,624) to (648,646), stroke width 38 → the perpendicular extent at t=0.45 (center (573.2,633.9)) is ±19 along the perpendicular (-0.16,0.987) → from (573.2+3.04, 633.9-18.75) = (576.2,615.2) to (570.2,652.6). My stripe from (569.8,614.3) to (576.2,653.7) is slightly longer than the blade's width (39.6 vs 38) → it will overhang by ~0.8px on each side. With stroke-width 9 and round caps... I'll use "butt" caps (default) so it's a clean rectangle crossing the blade; a tiny overhang is invisible. Actually, an overhang would show as small ice-colored nubs. Let me shorten slightly: use length 36 instead of 39.6: offset ±17.8 along the perpendicular → from (573.2+2.85, 633.9-17.6)=(576,616.3) to (570.4,651.5). Let me recompute both stripes:

Blade A centerline: heel curve then L from (512,624) to (648,646). Direction (136,22), length 137.8, unit (0.987,0.16), perp (-0.16,0.987).
Stripe 1 at t=0.4: center (512+54.4, 624+8.8) = (566.4, 632.8). Endpoints at ±17: center ± 17*(-0.16,0.987) = (∓2.72, ±16.8): P1 = (566.4+2.72, 632.8-16.8) = (569.1, 616) ; P2 = (566.4-2.72, 632.8+16.8) = (563.7, 649.6).
Stripe 2 at t=0.72: center (512+97.9, 624+15.8) = (609.9, 639.8). P1 = (612.6, 623) ; P2 = (607.2, 656.6).

Mirror for stick B (x'=800-x):
Stripe 1: (230.9, 616) to (236.3, 649.6)
Stripe 2: (187.4, 623) to (192.8, 656.6)

Good.

Now the grip bands on the shafts:
Stick A shaft: (200,120)→(432,556): direction (232,436), length 493.8, unit (0.47,0.883), perp (-0.883,0.47).
Band at t=0.13: center (200+30.2, 120+56.7) = (230.2, 176.7). Endpoints at ±14 along perp: (230.2-12.4, 176.7+6.6) = (217.8,183.3) and (230.2+12.4, 176.7-6.6) = (242.6,170.1). So the band path: M 217.8,183.3 L 242.6,170.1 with stroke-width 16 (covering the shaft's 26 width: the band's length is 28 ✓ slightly wider than the shaft → looks like a wrap ✓).

Hmm, with stroke-width 16 and a length of 28, the band is a 28x16 rectangle rotated ✓ crossing the shaft ✓.

Stick B mirrored: M 582.2,183.3 L 557.4,170.1.

Good. Now, are these visible? Stick A's shaft at y=176 is visible (outside the owl) ✓ since the owl's head at y=176 spans x 321-479 and the shaft is at x=230 ✓.

Alright, let me finalize. I'll write the SVG with clear grouping and comments.

Let me also double check the eye lid arcs numerically.
Left eye center (348,272), r=50.
θ=160°: cos160=-0.9397, sin160=0.342 → point (348-46.98, 272-17.1) = (301.0, 254.9) ✓
θ=10°: cos10=0.9848, sin10=0.1736 → (348+49.24, 272-8.68) = (397.2, 263.3) ✓
Arc: A 50,50 0 0 1 397.2,263.3 — from (301,254.9) to (397.2,263.3), sweep=1 (clockwise), large-arc=0. The chord length: dx=96.2, dy=8.4 → 96.6. The diameter is 100, so the chord 96.6 < 100 ✓ valid (there are two arcs: the minor one and the major one). With large-arc=0 and sweep=1, we take the minor arc drawn clockwise. Hmm — careful! The chord from (301,254.9) to (397.2,263.3): which arc is "over the top"? The two arcs of the circle defined by this chord: one passes over the top (through (348,222)) — that's the major arc? Let's see: the chord's endpoints are at θ=160° and θ=10°. Going clockwise from 160° to 10° (decreasing θ): 160 → 90 → 10 = 150° of arc. Going counterclockwise (increasing θ): 160 → 180 → 270 → 360 → 10 = 210°. So the arc over the top (through 90°) is 150°, the minor arc ✓ (150 < 180 → large-arc-flag=0) and it's clockwise (sweep=1) ✓. 

Right eye: center (452,272), r=50. Mirror points: θ=160 mirrored → (499, 254.9); θ=10 mirrored → (402.8, 263.3). Path: M 499,254.9 A 50,50 0 0 0 402.8,263.3 Z — from (499,254.9) [which corresponds to θ=20° in the mirrored frame] going counterclockwise... Let me verify: in the mirrored eye, the arc should pass over the top. Start (499,254.9) → top (452,222) → end (402.8,263.3). Direction: from the right, up over the top, then down to the left = counterclockwise ✓ sweep=0 ✓, and the arc is 150° → large-arc=0 ✓.

Good.

Now the glint positions: left eye glint at (336,258) r=8.5; right eye at (438,258) r=8.5. Wait, mirroring about 400: 348→452, so the glint should mirror: 800-336=464. Hmm, for symmetry both glints should be on the same side (e.g., both up-left) for a natural light source, OR mirrored for symmetry. In logos, eyes usually have both highlights on the same side (light from upper-left) or symmetric. I'll put both at the upper-left: left eye (336,258), right eye (440,258) — both up-left of their centers ✓ consistent lighting.

Hmm, the glint at (336,258): the pupil is at (348,272) r=17 → the glint center is at distance sqrt(144+196)=18.4 from the pupil's center, so the glint (r=8.5) is mostly outside the pupil, overlapping the iris ✓ nice.

Let me also add a thin lighter ring? No.

Everything set. Let me write it out.

Final concern: total complexity is moderate; make sure all paths are syntactically valid.

Let me write:

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="800" height="812" viewBox="0 0 800 812" role="img" aria-labelledby="ttl dsc">
  <title id="ttl">Owayo Eulers</title>
  <desc id="dsc">Logo einer Eishockeymannschaft: Eule vor zwei gekreuzten Eishockeyschlägern. Hintergrund: transparent.</desc>

  <!-- ---------- gekreuzte Eishockeyschläger ---------- -->
  <g id="stoecke" fill="none" stroke="#0F3A5F" stroke-linecap="round" stroke-linejoin="round">
    <path d="M200,120 L432,556" stroke-width="26"/>
    <path d="M428,545 Q452,606 512,624 L648,646" stroke-width="38"/>
    <path d="M600,120 L368,556" stroke-width="26"/>
    <path d="M372,545 Q348,606 288,624 L152,646" stroke-width="38"/>
  </g>
  <g id="klebeband" fill="none" stroke="#EAF6FC" stroke-width="9">
    <path d="M569.1,616 L563.7,649.6"/>
    <path d="M612.6,623 L607.2,656.6"/>
    <path d="M230.9,616 L236.3,649.6"/>
    <path d="M187.4,623 L192.8,656.6"/>
  </g>
  <g id="griff" fill="none" stroke="#F5A623" stroke-width="16">
    <path d="M217.8,183.3 L242.6,170.1"/>
    <path d="M582.2,183.3 L557.4,170.1"/>
  </g>

  <!-- ---------- Eule ---------- -->
  <!-- Ohrbüschel -->
  <g fill="#0F3A5F">
    <path d="M330,196 C312,176 292,146 272,106 C300,120 336,146 362,174 C352,182 340,188 330,196 Z"/>
    <path d="M470,196 C488,176 508,146 528,106 C500,120 464,146 438,174 C448,182 460,188 470,196 Z"/>
  </g>

  <!-- Körper -->
  <path id="koerper" d="M400,148 C462,148 508,186 522,246 C534,298 534,372 524,428 C514,486 470,540 400,540 C330,540 286,486 276,428 C266,372 266,298 278,246 C292,186 338,148 400,148 Z" fill="#0F3A5F"/>

  <!-- Stirnzeichnung -->
  <path d="M366,172 L383,186 L400,172 L417,186 L434,172" fill="none" stroke="#1B5C8C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Gesichtsscheibe + Bauch -->
  <g fill="#EAF6FC">
    <circle cx="352" cy="272" r="66"/>
    <circle cx="448" cy="272" r="66"/>
    <ellipse cx="400" cy="428" rx="86" ry="98"/>
  </g>

  <!-- Federn am Bauch -->
  <g fill="none" stroke="#BFE2F5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M348,366 L374,386 L400,366 L426,386 L452,366"/>
    <path d="M342,402 L370,422 L400,402 L430,422 L458,402"/>
    <path d="M344,438 L372,458 L400,438 L428,458 L456,438"/>
    <path d="M358,474 L380,492 L402,474 L424,492 L446,474"/>
  </g>

  <!-- Flügel -->
  <g fill="#1B5C8C">
    <path d="M296,286 C278,332 274,398 284,450 C290,482 306,510 330,522 C324,468 322,382 332,322 C336,300 316,272 296,286 Z"/>
    <path d="M504,286 C522,332 526,398 516,450 C510,482 494,510 470,522 C476,468 478,382 468,322 C464,300 484,272 504,286 Z"/>
  </g>
  <g fill="none" stroke="#0A2740" stroke-width="6" stroke-linecap="round" opacity="0.55">
    <path d="M300,340 C306,376 306,414 300,450"/>
    <path d="M292,404 C296,436 300,462 310,486"/>
    <path d="M500,340 C494,376 494,414 500,450"/>
    <path d="M508,404 C504,436 500,462 490,486"/>
  </g>

  <!-- Augen -->
  <g>
    <circle cx="348" cy="272" r="50" fill="#0A2740"/>
    <circle cx="452" cy="272" r="50" fill="#0A2740"/>
    <circle cx="348" cy="272" r="38" fill="#F5A623"/>
    <circle cx="452" cy="272" r="38" fill="#F5A623"/>
    <circle cx="348" cy="272" r="17" fill="#0A2740"/>
    <circle cx="452" cy="272" r="17" fill="#0A2740"/>
    <circle cx="336" cy="258" r="8.5" fill="#FFFFFF"/>
    <circle cx="440" cy="258" r="8.5" fill="#FFFFFF"/>
    <!-- Lidstriche (Blick) -->
    <path d="M301,254.9 A50,50 0 0 1 397.2,263.3 Z" fill="#0A2740"/>
    <path d="M499,254.9 A50,50 0 0 0 402.8,263.3 Z" fill="#0A2740"/>
  </g>

  <!-- Schnabel -->
  <path d="M374,296 C384,284 416,284 426,296 L400,348 Z" fill="#F5A623" stroke="#0A2740" stroke-width="5" stroke-linejoin="round"/>

  <!-- ---------- Schriftzug ---------- -->
  <text x="400" y="752" text-anchor="middle" font-family="'Arial Black','Arial Bold',Gadget,Arial,Helvetica,sans-serif" font-weight="900" font-size="68" letter-spacing="4" fill="#0F3A5F">OWAYO EULERS</text>
  <rect x="180" y="774" width="440" height="10" rx="5" fill="#F5A623"/>
</svg>
```

Wait: the glint at (336,258) — with the lid drawn after, does the lid cover the glint? The lid covers the region above the chord (from y≈255-263 downward is the boundary; the lid is above). The glint at (336,258) r=8.5 → spans y 249.5-266.5. The lid's chord at x=336: the chord from (301,254.9) to (397.2,263.3) → at x=336, y = 254.9 + (35/96.2)*8.4 = 254.9+3.06=257.96. So the lid covers y < 258 at x=336 → the glint's top half (249.5-258) would be covered by the lid! That kills the glint's visibility. Hmm.

Options: draw the glints AFTER the lids. But then the glint would be on top of the dark lid, which looks odd (a white dot on the eyelid). Better: move the glint lower: to (338,282) (below the pupil center)? A glint at the lower-left of the pupil is unusual but fine. Or reduce the lid's coverage. Or place the glint at (360,286)? Hmm.

Alternative: make the lid less aggressive (chord higher) so it doesn't cover the glint. The chord currently passes near the eye's center (y≈258-263 vs the center at 272) — so the lid covers ~14px above the center. Let's raise the lid: use θ=170° and θ=20°: 
θ=170: (348-49.24, 272-8.68) = (298.8, 263.3); θ=20: (348+46.98,272-17.1) = (395, 254.9). Hmm, that makes the right side HIGHER (y=254.9 < 263.3) → the "sad" look. I want the inner (right) side lower.

Let me reconsider: maybe the angry lid isn't worth the trouble. Alternative fierce-but-safe look: no lids, but add "brow" wedges OUTSIDE the eye circles (on the ice face plate) angled inward-down — they'd be dark shapes on the light face plate above each eye, clearly separate:
Left brow wedge: a triangle from (290,232) to (372,206) to (300,250)? Hmm, on the face plate the area above the eye (y<222) and to the left (x<298) is thin: the face plate's top is at y=206 and the eye's top at 222 → only 16px of space above the eye. Not much room for brows.

Simplest: drop the lids and the brows; keep clean round eyes. The owl will look alert/friendly rather than fierce. That's acceptable and safe. But maybe add a subtle "fierce" touch: a small dark angled mark at the top-outer edge of each eye that stays inside the eye ring? E.g., a thin dark sliver along the top of the iris only... 

Compromise: draw the lid but keep the glint visible by placing the glint lower-right of the pupil: at (360,284)? That's the lower-right of the pupil. Hmm, for the left eye a glint at the lower right, and the right eye's glint at (452-... ) mirrored (440,284) for symmetry. Glints at the bottom of the eyes look a bit odd but are used in some logos (reflection from ice). 

Alternatively: place the glint at the pupil's center-ish? Like a white dot at (348,262) r=7 → the lid chord at x=348 is y≈259 → still partially covered.

Decision: Remove the lids. Instead, give the eyes a "focused" look with a thin dark angled eyebrow INSIDE the eye ring at the very top, drawn as a shape that hugs the ring's top? That's redundant with the ring.

Better idea for fierce: make the eyes slightly almond-shaped by drawing the eye as a path instead of a circle: an almond with a slanted top edge and rounded bottom. Let me construct the left eye shape:
It's the intersection of... Let's define: eye = circle r=50 at (348,272), but with the top cut by a slanted line from (300,248) to (396,268)? That's the lid approach again but as a single path:
Path: M 301,254.9 A 50,50 0 0 0 397.2,263.3 → wait, I want the shape = the circle minus the top-above-chord region. That's: arc from (301,254.9) going counterclockwise (through the bottom) to (397.2,263.3), then the chord back. So: M 301,254.9 A 50,50 0 1 0 397.2,263.3 Z (large-arc=1, sweep=0 → going counterclockwise the long way = through the bottom, 210°) ✓. That's a single filled shape = the "eye" with a slanted top. Then draw the iris/pupil clipped to it? The iris circle r=38 at (348,272) would poke out of the slanted top edge... The iris's top is at y=234 while the chord is at ~258 → the iris would extend above the eye shape's boundary. Unless I clip. I could use a clipPath. That's allowed (internal, no external resources). But adds complexity.

Simplest robust solution: keep the round eyes with the amber iris and dark pupil, no lids, and add a fierce touch elsewhere: e.g., angled brows drawn ON the light face plate as navy wedges positioned at the outer-top of each eye, partially overlapping the eye ring (so they connect visually). Since they overlap the ring, the "floating" issue disappears. A navy wedge overlapping the ring's outer-upper part will merge with the ring and read as a thick angled brow.

Left brow wedge: a quadrilateral from (286,214) to (380,246) to (376,268) to (282,238)? Let's see if it merges nicely: it would cover the eye's left portion from y 214-268 at x 282-380. The eye circle spans x 298-398, y 222-322. The wedge covers the region x 282-380, y 214-268 roughly → it would cover a big chunk of the eye's upper-left, including part of the iris (the iris spans x 310-386, y 234-310 → overlap region x 310-380, y 234-268 → that's a large chunk of the iris's top-left). Hmm, that would look like a heavy lid. It might look cool (like a hawk) but risky.

Let me just go with clean, symmetric, big round eyes — classic owl logo. The fierce element comes from the ear tufts, the amber eyes, and the hockey context. Plus I can add a slight "V" brow marking on the forehead (already added a zigzag marking in #1B5C8C — maybe make it more angular/fierce: a downward V between the eyes).

Actually, let me change the forehead marking to a downward-pointing V/chevron in the lighter blue right above the beak... no, above the eyes: 
"M 358,196 L 400,178 L 442,196" as a stroke — a "^" shape on the forehead. Or keep the zigzag. I'll keep the zigzag (looks like feathers).

Hmm, alternatively make the eyes more intense by making the pupils smaller? No, big pupils look determined.

OK final: no lids. But let me add one nice detail: a thin ice-blue ring around the amber iris? Or a darker amber outer ring for depth: iris = circle r=38 fill #E8971B (darker amber) and then an inner circle r=32 fill #FFC24D? That gives a nice gradient-like effect with two flat tones. Let's do:
- eye base: r=50, #0A2740
- iris outer: r=38, #E2901C (darker amber)
- iris inner: r=30, #FFC143 (bright amber)
- pupil: r=16, #0A2740
- glint: (336,258) r=8.5, #FFFFFF — now visible since there's no lid ✓ (the glint sits over the pupil/iris boundary at the upper-left ✓).

Good. That looks nice.

Let me reconsider the beak color: #F5A623 with a navy stroke. Maybe use the same two-tone amber. Keep simple: fill #F5A623, stroke #0A2740 width 5.

Now the "owl" reads well. Let me finalize.

One more: should the wings be drawn over the belly? I said wings after the belly ✓. But the wings' top starts at (296,286) which is near the face plate's left edge (the face circle at (352,272) r=66 → left edge x=286 at y=272). The wing's top point (296,286) — the face circle at y=286: hw = sqrt(66²-14²)=sqrt(4356-196)=64.5 → x 287.5-416.5. So the wing's top (296,286) is INSIDE the face plate region (x 287.5+) → the wing would overlap the face plate's lower-left edge. Since the wings are drawn after the face plate, the wing (blue) would cover part of the ice face plate's lower-left. Hmm, that could look odd — a blue wing cutting into the face disc. Let me check the extent: the wing's left edge from (296,286) curves down; at y=300 the wing's outer edge is around x≈283? Let me compute the wing's outer cubic: P0=(296,286), P1=(278,332), P2=(274,398), P3=(284,450). At t=0.1: x = (0.9)³*296 + 3*(0.81)(0.1)*278 + 3*(0.9)(0.01)*274 + 0.001*284 = 0.729*296=215.8 + 0.243*278=67.6 + 0.027*274=7.4 + 0.28 = 291.1; y = 0.729*286=208.5 + 0.243*332=80.7 + 0.027*398=10.7 + 0.001*450=0.45 = 300.3. So at y=300, the wing's outer edge is at x=291. The face plate at y=300: hw = sqrt(4356-784)=59.8 → x from 292 to 412. So the wing's edge (291) is just outside the face plate (292) ✓ barely. At t=0.2: x = 0.512*296=151.6 + 3*0.64*0.2*278=0.384*278=106.8 + 3*0.8*0.04*274=0.096*274=26.3 + 0.008*284=2.3 = 287; y = 0.512*286=146.4+0.384*332=127.5+0.096*398=38.2+0.008*450=3.6=315.7. At y=316, the face plate: hw=sqrt(4356-1936)=49.2 → x 303-401. The wing's outer edge at 287 → outside the face plate ✓ (the face plate's left edge is 303). So below y≈305 the wing is outside the face disc ✓. Only right at the top (y 286-300) does the wing touch the face plate's edge. Since the wing's top point (296,286) is inside the face plate's boundary (287.5-416.5 at y=286), there's a tiny overlap region around (292-296, 286-295). Negligible — and it actually looks like the wing meets the face disc naturally. Fine.

Hmm, but wait: is the wing drawn over the body's navy region? Yes, the wing is inside the body ✓.

Also check the wing's bottom point (330,522) vs the belly ellipse (cx 400, cy 428, rx 86, ry 98 → left edge x=314 at y=428): at y=522 the belly's half-width = 86*sqrt(1-(94/98)²)=86*sqrt(1-0.919)=86*0.284=24.4 → x 375.6-424.4. So the wing's bottom (330,522) is outside the belly ✓ fine.

The belly's left edge (314) vs the wing's inner edge (~322-332): the belly extends further left than the wing's inner edge → so the belly's ice region is visible left of the wing's inner edge, and the wing covers from ~322 leftward... wait, the wing occupies x 276-322 at y=400, and the belly occupies 314-486 at y=428. So at y=400 the wing covers up to x=322 and the belly starts at 314 → the wing (drawn later) covers the belly's sliver 314-322 ✓ so the belly's visible left boundary is the wing's inner edge (~322) ✓ nice layering.

Now the feather chevrons: row 1 spans x 348-452 ✓ well inside.

Alright. Also the belly bottom (526) vs the body's bottom (540) ✓ 14px navy border.

Let me double check the body's bottom: at x=400 the body's bottom is y=540; the belly's bottom is 526 → 14px ✓.

Text: I'll place "OWAYO EULERS". Let me reconsider adding the team name in two colors: "OWAYO" navy + "EULERS" amber? Might be nice but with tspan letter-spacing it's fine:
<text ...><tspan fill="#0F3A5F">OWAYO </tspan><tspan fill="#1B5C8C">EULERS</tspan></text>
Hmm, amber #F5A623 on white might be low contrast; #1B5C8C is a nice medium blue. I'll do navy for "OWAYO" and the mid-blue #1B5C8C for "EULERS"? Or keep both navy for strength. Let me do: "OWAYO" in navy, "EULERS" in #1B5C8C. Actually, hmm, with the amber bar underneath. Let me simplify: all navy, with the amber underline bar. Clean and strong. Hmm, but a two-tone lockup looks more designed. I'll go two-tone: OWAYO navy #0F3A5F, EULERS #1B5C8C.

Careful: tspan inherits letter-spacing ✓.

Final check on font: font-family="Arial Black, Arial Bold, Arial, Helvetica, sans-serif". In SVG attribute syntax with commas and quotes: font-family="'Arial Black', Arial, Helvetica, sans-serif" — using single quotes inside a double-quoted attribute ✓ valid.

Let me write the final answer.

Also, one more detail: maybe add a subtle shadow/ice-blue outline to the sticks so they don't clash... not needed.

I'll write the final SVG now, with comments in German.

Double-check the arc syntax: "M301,254.9 A50,50 0 0 1 397.2,263.3 Z" — I removed the lids, so no arcs at all now. Good, less risk.

Let me write out the complete final SVG.

Also should I include a `shape-rendering`? No.

Let me reconsider the zigzag forehead marking color #1B5C8C on #0F3A5F — visible ✓.

Write it.

### Antwort

## Logo „Owayo Eulers"

Das Logo zeigt eine Eule (Gesichtsscheibe, Ohrbüschel, Federsäume, Ice-Blau/Navy) vor zwei gekreuzten Eishockeyschlägern mit Klebeband an der Klinge. Der Hintergrund ist **vollständig transparent** (kein Hintergrund-Element enthalten), der Schriftzug sitzt darunter.

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="800" height="812" viewBox="0 0 800 812" role="img" aria-labelledby="titel beschreibung">
  <title id="titel">Owayo Eulers – Eishockey-Logo</title>
  <desc id="beschreibung">Eule vor zwei gekreuzten Eishockeyschlägern, Teamname Owayo Eulers. Kein Hintergrund (transparent).</desc>

  <!-- ================= GEKREUZTE EISHOCKEYSCHLÄGER ================= -->
  <g id="schlaeger" fill="none" stroke="#0F3A5F" stroke-linecap="round" stroke-linejoin="round">
    <!-- linker Schaft, Klinge unten rechts -->
    <path d="M200,120 L432,556" stroke-width="26"/>
    <path d="M428,545 Q452,606 512,624 L648,646" stroke-width="38"/>
    <!-- rechter Schaft, Klinge unten links -->
    <path d="M600,120 L368,556" stroke-width="26"/>
    <path d="M372,545 Q348,606 288,624 L152,646" stroke-width="38"/>
  </g>

  <!-- Klebeband an den Klingen -->
  <g id="klebeband" fill="none" stroke="#EAF6FC" stroke-width="9">
    <path d="M569.1,616 L563.7,649.6"/>
    <path d="M612.6,623 L607.2,656.6"/>
    <path d="M230.9,616 L236.3,649.6"/>
    <path d="M187.4,623 L192.8,656.6"/>
  </g>

  <!-- Griffbänder -->
  <g id="griffbaender" fill="none" stroke="#F5A623" stroke-width="16">
    <path d="M217.8,183.3 L242.6,170.1"/>
    <path d="M582.2,183.3 L557.4,170.1"/>
  </g>

  <!-- ================= EULE ================= -->
  <!-- Ohrbüschel (hinter dem Kopf) -->
  <g id="ohrbueschel" fill="#0F3A5F">
    <path d="M330,196 C312,176 292,146 272,106 C300,120 336,146 362,174 C352,182 340,188 330,196 Z"/>
    <path d="M470,196 C488,176 508,146 528,106 C500,120 464,146 438,174 C448,182 460,188 470,196 Z"/>
  </g>

  <!-- Körper -->
  <path id="koerper" fill="#0F3A5F"
        d="M400,148 C462,148 508,186 522,246 C534,298 534,372 524,428
           C514,486 470,540 400,540 C330,540 286,486 276,428
           C266,372 266,298 278,246 C292,186 338,148 400,148 Z"/>

  <!-- Stirnzeichnung -->
  <path d="M366,172 L383,186 L400,172 L417,186 L434,172"
        fill="none" stroke="#1B5C8C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Gesichtsscheibe und Bauch -->
  <g id="helles" fill="#EAF6FC">
    <circle cx="352" cy="272" r="66"/>
    <circle cx="448" cy="272" r="66"/>
    <ellipse cx="400" cy="428" rx="86" ry="98"/>
  </g>

  <!-- Federsäume am Bauch -->
  <g id="federn" fill="none" stroke="#BFE2F5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M348,366 L374,386 L400,366 L426,386 L452,366"/>
    <path d="M342,402 L370,422 L400,402 L430,422 L458,402"/>
    <path d="M344,438 L372,458 L400,438 L428,458 L456,438"/>
    <path d="M358,474 L380,492 L402,474 L424,492 L446,474"/>
  </g>

  <!-- Flügel -->
  <g id="fluigel" fill="#1B5C8C">
    <path d="M296,286 C278,332 274,398 284,450 C290,482 306,510 330,522
             C324,468 322,382 332,322 C336,300 316,272 296,286 Z"/>
    <path d="M504,286 C522,332 526,398 516,450 C510,482 494,510 470,522
             C476,468 478,382 468,322 C464,300 484,272 504,286 Z"/>
  </g>
  <g id="fluegelstreifen" fill="none" stroke="#0A2740" stroke-width="6" stroke-linecap="round" opacity="0.55">
    <path d="M300,340 C306,376 306,414 300,450"/>
    <path d="M292,404 C296,436 300,462 310,486"/>
    <path d="M500,340 C494,376 494,414 500,450"/>
    <path d="M508,404 C504,436 500,462 490,486"/>
  </g>

  <!-- Augen -->
  <g id="augen">
    <circle cx="348" cy="272" r="50" fill="#0A2740"/>
    <circle cx="452" cy="272" r="50" fill="#0A2740"/>
    <circle cx="348" cy="272" r="38" fill="#E2901C"/>
    <circle cx="452" cy="272" r="38" fill="#E2901C"/>
    <circle cx="348" cy="272" r="30" fill="#FFC143"/>
    <circle cx="452" cy="272" r="30" fill="#FFC143"/>
    <circle cx="348" cy="272" r="16" fill="#0A2740"/>
    <circle cx="452" cy="272" r="16" fill="#0A2740"/>
    <circle cx="336" cy="258" r="8.5" fill="#FFFFFF"/>
    <circle cx="440" cy="258" r="8.5" fill="#FFFFFF"/>
  </g>

  <!-- Schnabel -->
  <path id="schnabel" d="M374,296 C384,284 416,284 426,296 L400,348 Z"
        fill="#F5A623" stroke="#0A2740" stroke-width="5" stroke-linejoin="round"/>

  <!-- ================= SCHRIFTZUG ================= -->
  <text x="400" y="752" text-anchor="middle"
        font-family="'Arial Black', Arial, Helvetica, sans-serif"
        font-weight="900" font-size="68" letter-spacing="4">
    <tspan fill="#0F3A5F">OWAYO </tspan><tspan fill="#1B5C8C">EULERS</tspan>
  </text>
  <rect x="180" y="774" width="440" height="10" rx="5" fill="#F5A623"/>
</svg>
```

**Hinweise:**
- Kein Hintergrund-Element → die Freistellung ist transparent und lässt sich beliebig auf weiße, dunkle oder farbige Flächen setzen (alle Formen funktionieren auf hell **und** dunkel).
- Farbpalette: Navy `#0F3A5F`, Eisblau `#1B5C8C`, Ice `#EAF6FC`, Bernstein `#F5A623` – leicht über `<rect>`/Füllwerte an Vereinsfarben anpassbar.
- Der Schriftzug nutzt nur Systemfonts (kein externer Webfont); wer eine 100 % fixe Typo möchte, kann das `<text>`-Element in Pfade konvertieren.
