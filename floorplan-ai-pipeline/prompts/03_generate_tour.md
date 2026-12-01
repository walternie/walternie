# Stage 3 — 按 3d-virtual-tour 技能生成/强化漫游

本仓库已带可用脚手架：`tour/index.html`（房间列表 + 导览位 + 环绕检视）。

若要让 Agent 按 MengTo 技能重做一版，先 `scripts/setup` 拉齐 Skills，然后说：

```
读一下 vendor/Skills/agent-skills/3d/3d-virtual-tour/SKILL.md，
按它的流程把刚才的户型做成一个 Three.js 漫游网页：
开场一条从玄关走到客厅的导览路线，
左边放一个房间列表，点卧室、厨房、客厅都能直接切过去，
进房间以后可以拖动环绕看，右上角放一个返回按钮，
手机上也要能滑。
模型用 tour/models/scene.obj 与 rooms.json。
输出覆盖或增强 floorplan-ai-pipeline/tour/。
```

本地预览（无需 Agent）：

```bash
python -m pipeline tour
```
