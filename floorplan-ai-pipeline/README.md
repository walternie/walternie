# floorplan-ai-pipeline

按知乎文章思路串起的本地流水线：**户型图 → 3D 结构 → Pascal 对话装修 → 可点房间漫游**。

| 文章组件 | 本仓库落点 |
| --- | --- |
| Blueprint3D | `vendor/Blueprint3D`（`scripts/setup` 克隆）+ `pipeline/stage1.py` |
| Pascal Editor + MCP | `mcp/` 示例 + `prompts/01`/`02` |
| MengTo `3d-virtual-tour` | `vendor/Skills/...` + 已可跑的 `tour/` 脚手架 |

**本地 Windows 建议路径：** `D:\workspace\floorplan-ai-pipeline`  
（本仓库目前在 GitHub `walternie/walternie` 的子目录；云端改完后 `git pull` 到 D 盘即可。）

## 快速开始（无需 GPU / 无需模型权重）

```bash
cd floorplan-ai-pipeline
python3 -m pipeline doctor
python3 -m pipeline run          # stage1：demo 户型 → OBJ
python3 -m pipeline tour         # http://127.0.0.1:5179 漫游
```

上游 Blueprint3D **尚未公开 checkpoints**，因此默认走 `samples/demo-apartment.json` 挤出墙体与示意家具盒。有权重后放到：

- `vendor/Blueprint3D/SplitFloor/checkpoints/`
- `vendor/Blueprint3D/SemaFloor/checkpoints/`

再：

```bash
bash scripts/setup.sh            # 或 Windows: .\scripts\setup.ps1
python3 -m pipeline stage1 --input samples/floorplan.jpg
```

## Stage 2：Pascal 对话加桌椅

```bash
npx --yes @pascal-app/cli editor
```

把 `mcp/cursor-mcp.pascal.json.example` 合并进 Cursor MCP 配置（或装 Pascal 插件），然后把 `prompts/02_place_furniture.md` 丢给 Agent。

> 文章路径是**自然语言放置**，不是酷家乐式素材库拖拽。示意级「加桌椅并看见」可改 JSON 的 `furniture` 后重跑 stage1。

## 目录

```
floorplan-ai-pipeline/
  config/pipeline.yaml
  pipeline/          # doctor / stage1 / json_extrude / cli
  samples/           # demo-apartment.json
  prompts/           # 给 Agent 的三步提示词
  tour/              # Three.js 漫游（房间列表 + 环绕）
  scripts/setup.*    # 拉 Blueprint3D + MengTo Skills
  mcp/               # Pascal MCP 示例
  skills/            # 本流水线 Agent skill
  outputs/           # 生成物（gitignore）
  vendor/            # 上游 clone（gitignore）
```

## 说明

- 真装修仍需实测尺寸；本流水线用于布局预览与 Agent 协作。
- Profile 仓库根目录的 `README.md` 保持不变；本项目独立在子目录。

## 相关：装修云端克隆记忆

户型 **14-2-902** / 全屋定制 / 软装边界 / 会话索引已固化在同仓：

- [`../house-renovation-agent/`](../house-renovation-agent/) — 可独立继续工作的云端克隆入口
- 规范：[`../house-renovation-agent/AGENTS.md`](../house-renovation-agent/AGENTS.md)
- 画像：[`../house-renovation-agent/memory/profile.md`](../house-renovation-agent/memory/profile.md)

长期灰模真源是 **room-canvas**（非本目录 tour）；本流水线保留为早期 2D→3D 试验与 OBJ/tour 路径。
