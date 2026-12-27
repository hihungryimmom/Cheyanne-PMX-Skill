---
name: cheyanne-pmx-zh
description: 分析少女前线2 夏安原皮 PMX 和 CheyanneSSR01，处理材质与 UV、眼部叠层、表情、骨骼重定向、蒙皮、发束和衣物物理。
---

# 夏安模型开发

先确认模型版本。PMX 的骨骼、材质、刚体和形态各自从零编号。SSR01 资源号独立，保留前导零。

- 查[原模索引](references/source.md)定位骨骼、权重、形态与物理链。
- 用[材质表](references/materials.md)核对 35 个材质槽与 39 张图片，再用 [SSR01 对照](references/ssr01.md)追踪网格、着色器、贴图和交互事件。
- 按[眼部叠层](references/eyes.md)区分虹膜、高光与眼影，检查深度、混合和眨眼覆盖。
- 按[移植检查](references/porting.md)处理坐标、拆点、重定向和碰撞。记录源顶点到目标顶点的映射。

在技能目录运行以下命令。前四条仅查离线索引。后两条需要替换为原皮文件实际路径。哈希不一致时按新版本重建映射，保留版本检查。图片哈希独立核对。

```sh
python -B -X utf8 scripts/lookup.py --pmx 21
python -B -X utf8 scripts/lookup.py --asset 0016
python -B -X utf8 scripts/lookup.py --asset 0035
python -B -X utf8 scripts/lookup.py --events
python -B -X utf8 scripts/inspect_pmx.py "path/to/GirlsFrontline CheyanneDefault.pmx" --json
python -B -X utf8 scripts/lookup.py --audit "path/to/GirlsFrontline CheyanneDefault.pmx"
```
