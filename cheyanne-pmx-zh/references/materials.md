# 夏安原皮材质逐槽核对

## 原始绑定

表中的透明度为 PMX diffuse.a。球面模式 1 为乘算，2 为加算。模式 0 的原始索引在 JSON 中保留，表中标为关闭。附图按文件名关联，原始 PMX 材质没有为这些图声明采样逻辑。附图的颜色空间、通道与 UV 必须结合目标着色器验证。

| ID | 材质原名 | 三角形 | 底图 ID | 球面贴图 | Toon | 透明度 | 伴随图组 |
|---|---|---:|---:|---|---|---:|---|
| 0 | Face | 2566 | 0 | 乘算 skin.png | skintoon.bmp | 1.0 | — |
| 1 | Mouth | 172 | 0 | 关闭 | — | 1.0 | — |
| 2 | UpperTeeth | 40 | 0 | 关闭 | — | 1.0 | — |
| 3 | LowerTeeth | 40 | 0 | 关闭 | — | 1.0 | — |
| 4 | Tongue | 160 | 0 | 关闭 | — | 1.0 | — |
| 5 | EyeWhite | 132 | 0 | 关闭 | — | 1.0 | — |
| 6 | Brows | 104 | 0 | 关闭 | — | 1.0 | — |
| 7 | EyeLid | 32 | 0 | 关闭 | — | 1.0 | — |
| 8 | Lashes | 348 | 0 | 关闭 | — | 1.0 | — |
| 9 | Eyes | 144 | 4 | 关闭 | — | 1.0 | — |
| 10 | Eyes+ | 144 | 5 | 关闭 | — | 1.0 | — |
| 11 | BodySkin | 3204 | 6 | 乘算 skin.png | skintoon.bmp | 1.0 | body |
| 12 | Cloth1-Top-Shirt | 5292 | 7 | 乘算 skin4.png | skintoon4.bmp | 1.0 | cloth1 |
| 13 | Cloth1-Hardness | 5669 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 14 | Cloth1-NameTag | 1116 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 15 | Cloth1-Skirt | 3512 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 16 | Cloth1-Skirt-Belt | 556 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 17 | Cloth1-Underpants | 1788 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 18 | Cloth1-Hat | 1774 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 19 | Cloth1-Tie | 746 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 20 | Cloth1-Glove | 3444 | 7 | 加算 SSShine2.png | — | 1.0 | cloth1 |
| 21 | Cloth2-Jacket | 11489 | 11 | 加算 SSShine2.png | — | 1.0 | cloth2 |
| 22 | Cloth3-Jacket-Strips | 482 | 12 | 加算 SSShine2.png | — | 1.0 | cloth3 |
| 23 | Cloth2-Shoes | 9624 | 11 | 加算 SSShine2.png | — | 1.0 | cloth2 |
| 24 | Cloth2-CottonSocks | 508 | 11 | 加算 SSShine2.png | — | 1.0 | cloth2 |
| 25 | Cloth3-Batteries | 580 | 13 | 加算 SSShine1.png | — | 1.0 | cloth3dianchi |
| 26 | Cloth3-Bags | 19188 | 12 | 加算 SSShine1.png | — | 1.0 | cloth3 |
| 27 | Cloth5-Bags-Stickers | 52 | 15 | 关闭 | — | 1.0 | cloth5 |
| 28 | EyeShadow | 80 | 5 | 关闭 | — | 0.0 | — |
| 29 | HairA | 4878 | 16 | 加算 hair-a.bmp | — | 1.0 | hair_spc |
| 30 | HairB | 3155 | 16 | 加算 hair-a.bmp | — | 1.0 | hair_spc |
| 31 | Cloth4-Jacket'sZips | 314 | 18 | 关闭 | — | 1.0 | cloth4 |
| 32 | Cloth3-Tranparent-Cover | 590 | 12 | 乘算 mwhite.png | — | 0.5 | cloth3 |
| 33 | EmotionsA | 460 | 20 | 关闭 | — | 1.0 | — |
| 34 | EmotionsB | 99 | 20 | 关闭 | — | 1.0 | — |

## 目录盘点

原件有 39 张图片。20 张由启用的 PMX 槽引用，15 张 normalmap 伴随图，4 张其他随附图片。纹理表另有编号 3 的目录占位。按大小写折叠核对 Windows 路径，迁移到大小写敏感的平台时按实际文件名重写路径。

