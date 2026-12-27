---
name: cheyanne-pmx-en
description: Inspect the Girls' Frontline 2 Cheyanne default PMX and CheyanneSSR01. Use for materials, UVs, eye layers, morphs, retargeting, skin weights, hair chains and garment physics.
---

# Cheyanne model development

Identify the revision first. PMX bones, materials, bodies and morphs each use a separate zero-based index. Preserve leading zeros on SSR01 asset IDs.

- Locate bones, weights, morphs and physics chains in the [source index](references/source.md).
- Check the [35 material slots and 39 images](references/materials.md). Trace mesh, shader, texture and interaction bindings in the [SSR01 cross-reference](references/ssr01.md).
- Use the [eye layer guide](references/eyes.md) to check iris, glint, shadow, depth and blink coverage.
- Follow the [porting checklist](references/porting.md) for coordinate conversion, vertex splits, retargeting and collision tests. Keep a source-to-output vertex map.

Run these commands from the skill directory. The first four use only the offline index. Supply your own file path for the last two. If the hash differs, rebuild the mapping for that revision. Keep the hash guard and audit image hashes separately.

```sh
python -B -X utf8 scripts/lookup.py --pmx 21
python -B -X utf8 scripts/lookup.py --asset 0016
python -B -X utf8 scripts/lookup.py --asset 0035
python -B -X utf8 scripts/lookup.py --events
python -B -X utf8 scripts/inspect_pmx.py "path/to/GirlsFrontline CheyanneDefault.pmx" --json
python -B -X utf8 scripts/lookup.py --audit "path/to/GirlsFrontline CheyanneDefault.pmx"
```
