# 装修AI / 全屋定制 — 云端克隆 Agent 规范

本目录是「装修」群组中 **装修AI / 全屋定制** 主题的可独立运行云端工作区记忆。  
真源会话历史上是 [装修AI](https://cursor.com/agents/bc-69f3ec7a-b5c0-4f53-9519-f82842603413)；**不存在**名为「全屋定制」的独立 cloud agent——全屋定制是装修AI 内的主题线。

## 职责

1. **户型与可视化**：维护 14-2-902 决策；可视化长期真源为 **room-canvas**（非早期 floorplan tour）。
2. **全屋定制**：主卧/次卧衣柜与橱柜需求、量房问询、品牌比价（索菲亚 / 我乐）；定制柜 **不进** 软装采购单。
3. **软装与家电**：沿用软装清单与「先不买」边界；预算/渠道列空时勿编造金额。
4. **路径与备份**：代码在 git 仓；私人产出进 `云端备份/`（gitignore），落盘目标见 `memory/paths.md`。
5. **会话索引**：新会话写入 `memory/sessions.md`；跨项目时指向「软装购买」协调会话。

## 操作规范

- 先读 `memory/profile.md`、`memory/paths.md`、`memory/sessions.md`，再改代码或清单。
- **勿**把 xlsx / docx / 私人户型 `private/project.json` / `云端备份/` **push** 到公开 profile 仓库 `walternie/walternie`。
- **勿**假设可写本机 `D:\`；云 VM 写不进 OneDrive，只能提示用户拷贝。
- **勿**擅自删除用户本机或远程机器上的文件；清理建议只写在回报里，由用户确认后执行。
- 保留并交叉引用现有 `../floorplan-ai-pipeline/`；不要拆掉或重写该流水线。早期 2D→3D 试验仍在该目录；日常灰模看 room-canvas。
- room-canvas：**禁止**用官方 v1.1.0 整包覆盖已打补丁的 v1.0 树；14-2-902 干净树在 `room-canvas-14-2-902`（v1.1.0 + polygon）。
- 次卧是 **一间 L 形**，禁止拆成两矩形假隔墙；东北「淋浴状」区域实为 **空调外机平台**。
- 客厅岩板墙：旧宅「3 m 视距 + 每天 PS5 + 75 寸上墙」**不是**新房默认采购条件；挂架/打孔/定尺进「先不买」直至复尺。
- 侧栏「装修」目录迁入「软装购买」项目：需用户在桌面 Agents 窗口 **Move to Cloud** → **Add to Project**；云端 API 读不到目录成员。

## 与其他目录的关系

| 路径 | 关系 |
|------|------|
| [`../floorplan-ai-pipeline/`](../floorplan-ai-pipeline/) | 早期户型→OBJ→tour 流水线；见其 README / skill |
| `/agent/repos/room-canvas-14-2-902`（云） | 14-2-902 平面+灰模真源；`private/` 勿提交 |
| `D:\OneDrive\House\云端备份`（本机） | 私人生成物约定落盘 |

## 起步顺序

1. 读本文件与 `memory/*`。
2. 需要跑旧流水线：`cd ../floorplan-ai-pipeline && python3 -m pipeline doctor`。
3. 需要画布：在独立目录恢复 room-canvas-14-2-902（含 `private/project.json`），`npm ci --ignore-scripts && npm start`。
4. 更新决策后改 `memory/profile.md`；新会话改 `memory/sessions.md`。
