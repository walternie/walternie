# house-renovation-agent

从「装修AI / 全屋定制」云端会话抽出的**可独立继续工作**的记忆与操作入口。  
绑定仓库：`walternie/walternie`；本目录随分支 `cursor/whole-home-cloud-clone-fbf2` 提交。

## 这个云端克隆是什么

- **不是**重新跑完所有历史对话，而是把户型 14-2-902、全屋定制、软装边界、路径与会话索引固化成文档。
- **保留**同仓已有 [`floorplan-ai-pipeline/`](../floorplan-ai-pipeline/)（早期户型流水线）；日常灰模以 room-canvas 为准。
- 私人 xlsx/docx/`private/project.json` **不应**进公开 GitHub profile 仓库。

## 从这里继续工作

1. 打开本仓云端环境（env **walternie**），检出本分支或已合并后的 `main`。
2. 让 Agent 先读：
   - [`AGENTS.md`](./AGENTS.md) — 职责与禁区
   - [`memory/profile.md`](./memory/profile.md) — 户型与决策
   - [`memory/paths.md`](./memory/paths.md) — D 盘 / 云路径
   - [`memory/sessions.md`](./memory/sessions.md) — bcId 与 URL
3. 按任务分流：
   - **定制 / 量房 / 品牌** → 更新 `memory/profile.md`；产出放 `云端备份/`（gitignore）并提示拷到 `D:\OneDrive\House\云端备份`
   - **软装采购** → 可挂到 [软装购买](https://cursor.com/agents/bc-fdc4d7e2-3044-4ebf-bea4-6efbcced773e)；勿把衣柜橱柜写进采购单
   - **旧 pipeline tour** → `cd ../floorplan-ai-pipeline && python3 -m pipeline doctor`
   - **户型灰模** → 恢复 `/agent/repos/room-canvas-14-2-902`（或本机拷贝），保留 `private/`
4. 需要历史细节时，用 `cursor-cloud batch-fetch-details` **抽样**下列 bcId（勿整份读入超大 transcript）：
   - `bc-69f3ec7a-b5c0-4f53-9519-f82842603413`（装修AI）
   - `bc-fdc4d7e2-3044-4ebf-bea4-6efbcced773e`（软装购买）
   - `bc-db58c7f3-ba2c-44c3-b23c-68968ff2f858`（3D建模）
   - `bc-cb8cecdd-9f74-54d6-bc20-3baa0dcd8463`（迁移）

## 本机同步速查

| 要什么 | 做什么 |
|--------|--------|
| 代码 | `git pull` 到 `D:\Workspace\walternie` |
| 私人清单 / 方案 | 拷云端 `云端备份/` → `D:\OneDrive\House\云端备份` |
| room-canvas | 整目录拷回本机 → `npm ci --ignore-scripts` → `npm start` |
| 侧栏「装修」会话 | 桌面 Agents：**Move to Cloud** → 拖入「软装购买」 |

## 目录

```
house-renovation-agent/
  AGENTS.md
  README.md
  memory/
    profile.md
    paths.md
    sessions.md
```
