# Material slots and image inventory

Alpha means PMX diffuse alpha. Sphere modes 0, 1 and 2 mean off, multiply and add. Companion files are name matches. Verify each channel and UV set in the shader. The inventory covers 20 actively referenced images, 15 companion maps and four unused images. Match filename case when moving platforms.

| ID | Material | Triangles | Base ID | Sphere | Toon | Alpha | Companions |
|---|---|---:|---:|---|---|---:|---|
| 0 | Face | 2566 | 0 | Multiply skin.png | skintoon.bmp | 1.0 | — |
| 1 | Mouth | 172 | 0 | Off | — | 1.0 | — |
| 2 | UpperTeeth | 40 | 0 | Off | — | 1.0 | — |
| 3 | LowerTeeth | 40 | 0 | Off | — | 1.0 | — |
| 4 | Tongue | 160 | 0 | Off | — | 1.0 | — |
| 5 | EyeWhite | 132 | 0 | Off | — | 1.0 | — |
| 6 | Brows | 104 | 0 | Off | — | 1.0 | — |
| 7 | EyeLid | 32 | 0 | Off | — | 1.0 | — |
| 8 | Lashes | 348 | 0 | Off | — | 1.0 | — |
| 9 | Eyes | 144 | 4 | Off | — | 1.0 | — |
| 10 | Eyes+ | 144 | 5 | Off | — | 1.0 | — |
| 11 | BodySkin | 3204 | 6 | Multiply skin.png | skintoon.bmp | 1.0 | body |
| 12 | Cloth1-Top-Shirt | 5292 | 7 | Multiply skin4.png | skintoon4.bmp | 1.0 | cloth1 |
| 13 | Cloth1-Hardness | 5669 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 14 | Cloth1-NameTag | 1116 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 15 | Cloth1-Skirt | 3512 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 16 | Cloth1-Skirt-Belt | 556 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 17 | Cloth1-Underpants | 1788 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 18 | Cloth1-Hat | 1774 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 19 | Cloth1-Tie | 746 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 20 | Cloth1-Glove | 3444 | 7 | Add SSShine2.png | — | 1.0 | cloth1 |
| 21 | Cloth2-Jacket | 11489 | 11 | Add SSShine2.png | — | 1.0 | cloth2 |
| 22 | Cloth3-Jacket-Strips | 482 | 12 | Add SSShine2.png | — | 1.0 | cloth3 |
| 23 | Cloth2-Shoes | 9624 | 11 | Add SSShine2.png | — | 1.0 | cloth2 |
| 24 | Cloth2-CottonSocks | 508 | 11 | Add SSShine2.png | — | 1.0 | cloth2 |
| 25 | Cloth3-Batteries | 580 | 13 | Add SSShine1.png | — | 1.0 | cloth3dianchi |
| 26 | Cloth3-Bags | 19188 | 12 | Add SSShine1.png | — | 1.0 | cloth3 |
| 27 | Cloth5-Bags-Stickers | 52 | 15 | Off | — | 1.0 | cloth5 |
| 28 | EyeShadow | 80 | 5 | Off | — | 0.0 | — |
| 29 | HairA | 4878 | 16 | Add hair-a.bmp | — | 1.0 | hair_spc |
| 30 | HairB | 3155 | 16 | Add hair-a.bmp | — | 1.0 | hair_spc |
| 31 | Cloth4-Jacket'sZips | 314 | 18 | Off | — | 1.0 | cloth4 |
| 32 | Cloth3-Tranparent-Cover | 590 | 12 | Multiply mwhite.png | — | 0.5 | cloth3 |
| 33 | EmotionsA | 460 | 20 | Off | — | 1.0 | — |
| 34 | EmotionsB | 99 | 20 | Off | — | 1.0 | — |

