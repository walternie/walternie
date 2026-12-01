# Stage 2a — 把 OBJ 结构重建为可编辑墙体（给 Pascal / Agent）

前置：

1. `npx --yes @pascal-app/cli editor` 已启动
2. Cursor / Claude Code 已连接 Pascal MCP（见 `mcp/cursor-mcp.pascal.json.example`）
3. Stage 1 已产出 `outputs/latest/stage1/scene.obj`（或 tour/models/scene.obj）

对 Agent 说：

```
把这个户型的 OBJ 结构重建为可编辑的墙体和房间，保持原始尺寸比例，
每面墙建完报一下长度和厚度。
OBJ 路径：floorplan-ai-pipeline/outputs/latest/stage1/scene.obj
（若你在 D:\workspace\floorplan-ai-pipeline 下工作，用该绝对路径。）
```

验收：

- 墙、房间在 Pascal 里可选中
- 尺寸与 JSON / Blueprint3D 输出比例一致
- 可 Ctrl+Z 撤销
