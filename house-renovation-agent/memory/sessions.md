# 装修群组相关会话索引

> 拉取时间：2026-12-29（UTC）。状态会变；以 Cursor Agents 窗口为准。

## 核心会话（本克隆必读）

| 名称 | bcId | URL | 备注 |
|------|------|-----|------|
| **装修AI**（主 / 全屋定制真源） | `bc-69f3ec7a-b5c0-4f53-9519-f82842603413` | https://cursor.com/agents/bc-69f3ec7a-b5c0-4f53-9519-f82842603413 | 最长 transcript；户型/定制/软装/电视/room-canvas；历史分支 `cursor/floorplan-ai-pipeline-3413` |
| **软装购买**（项目协调） | `bc-fdc4d7e2-3044-4ebf-bea4-6efbcced773e` | https://cursor.com/agents/bc-fdc4d7e2-3044-4ebf-bea4-6efbcced773e | 「装修」目录会话应并入此项目 |
| **装修智能体迁移** | `bc-cb8cecdd-9f74-54d6-bc20-3baa0dcd8463` | https://cursor.com/agents/bc-cb8cecdd-9f74-54d6-bc20-3baa0dcd8463 | **未完成**：需桌面 Move to Cloud / Add to Project |
| **3D建模** | `bc-db58c7f3-ba2c-44c3-b23c-68968ff2f858` | https://cursor.com/agents/bc-db58c7f3-ba2c-44c3-b23c-68968ff2f858 | room-canvas 协调；非采购清单 |

**说明：** 不存在 name 精确为「全屋定制」的 cloud agent。

## 同仓相关（list-cloud-agents 抽样，2026-12-29）

| 名称 | bcId | 备注 |
|------|------|------|
| 洗烘套装选购参数 | `bc-e0714683-de09-5c3d-9892-f69449034eee` | 软装购买子任务 |
| 软装清单数据复核 | `bc-5ba28664-…`（以 Agents 列表为准） | 核对类 |
| 软装清单 | `bc-a00922a5-0d49-5af3-9ee9-61d9edb2d48d` | 从装修AI 恢复清单脚本 |
| 装修AI 原清单核对 | `bc-57ed22ab-…` | 核对类 |
| DecorateAI 原清单核对 | `bc-804a94ff-…` | 核对类 |
| Finish room canvas check | `bc-a793af1a-a686-5f2d-a15a-bdd6d0b1b505` | room-canvas |
| Scan 装修AI for PPT mentions | `bc-c6f0c120-…` | 扫描类 |
| 今日对话总结 | `bc-2b449182-…` | archived=true（抽样时） |
| **本克隆构建** | `bc-925dbfbf-8709-59b3-a593-b09c8e817e21` | https://cursor.com/agents/bc-925dbfbf-8709-59b3-a593-b09c8e817e21 |

API **看不到**侧栏「装修」文件夹成员；目录归属只能在桌面 Agents 窗口核对。

## 代码与 PR

| 项 | 链接 |
|----|------|
| 仓 | https://github.com/walternie/walternie |
| PR #1 floorplan-ai-pipeline | https://github.com/walternie/walternie/pull/1 |
| 历史分支 | `cursor/floorplan-ai-pipeline-3413` |
| 本记忆分支 | `cursor/whole-home-cloud-clone-fbf2` |

## 迁移备忘

1. 本地聊天 → **Move to Cloud**（保留历史；**不同步**未提交文件）。
2. 顶层 Cloud Agent → 拖到「软装购买」或 **Add to Project**。
3. 本地聊天直接拖进项目可能只开 **Remote Control** ≠ 迁云。
4. 官方说明：[Move to Cloud](https://docs.grok.com/build/agents-window/help/ai-features/cloud-agents) · [Projects](https://docs.grok.com/build/agents-window/agent/projects#add-and-remove-chats)