| Texture ID or source | Path | Size |
|---|---|---|
| 6 | Textures/body_d.png | 1024×1024 |
| 7 | Textures/c_CheyanneSSR01_slg_cloth1_d.png | 2048×2048 |
| 11 | Textures/c_CheyanneSSR01_slg_cloth2_d.png | 2048×2048 |
| 12 | Textures/c_CheyanneSSR01_slg_cloth3_d.png | 2048×2048 |
| 13 | Textures/c_CheyanneSSR01_slg_cloth3dianchi_d.png | 256×256 |
| 18 | Textures/c_CheyanneSSR01_slg_cloth4_da.png | 256×256 |
| 15 | Textures/c_CheyanneSSR01_slg_cloth5_da.png | 512×512 |
| 16 | Textures/c_CheyanneSSR01_slg_hair_d.png | 2048×2048 |
| 4 | Textures/c_Cheyanne_slg_eye_d.png | 512×512 |
| 5 | Textures/c_Cheyanne_slg_eyeblend.png | 256×256 |
| 0 | Textures/c_Cheyanne_slg_face_d.png | 1024×1024 |
| 20 | Textures/extra.png | 2048×2048 |
| Companion | normalmap/body_n.png | 2048×2048 |
| Companion | normalmap/body_rmo.png | 1024×1024 |
| Companion | normalmap/c_CheyanneSSR01_slg_cloth1_n.png | 2048×2048 |
| Companion | normalmap/c_CheyanneSSR01_slg_cloth2_n.png | 2048×2048 |
| Companion | normalmap/c_CheyanneSSR01_slg_cloth3_n.png | 2048×2048 |
| Companion | normalmap/c_CheyanneSSR01_slg_cloth3dianchi_n.png | 256×256 |
| Companion | normalmap/c_CheyanneSSR01_slg_cloth4_n.png | 256×256 |
| Companion | normalmap/c_CheyanneSSR01_slg_cloth5_n.png | 512×512 |
| Companion | normalmap/c_CheyanneSSR01_slg_hair_spc.png | 2048×2048 |
| Companion | normalmap/c_cheyannessr01_slg_cloth1_rmo_12_04_2025.png | 2048×2048 |
| Companion | normalmap/c_cheyannessr01_slg_cloth2_rmo_12_04_2025.png | 2048×2048 |
| Companion | normalmap/c_cheyannessr01_slg_cloth3_rmo_12_04_2025.png | 2048×2048 |
| Companion | normalmap/c_cheyannessr01_slg_cloth3dianchi_rmo_12_04_2025.png | 256×256 |
| Companion | normalmap/c_cheyannessr01_slg_cloth4_rmo_12_04_2025.png | 256×256 |
| Companion | normalmap/c_cheyannessr01_slg_cloth5_rmo_12_04_2025.png | 512×512 |
| Unused | spa/DiamondRainbow.png | 128×128 |
| 14 | spa/SSShine1.png | 256×256 |
| 10 | spa/SSShine2.png | 256×256 |
| Unused | spa/Socks2.png | 514×513 |
| Unused | spa/eyes.png | 128×128 |
| 17 | spa/hair-a.bmp | 500×500 |
| 19 | spa/mwhite.png | 256×256 |
| Unused | spa/ref001-b.png | 128×128 |
| 1 | spa/skin.png | 500×500 |
| 8 | spa/skin4.png | 500×500 |
| 2 | spa/skintoon.bmp | 50×50 |
| 9 | spa/skintoon4.bmp | 50×50 |

- See [eye layers](eyes.md) for slots 9, 10 and 28. Morphs 57–58 affect 34 and 59–61 affect 33. Keep their visibility controls.
- Face alpha spans 250–255. The eye blend, extra, cloth4_da and cloth5_da maps span 0–255. Slot 32 gets its opacity from a 0.5 material setting on an RGB image.
- Slots 12–20 share cloth1 with different sphere and toon settings. Slots 22, 26 and 32 share cloth3. Keep cloth3dianchi separate for 25. Sphere index 8 on slot 27 is disabled.
- The body normal is 2048 square while its base and RMO are 1024. Check the seven normal/RMO pairs by name. Keep hair_spc separate from hair-a.bmp.
- Inspect materials, images and unreferenced in the JSON report. Resolve ambiguous companion candidates manually. Check triangle and morph coverage after merges.
