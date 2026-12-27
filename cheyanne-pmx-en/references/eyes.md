# Eye layers

The [SSR01](ssr01.md) Unity 2019.4 D3D11 variants use mesh 0027. Sample separate UV0 regions of sRGB texture 0035 in linear RGB with unit scale and zero offset. Both overlays cull back faces, use LEqual, disable depth writes and write RGB only. Apply each to its own depth-tested geometry. Neither multiplies RGB by texture alpha.

|PMX|Material|Shader|Map|Queue|
|---|---|---|---|---|
|9 Eyes|0036|0037|0038|2014|
|10 Eyes+|0033|0034|0035|2458|
|28 EyeShadow|0039|0040|0035|2459|

1. Normalize world normals per vertex and interpolate. With One One blending, add `2 * T.rgb * (0.2 + 0.8 * saturate(dot(N,L)))`. In the shadow variant multiply only the 0.8 term by attenuation.
2. With DstColor Zero output `1 + strength * (T.rgb * tint - 1)`. White tint and strength 1 multiply the framebuffer by the sample. PMX diffuse alpha zero on 28 does not describe this operation.

Both iris and glint have 98 vertices and 144 faces at slightly different positions. Each glint half follows one of bones 11 and 12. Shadow geometry uses 80 faces with 66 PMX or 70 SSR01 vertices. SSR01 morphs 11–14 each affect 35 shadow vertices on one side.

PMX blink 12 moves 604 vertices across Face 186, EyeWhite 64, EyeLid 36, Lashes 252 and EyeShadow 66. Copy offsets to all split vertices. Keep brows, iris and glint out of the blink deformation. Test each wink independently.
