# PMX source index

The PMX 2.0 reference is 5,580,872 bytes. SHA-256 is `48650a04a35b40e0bfba74707a9a517a89aed2ec372f0d6c6f510cbef9f0ce55`.

## Geometry

66,627 vertices, 82,482 triangles, 35 materials. Divide each material index count by three. Vertex sets overlap. Y spans roughly −0.0181 to 17.7819 and positive X is character left. Use anatomical landmarks for scale.

BDEF1/2/4 counts are 31,708/21,319/13,600. Merge duplicate positive slots on 10,082 vertices before pruning. Effective one-to-four influence counts are 34,544/25,515/5,719/849. Of 457 bones, 375 carry direct weight. Keep parents, IK targets and chain ends.

## Bones

| IDs | Role |
|---|---|
|0–1|Two independent roots|
|2–9|Center, groove, waist, lower body, two upper body bones, neck, head|
|10–12|Eye controller, left eye, right eye|
|13–22|Leg controls. 14–16 and 19–21 have no direct weights|
|23–28|Foot IK. 24, 26, 27, 28 target 16, 21, 17, 22|
|29–58|Upper arm, elbow, wrist at 32/37/42 left and 47/52/57 right|
|59–88|Left fingers 59–73, right 74–88. Middle, thumb, index, little, ring|
|89–111|Accessories, radio, bag and hat|
|112–138|Seven hair chains|
|139–142|Chest and rear helpers|
|143–268|Skirt, 7 rows of 18, parent 6, columns 0–17|
|269–448|Coat, 10 rows of 18, parent 7, columns 2–19|
|449–456|Right deformation chain 449–451 and toe 452, left 453–455 and toe 456. Apply inherited rotations once|

## Morphs

Vertex morphs 0–61 precede bone morphs 62–88. Quaternion order is XYZW. Brows use 0–11, blink 12, right wink 13, left wink 14, further eye controls 15–36. See [eyes](eyes.md). Vowels A/E/I/O/U use 37/39/40/42/44. Morph 37 spans 569 offsets including teeth and tongue. Mouth controls include 51–56. Check extra expression planes for 57–61.

T-pose uses 62–64, A-pose 65–67. Morph 62 affects 30/32/45/47 and 65 affects 32/47. ElbowBlend spans 68–79 and ShouderBlend spans 80–88.

## Physics

333 bodies in modes 0/1/2 with counts 37/294/2. All 559 joints are type 0. Endpoints reference bodies. Angles are radians.

|Chain|Bones|Bodies|Mode|
|---|---|---|---|
|A|112–116|313–316|Dynamic ponytail|
|B|117–119|317–318|Mode 2, preserve bone positions|
|C|120–124|319–322|First static|
|D|125–129|323–326|First static|
|E/F/G|130–132, 133–135, 136–138|327–328, 329–330, 331–332|Two dynamic each|

All roots sit under head bone 9. Tips have no bodies. Body 309 anchors the roots. The ponytail affects 785 vertices. XYZ limits are ±10/5/10 degrees for the first two joints and ±15/5/15 for the last two. Neck body 308, head 309–310, hat 312. Body 313 uses group 5 and raw mask 0xFFDF. Check filter polarity and both directions.

Skirt and coat have 108 and 162 dynamic bodies. Preserve final rows and both lateral and vertical joints. HairA/B share 85 vertices out of 6,048 unique vertices. Preserve extra UV components on materials 0–10 and 28–30.
