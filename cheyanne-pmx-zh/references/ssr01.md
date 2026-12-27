# 夏安 SSR01 与 PMX 对照

## 来源与可信范围

以 [csb199/escape-guakov 的 CheyanneSSR01](https://github.com/csb199/escape-guakov/tree/22269fdb685787ae17955878132471cbd776a9bd/Assets/Game/Content/BarrackSource/CheyanneSSR01) 为固定快照。它是第三方导出的整备室资源，import-report.json 明记渲染未验证。下列资源号仅用于该提交。PMX 号从 0 开始，见 [本地原模](source.md) 和 [贴图清单](materials.md)。二者不能共用顶点或骨索引。

- [离线索引](ssr01.json) 按 prefab 渲染器 → Mesh → 材质数组 → Shader 与贴图 GUID 整理。palette 为每个渲染器实际引用的骨名序列，保留顺序，重名时仍需查完整路径。parameters 仅列重点参数，未列项不能当作零。queueOverride 为 −1 时沿用 Shader 队列。
- 取材于 CheyanneSSR01.prefab、Assets 下的 Mesh、Material 及 .meta、material-contract.json、texture-color-contract.json、interaction-contract.json 和 import-report.json。材质序号与纹理名均以引用解析，勿按目录相邻位置推算。Git LFS 小文本只含对象标识，必要时核对实际对象的 SHA256。编辑器 .shader 为占位，程序在 OriginalCharacterShaders.bytes。OriginalBarrackAnimations.bytes 与 Avatar 0063 属于动作链。
- 小范围查阅优先用脚本。只在换版本、排查矛盾或缺少某项数据时重查对应资源。没有打包原模型、贴图、动作或编译程序。现有资料不证明跨项目分发权。
- [仓库整备室运行代码](https://github.com/csb199/escape-guakov/tree/22269fdb685787ae17955878132471cbd776a9bd/Assets/Game/HotUpdate/Barrack) 中，ShaderLibrary 负责着色器库线索，RenderPipelineAsset、CharacterLighting、NativeOcclusion、NativePost、NativeTemporal 可查管线、灯光和后处理，Interaction 与 TouchConfiguration 可查事件。仓库重建行为、源资产记录、少前2运行时表现三者分别标注。

## 九个网格和十七个材质槽

以下每行的序号按 prefab 的材质数组排列，不等于实际绘制先后。全部为启用的 LOD0 渲染器。各网格合计 67,103 顶点、82,191 三角形、325 次骨引用、16 个不同材质、5 个不同 Shader。骨引用含重复。

|网格|部位|按槽排列的材质|各段三角形|PMX 候选分组，斜线分段|
|---|---|---|---|---|
|0001|身体|0002|3276|11|
|0008|衣装一|0009 / 0014|20385 / 3512|12–14、16–20 / 15|
|0015|发束|0016 / 0016|4878 / 3155|29 / 30|
|0021|包贴纸|0022|52|27|
|0027|脸与眼|0028 / 0032 / 0033 / 0036 / 0039|3110 / 484 / 144 / 144 / 80|0–5 / 6–8 / 10 / 9 / 28|
|0041|拉链|0042|314|31|
|0046|透明盖|0047|590|32|
|0051|电池及包具|0052 / 0056|580 / 19670|25 / 22、26|
|0057|外套鞋袜|0058 / 0062|12548 / 9269|21 部分、23、24 / 21 部分|

- 0027 按三角形 UV 多重集对应，V 翻转，坐标取整至 1e-4，忽略顶点顺序。其他网格仅有部分 UV 与部位、图集、面数的相互印证。partial-uv 不能直接用作逐面对应表。除 0021、0027 使用 float32 UV0，其他七个使用 float16。0015、0027 另有 float32 二维 UV1。PMX 额外 UV 为四维，不能直接丢掉 ZW 或默认全等。
- 原皮 82,482 面，扣除 33、34 表情平面的 559 面，余 81,923。仓库多出的 268 面由身体多 72、衣装二多 196 解释。没有证据表明这两个版本拓扑完全一致。原皮 33、34 无独立对应段，仍应保留 PMX 形态 57–61 的显隐逻辑。
- 0014 和 0062 的 _Cull 为 0，同图集的 0009 和 0058 为 2。裙子 15 关联独立双面段。外套 21 在两段存在 UV 命中，不能把全件强制单面或双面。需要逐面还原时按图集、空间位置、法线、连通块与 UV 联合判定，歧义面单列。0047 与 0056 共用图集却走透明和普通两条路径。0022、0042、0047 使用 ubertrans。

## 贴图和着色

32 条贴图记录有 26 张按名称与本地附图匹配的候选，candidate 仅指用途和名称相符。源纹理是否等像素、压缩和 UV 方向另行核实。sRGB 依据源 Texture2D 记录。只有底色和高光等颜色信号按相应标志解码，Alpha 不做伽马变换。

|部位|底色 sRGB|法线 线性|RMO 线性|Ramp 线性|
|---|---|---|---|---|
|身体|0004|0005|0006|0007|
|衣装一|0010|0011|0012|0013|
|衣装二|0059|0060|0061|0013|
|衣装三与透明盖|0048|0049|0050|0013|
|电池|0053|0054|0055|0013|
|拉链|0043|0044|0045|0013|
|包贴纸|0024|0025|0026|0013|

四张 RampMap_Linear_RGBAHalf 分别为身体 0007、衣装 0013、头发 0019、脸 0030。另缺本地同名候选的有 0018 skinblend 与 0031 C_face_b。不能将上述六项合并、用 PMX 的 Toon 代替或当作已接入。RMO 的具体通道和法线重建取决于采样代码，不能按缩写推断。

### 头发 0016

- 两个子网格共用 fringeuber。_BaseMap → 0017 hair_d，_BlendTex → 0020 hair_spc，_RMOTex → 0018 skinblend，三者为 sRGB。_RampMap → 0019 为线性，没有绑定独立 _BumpMap。PMX 29、30 的 hair-a.bmp 属于另一套球面反射。
- _AnisotropicSpecular=1，_UseSpecularUV2=1，_UseBlendTex=0。关键字有 _ANISOTROPIC_SPECULAR、_BLEND_UV2、_RAMPMAP、_RAMPMAP_INDI、_SHADOW_ADDITIONAL_BIAS。没有 _USE_BLEND_TEX。可确认 hair_spc 被引用，尚不能由引用断定当前变体采样它，也不能单靠开关推断所有分支停用。需查具体 Pass 的纹理采样与输出依赖。
- _AnisotropyShift=0.05，三组 SpecularSmooth 为 4、295、500。仅作原材质参数记录，勿直接填入其他引擎的粗糙度。保留发束切线、UV1 与多层高光的独立控制，不把亮环画进底图。
- 25 个骨槽由 Neck_M、Head_M 及 Hair_MB01–04、Up01–02、L01–04、R01–04、LF01–03、RF01–03、MF01–03 组成，后几组同有 Hair_ 前缀。对照 PMX 112–138 七条发链时逐链看根、左右、权重与末端。槽位数与 PMX 骨数不同，不能照编号平移。

### 脸和眼

0028、0032 使用 0029 face_d、0031 C_face_b、0018 skinblend、0030 Ramp。_BlendTex 对应线性 C_face_b，_UseBlendTex=1。不要仅按名称把它认作 SDF。脸部三骨为 Head_M、Face_Eye_L、Face_Eye_R。闭眼使用形态，详见 [眼部叠层](eyes.md)。

## 动作与交互

10 个片段，13 条事件映射，6 个交互胶囊。用 lookup.py --events 查询原拼写、事件与动作 ID。入口、待机、回待机也在 clips 中，不能从交互事件反推完整片段清单。Camera_Aroud 和 Walkie_alkie 保留仓库拼写。胶囊关联武器、躯干、两髋、头、对讲机，跟随节点与事件 ID 见 capsules。交互胶囊不等同于发束碰撞体。事件编号存在不同粒度，不能未经运行代码核实就直接等值关联。权重、镜头范围和完整胶囊尺寸查固定提交的 interaction-contract.json。