| 纹理 ID 或来源 | 文件路径 | 尺寸 |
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
| 伴随 | normalmap/body_n.png | 2048×2048 |
| 伴随 | normalmap/body_rmo.png | 1024×1024 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_cloth1_n.png | 2048×2048 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_cloth2_n.png | 2048×2048 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_cloth3_n.png | 2048×2048 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_cloth3dianchi_n.png | 256×256 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_cloth4_n.png | 256×256 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_cloth5_n.png | 512×512 |
| 伴随 | normalmap/c_CheyanneSSR01_slg_hair_spc.png | 2048×2048 |
| 伴随 | normalmap/c_cheyannessr01_slg_cloth1_rmo_12_04_2025.png | 2048×2048 |
| 伴随 | normalmap/c_cheyannessr01_slg_cloth2_rmo_12_04_2025.png | 2048×2048 |
| 伴随 | normalmap/c_cheyannessr01_slg_cloth3_rmo_12_04_2025.png | 2048×2048 |
| 伴随 | normalmap/c_cheyannessr01_slg_cloth3dianchi_rmo_12_04_2025.png | 256×256 |
| 伴随 | normalmap/c_cheyannessr01_slg_cloth4_rmo_12_04_2025.png | 256×256 |
| 伴随 | normalmap/c_cheyannessr01_slg_cloth5_rmo_12_04_2025.png | 512×512 |
| 未引用 | spa/DiamondRainbow.png | 128×128 |
| 14 | spa/SSShine1.png | 256×256 |
| 10 | spa/SSShine2.png | 256×256 |
| 未引用 | spa/Socks2.png | 514×513 |
| 未引用 | spa/eyes.png | 128×128 |
| 17 | spa/hair-a.bmp | 500×500 |
| 19 | spa/mwhite.png | 256×256 |
| 未引用 | spa/ref001-b.png | 128×128 |
| 1 | spa/skin.png | 500×500 |
| 8 | spa/skin4.png | 500×500 |
| 2 | spa/skintoon.bmp | 50×50 |
| 9 | spa/skintoon4.bmp | 50×50 |

## 移植检查要点

对照 [SSR01 的 17 个绘制段](ssr01.md) 和 [眼部混合公式](eyes.md)。下方透明度指 PMX 本地记录。

- 9 Eyes 使用 eye_d，10 Eyes+ 与 28 EyeShadow 共用 eyeblend。10 和 28 的 PMX 漫反射透明度分别为 1 和 0。28 参与闭眼形态，但恢复该网格时不能直接改成不透明。核对绘制顺序、透明层与实际触发机制。眼白、眼睑、睫毛和眉毛使用脸图。
- 33、34 使用 extra.png。形态 57、58 作用于 34，59–61 作用于 33。检查表情平面的位置、透明和遮挡，不能当作常驻脸部底色。
- 脸图 Alpha 实测 250–255。eyeblend、extra、cloth4_da、cloth5_da 的 Alpha 范围均为 0–255。32 的底图为 RGB，半透明来自材质参数 0.5。只检查 PNG 是否透明会漏掉这一层。
- 12 衬衫与 13–20 共用 cloth1 底色，但球面模式、Toon 不同。22、26、32 都使用 cloth3，球面贴图各异。25 电池专用 cloth3dianchi，避免宽泛前缀匹配。27 的球面索引是 8，模式为 0，不能启用。
- 29、30 使用 MMD 加算球面图 hair-a.bmp。目录内的 hair_spc 是另一张独立图片。额外 UV、动态高光和投影请按目标材质处理，不将固定高光直接叠入底色。
- 7 组 n 与 rmo 分别对应 body、cloth1、cloth2、cloth3、cloth3dianchi、cloth4、cloth5。body 法线 2048，底色和 RMO 1024。不要按同尺寸筛掉这组法线。
- 逐槽输出移植状态，包括保留、合并、目标重建、未导出与原因。按三角形和形态覆盖范围核对。独立记录来源未引用的图片，禁止依据文件名自行绑定。

## 复核

inspect_pmx.py --json 的 materials 提供索引范围、颜色、反射强度参数、绘制标志、描边、贴图槽和 companion_candidates。images 列实际路径、分辨率和 SHA256，unreferenced 列 normalmap 以外未引用图片。候选列表为空或多项时检查文件改名、遗漏或冲突。原版 PMX 和附图的哈希分开验证。
