# 本地 / 云端路径对照

> 抽样与 parent brief 一致：**未发现有效 `C:\` 装修工作路径**；本机原工作区在 **D 盘**。  
> 主机名线索：`NIEYW1-MP2SRNTY`（装修AI 会话提及）。

## Windows 本机

### 项目 / 工作区

| 路径 | 用途 |
|------|------|
| `D:\Workspace` | 本机工作区根（用户原话「D 盘 workspace 本体」） |
| `D:\workspace` | 同上（大小写混用） |
| `D:\Workspace\walternie` | 本地 git clone 根（`github.com/walternie/walternie`） |
| `D:\workspace\walternie` | 同上 |
| `D:\workspace\walternie\floorplan-ai-pipeline` | 管道本地运行目录 |
| `D:\workspace\floorplan-ai-pipeline` | 早期单独意向路径 |
| `D:\Workspace\room-canvas-starter` | 本机 room-canvas 拷贝意向（核对版本后再用） |

### 备份 / 归档

| 路径 | 用途 |
|------|------|
| `D:\OneDrive\House` | 装修相关本地归档根 |
| `D:\OneDrive\House\云端备份` | **约定**云端生成物落盘；文件名日期前缀；**勿 push** 公开仓 |
| `D:\OneDrive\Tourism` | 出行规划规范参考，**非**装修主线 |

## 云端 VM

| 云路径 | 对应本机 / 说明 |
|--------|-----------------|
| `/workspace` 或 `/agent/repos/walternie` | ↔ `D:\Workspace\walternie` |
| `/agent/repos/walternie/floorplan-ai-pipeline` | ↔ `D:\Workspace\walternie\floorplan-ai-pipeline` |
| `/agent/repos/walternie/house-renovation-agent/` | 本云端克隆记忆目录（本树） |
| `/agent/repos/walternie/云端备份/` | ↔ `D:\OneDrive\House\云端备份\`（需手动拷） |
| `/agent/repos/room-canvas-14-2-902` | v1.1.0 + polygon；需整目录拷回本机 |
| `/tmp/room-canvas-starter` | 仅云 VM 临时 v1.0 补丁树（`:4178`） |
| `/tmp/house-backup/` | 软装 xlsx 生成中间目录（若存在） |

## 上游 / 分支

| 项 | 值 |
|----|-----|
| 公开仓 | `https://github.com/walternie/walternie` |
| 流水线分支（历史） | `cursor/floorplan-ai-pipeline-3413` |
| 本克隆分支 | `cursor/whole-home-cloud-clone-fbf2` |
| PR | https://github.com/walternie/walternie/pull/1 |
| room-canvas 上游 | `https://github.com/wutiangangwtg-art/room-canvas-starter` tag **v1.1.0** |
| 用户 fork | `https://github.com/walternie/room-canvas-starter` |

## 同步规则

1. **代码** → git（`D:\Workspace\walternie` ↔ 云 `/agent/repos/walternie`）。
2. **房屋私人资料** → `D:\OneDrive\House\云端备份`（云侧先写 `云端备份/`，再人工拷）。
3. **户型 JSON** → room-canvas 的 `private/`（gitignore；本机副本勿进公开仓）。
4. 云 VM **不能**直接写 D 盘；移交聊天用 Agents 窗口 Move to Local / Cloud。
