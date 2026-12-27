# SSR01 cross-reference

[Source snapshot](https://github.com/csb199/escape-guakov/tree/22269fdb685787ae17955878132471cbd776a9bd/Assets/Game/Content/BarrackSource/CheyanneSSR01) is a third-party reconstruction with unverified rendering. The [offline index](ssr01.json) follows prefab references through mesh palettes, materials, shaders and textures. Array order describes slots. A queue override of -1 inherits the shader queue. Missing parameters have unknown values.

Nine LOD0 renderers contain 67,103 vertices, 82,191 triangles, 325 bone references, 16 materials and five shaders. PMX slots 33 and 34 have no equivalent. Excluding their 559 faces leaves a difference of 268 triangles across the body and clothing. Match 0027 using triangle UV multisets with V flipped and rounded to 0.0001. Partial UV matches cannot identify individual faces.

|Mesh|Part|Materials|Triangles|PMX groups by slot|
|---|---|---|---|---|
|0001|Body|0002|3276|11|
|0008|Outfit 1|0009 / 0014|20385 / 3512|12–14, 16–20 / 15|
|0015|Hair|0016 / 0016|4878 / 3155|29 / 30|
|0021|Bag decal|0022|52|27|
|0027|Face and eyes|0028 / 0032 / 0033 / 0036 / 0039|3110 / 484 / 144 / 144 / 80|0–5 / 6–8 / 10 / 9 / 28|
|0041|Zipper|0042|314|31|
|0046|Cover|0047|590|32|
|0051|Battery and bag|0052 / 0056|580 / 19670|25 / 22, 26|
|0057|Coat and footwear|0058 / 0062|12548 / 9269|21  partial, 23, 24 / 21  partial|

|Part|Base sRGB|Normal linear|RMO linear|Ramp linear|
|---|---|---|---|---|
|Body|0004|0005|0006|0007|
|Outfit 1|0010|0011|0012|0013|
|Outfit 2|0059|0060|0061|0013|
|Outfit 3 and cover|0048|0049|0050|0013|
|Battery|0053|0054|0055|0013|
|Zipper|0043|0044|0045|0013|
|Bag decal|0024|0025|0026|0013|

Only 0021 and 0027 store float32 UV0. Other meshes use float16 UV0. Preserve the float32 UV1 on 0015 and 0027 and all four extra PMX UV components. Of 32 texture entries, 26 have filename candidates. Check ramps 0007, 0013, 0019 and 0030, skinblend 0018 and C_face_b 0031 separately.

Hair 0016 binds 0017 hair_d, 0020 hair_spc and 0018 skinblend as sRGB, plus linear ramp 0019. There is no separate bump map. Anisotropic specular and UV2 are enabled but UseBlendTex is zero. Trace the active shader variant before assuming a sample. Preserve tangents and UV1. The shift is 0.05 and smoothness values are 4, 295 and 500. Match the 25 palette entries by hierarchy and weights.

Face materials 0028 and 0032 use 0029, 0031, 0018 and 0030. Check the linear blend map before assigning channel semantics. See [eye layers](eyes.md). Editor shaders are placeholders. Consult OriginalCharacterShaders.bytes for program behavior.

Use --events to inspect 10 clips, 13 event mappings and six interaction capsules. Preserve Camera_Aroud and Walkie_alkie spelling. Interaction capsules describe touch targets. Use the PMX bodies for hair collisions.

