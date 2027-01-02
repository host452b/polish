# polish

A collection of original and adapted skills for Codex CLI, Claude Code, Devin CLI, and Cursor CLI.

面向开发、写作、智能体工程与教学视频的个人技能集，包含原创技能和注明来源的改编。

**0.11.0** · [Install 安装](#install) · [Skill directory 技能索引](#skills) · [Migration 旧名迁移](#migration) · [English guide](docs/usage.md) · [中文指南](docs/usage.zh-CN.md)

<a id="安装"></a>

## Install

### Codex CLI

```bash
codex plugin marketplace add host452b/polish
codex plugin add polish@polish
```

Start a new thread. Try “Turn my question about user retention into a prompt in English and Chinese.”

安装后新开对话，直接说「把如何分析用户留存改写成中英文提示词」。

<details>
<summary>Update and verify in Codex · 更新与核验</summary>

```bash
codex plugin marketplace upgrade polish
codex plugin add polish@polish
codex plugin list --marketplace polish --json
```

Check the version and the `enabled` flag for `polish@polish`.

核对版本号和启用状态。插件版本由[清单](.codex-plugin/plugin.json)指定。

</details>

<details>
<summary>Claude Code · Devin CLI · Cursor CLI · Single skills 单项安装</summary>

**Claude Code**

```text
/plugin marketplace add host452b/polish
/plugin install polish@polish
```

Try `/polish:prompt-polish`. Use the Installed tab in `/plugin` for [updates](https://code.claude.com/docs/en/plugins/install#manage-installed-plugins).

用 `/polish:prompt-polish` 调用，在 `/plugin` 的已安装列表中更新。

**Devin CLI**

```bash
devin plugins install host452b/polish
```

Try `/polish:analyzing-risk-decisions`. Run `devin plugins update polish` to update.

可用 `/polish:analyzing-risk-decisions` 调用。开发时也可从本地仓库安装。

```bash
devin plugins install --local ./polish
```

**Cursor CLI and manual links · 手动链接单个技能**

Clone once. Choose the directory for your client. The example uses Cursor and `prompt-polish`.

只需克隆一次。示例为 Cursor 安装单个技能，其他客户端可按下表更换目标目录。

```bash
git clone https://github.com/host452b/polish.git
mkdir -p ~/.cursor/skills
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.cursor/skills/prompt-polish
```

| Client | Directory |
| --- | --- |
| Cursor CLI | `~/.cursor/skills` · [Plugin manifest](.cursor-plugin/plugin.json) |
| Codex CLI | `~/.agents/skills` |
| Claude Code | `~/.claude/skills` |
| Devin CLI | `~/.config/devin/skills` |

</details>

### Goal mode · 目标模式

Use `$loop-goal` in Codex or `/polish:loop-goal` in Claude Code with the plugin.
The agent prefers the client's native goal mode. Otherwise, it works in the conversation and records a checkpoint.
After each review, it can combine or switch available skills while keeping the same goal and budget.

优先使用客户端自带的目标模式。没有原生模式时，Agent 在会话内推进并记录检查点。每轮验收后，它可以按需组合或切换当前可用的技能，沿用原目标和剩余预算。

> 开启目标模式。把这份草稿改成新手图文指南。先精简正文，再配图，最后逐项核对按钮名称与图中标注。没有生图工具时，交付插图方案并标明缺图。

[Setup and handoff · 安装与续做](docs/loop-goal.md) · [Combining skills · 图文协作示例](docs/loop-goal.md#combine-skills-as-the-work-changes)

<a id="中文版"></a>

## Skills

[**Interactive HTML 交互页**](docs/skill-routing.html) · [Jupyter Notebook](docs/skill-routing.ipynb) · [Full Sankey 完整桑基图](docs/assets/skill-routing-sankey.svg) · [CSV](docs/skill-routing.csv)

Download the HTML file on GitHub. Open it locally to search by task, compare triggers, or change the counts.

在 GitHub 文件页点击 **Download raw file**，用浏览器打开下载的 HTML。点选技能可查看适用范围、触发条件、相邻技能和可复制示例。

![Example allocation for debugging and release tasks · 缺陷与交付示例](docs/assets/skill-routing-preview.svg)

Each category has 100 hypothetical tasks. The chart counts one primary skill per task, even when several skills contribute.
Width shows task count within a category. Color shows its share.

示例中每类假设有 100 项任务。实际执行时可组合多个技能，图中每项只计一个主技能。**类内分配概率 = 技能任务数 ÷ 本类总任务数**。红到绿按 10%、15%、20%、30% 分档，灰色表示零任务或无数据。示例无法推断真实调用率或技能质量。

Describe the task in your own words. Codex can match every current skill automatically. You can still name a skill to choose it directly.
A match does not authorize uploads, paid jobs, or publication.

直接描述需求即可，所有正式技能都支持自动匹配，也可以主动指定。只有兼容旧名需要点名。上传、付费和发布仍需相应授权。

<!-- skill-index:start -->

### Debug and ship · 缺陷与交付

| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |
| --- | --- | --- | --- |
| 故障定位 | [`find-a-bug`](skills/find-a-bug/SKILL.md) | 定位故障或探索未知缺陷<br>Trace failures or explore defects | 已有报错、复现步骤或需要排查模块契约 |
| 性能验证 | [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | 核对性能结论是否成立<br>Check benchmark claims | 已有耗时、吞吐量或加速比，需要核查测量方法 |
| 性能验证 | [`metric-hillclimb`](skills/metric-hillclimb/SKILL.md) | 通过实验改善单个指标<br>Optimize one metric | 已定义优化目标、测量方式和预算 |
| 发布决策 | [`git-commit-message`](skills/git-commit-message/SKILL.md) | 根据变更写提交信息或 PR 标题<br>Draft a commit or PR title | 已选定 diff，需要按 GitHub 或 GitLab 规范起草 |
| 发布决策 | [`before-git-push`](skills/before-git-push/SKILL.md) | 评估发布风险或仅核验证据<br>Review release risk or evidence | 推送前检查真实 diff，或只核验某个结果 |
| 安全审计 | [`security-audit`](skills/security-audit/SKILL.md) | 复核安全设计与合规证据<br>Review security controls and audit evidence | 对照政策审查权限设计、控制记录或已有审计报告 |
| 成品验收 | [`polish-anything`](skills/polish-anything/SKILL.md) | 把作品打磨到可直接交付<br>Refine and verify a final deliverable | 需要制作或修改成品并按真实使用场景验收 |
| 成品验收 | [`evaluating-deliverables`](skills/evaluating-deliverables/SKILL.md) | 判断成品是否合格或盲评两版<br>Judge a deliverable or compare drafts | 已有成品或验收标准，主要需要独立判断 |

### Build and design · 开发与设计

| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |
| --- | --- | --- | --- |
| 理解与规划 | [`codebase-onboarding`](skills/codebase-onboarding/SKILL.md) | 读懂陌生仓库<br>Trace an unfamiliar codebase | 需要追踪调用链、模块职责或历史决策 |
| 理解与规划 | [`superpowers-brainstorming`](skills/superpowers-brainstorming/SKILL.md) | 确定功能设计和取舍<br>Discuss an open design | 功能设计还有多种方案，需要比较取舍 |
| 边界与界面 | [`mattpocock-codebase-design`](skills/mattpocock-codebase-design/SKILL.md) | 划分模块与接口<br>Design module interfaces | 编码前需要明确类型、职责和测试边界 |
| 边界与界面 | [`google-stitch-frontend-taste-design`](skills/google-stitch-frontend-taste-design/SKILL.md) | 改善前端视觉层级<br>Review frontend design | 页面布局、字体或配色需要设计评审 |
| 实现与隔离 | [`deslop-code`](skills/deslop-code/SKILL.md) | 清理多余代码<br>Remove redundant code | 变更中有冗余封装、无用注释或不必要的防御逻辑 |
| 实现与隔离 | [`superpowers-test-driven-development`](skills/superpowers-test-driven-development/SKILL.md) | 用失败测试驱动实现<br>Develop with a failing test | 先写失败测试再修复，或关键行为需要回归保护 |
| 实现与隔离 | [`superpowers-using-git-worktrees`](skills/superpowers-using-git-worktrees/SKILL.md) | 隔离工作区<br>Isolate work in Git | 需要保留当前改动，在独立工作区开发 |
| 游戏试玩 | [`game-playtest`](skills/game-playtest/SKILL.md) | 核实运行版本并评估可玩体验<br>Verify game builds and compare playtests | 需要实际操作游戏、采集 Godot 反馈或比较两轮试玩 |

### Write and resume · 写作与会话

| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |
| --- | --- | --- | --- |
| 语言处理 | [`prompt-polish`](skills/prompt-polish/SKILL.md) | 把原始问题改写成双语提示词<br>Rewrite a bilingual prompt | 只需要改写提问，不需要执行任务 |
| 语言处理 | [`consistent-term-translation-polish-guard`](skills/consistent-term-translation-polish-guard/SKILL.md) | 统一中英译文的术语<br>Translate with a glossary | 翻译或校对时需要沿用术语表 |
| 语言处理 | [`unslop-writing`](skills/unslop-writing/SKILL.md) | 精简给人阅读的文字<br>Edit prose and documentation | README、PR 正文或文章有套话和重复表述 |
| 会话进度 | [`i-have-adhd-actionable-output`](skills/i-have-adhd-actionable-output/SKILL.md) | 简明回答或同步当前会话<br>Simplify a reply or recap this chat | 要求说人话、只读进度摘要或汇总待决事项 |
| 会话进度 | [`takeover-agent-sessions`](skills/takeover-agent-sessions/SKILL.md) | 接手续做其他会话<br>Resume another session | 任务来自另一窗口、工具或重启前的记录 |

### Agent engineering · 智能体工程

| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |
| --- | --- | --- | --- |
| 输入与记忆 | [`architecting-agent-context`](skills/architecting-agent-context/SKILL.md) | 管理上下文与缓存<br>Manage context and caching | 上下文过长、首字延迟上升或缓存命中下降 |
| 输入与记忆 | [`architecting-agent-memory-rag`](skills/architecting-agent-memory-rag/SKILL.md) | 设计长期记忆与检索<br>Design memory and retrieval | 涉及跨会话用户记忆、RAG 或混合检索 |
| 工具与运行时 | [`designing-agent-tools-mcp`](skills/designing-agent-tools-mcp/SKILL.md) | 设计适合智能体调用的工具<br>Define tool and MCP contracts | 需要定义 MCP、CLI 参数、返回值或报错 |
| 工具与运行时 | [`engineering-async-realtime-agents`](skills/engineering-async-realtime-agents/SKILL.md) | 处理异步事件和实时交互<br>Handle asynchronous events | 输入来自 webhook、队列、语音流或 GUI |
| 工具与运行时 | [`hardening-agent-harness`](skills/hardening-agent-harness/SKILL.md) | 修复智能体运行时脆弱点<br>Harden agent runtimes | 出现提前结束、流卡死或错误恢复失效 |
| 任务编排 | [`orchestrating-multi-agent-workflows`](skills/orchestrating-multi-agent-workflows/SKILL.md) | 决定是否采用多智能体架构<br>Design agent workflows | 需要划分角色、协作顺序或复核协议 |
| 任务编排 | [`loop-goal`](skills/loop-goal/SKILL.md) | 持续推进目标并逐项验收<br>Run or resume a goal until checks pass | 用户要开启目标模式或从检查点继续执行到验收 |
| 任务编排 | [`managing-agent-todos`](skills/managing-agent-todos/SKILL.md) | 跨批次记录任务进度<br>Track persistent batch progress | 需要计数、持久状态或压缩后恢复 |
| 审计与评测 | [`auditing-agent-skills`](skills/auditing-agent-skills/SKILL.md) | 审计现有技能及其触发边界<br>Audit or pressure-test skills | 扫描结构、发现触发冲突或做独立行为压测 |
| 审计与评测 | [`distilling-prompt-techniques`](skills/distilling-prompt-techniques/SKILL.md) | 从提示词和技能中蒸馏可复用技巧<br>Extract reusable prompt techniques | 要找关键原句、决策原理、迁移方法和边界 |
| 审计与评测 | [`evaluating-evolving-agents`](skills/evaluating-evolving-agents/SKILL.md) | 衡量模型和智能体改动<br>Compare agent evaluations | 比较评测结果、设计评分规则或成对实验 |

### Analysis and collaboration · 分析与协作

| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |
| --- | --- | --- | --- |
| 判断与取舍 | [`analyzing-risk-decisions`](skills/analyzing-risk-decisions/SKILL.md) | 量化不确定条件下的损益<br>Compare uncertain payoffs | 方案有概率、损失或风险阈值需要比较 |
| 判断与取舍 | [`unknown-unknowns`](skills/unknown-unknowns/SKILL.md) | 发现技术方案中遗漏的关键前提<br>Find hidden technical assumptions | 需要挑战架构选择、领域惯例或技术前提 |
| 判断与取舍 | [`yc-rejection-simulator`](skills/yc-rejection-simulator/SKILL.md) | 审查创业想法和商业证据<br>Critique a startup pitch | 用户要求用 YC 视角质疑产品、市场或申请材料 |
| 多方协作 | [`model-council`](skills/model-council/SKILL.md) | 综合多个模型的独立意见<br>Compare multiple models | 明确要求跨模型会诊、比对或综合结论 |
| 多方协作 | [`parallel-swarm`](skills/parallel-swarm/SKILL.md) | 在当前会话分派并发任务<br>Run parallel workers on request | 用户明确要求多个执行者并发处理，且宿主允许 |
| 资料分析 | [`synthesizing-time-series-chronicles`](skills/synthesizing-time-series-chronicles/SKILL.md) | 把时间记录整理成编年史<br>Summarize events over time | 有带时间戳的事件、遥测或版本历史 |
| 资料分析 | [`file-singlify`](skills/file-singlify/SKILL.md) | 找出重复文件与目录<br>Find duplicate files | 需要只读查重并提出保留方案 |

### Lessons and video · 教学与视频

| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |
| --- | --- | --- | --- |
| 课程与旁白 | [`english-course-director`](skills/english-course-director/SKILL.md) | 从教材图片制作完整英语课<br>Produce a narrated English lesson | 需要教学节奏、跟读留白和成片验收 |
| 课程与旁白 | [`elevenlabs-text-to-speech`](skills/elevenlabs-text-to-speech/SKILL.md) | 生成带时间戳的旁白<br>Synthesize narration with timestamps | 已有准确讲稿及获授权的音色、密钥和预算 |
| 场景与渲染 | [`heygen-hyperframes`](skills/heygen-hyperframes/SKILL.md) | 编排 HTML 场景和时间轴<br>Compose HTML scenes | 要创建或修改画面结构与动画节奏 |
| 场景与渲染 | [`heygen-hyperframes-cli`](skills/heygen-hyperframes-cli/SKILL.md) | 检查、预览和渲染项目<br>Render or diagnose video | 已有 HyperFrames 工程，需要本地执行或排错 |
| 音轨与素材 | [`heygen-media-use`](skills/heygen-media-use/SKILL.md) | 混合已有音轨和素材<br>Mix existing tracks | 需要音量闪避、背景音乐或素材定位 |

<!-- skill-index:end -->

For a full lesson, use the [five core skills](docs/usage.md#lessons-and-video). Local rendering needs Node.js 22.19+, FFmpeg, and FFprobe.

[英语课制作](docs/usage.zh-CN.md#教学与视频)需要五个核心技能。旁白需有 ElevenLabs 密钥、音色授权和预算。

<a id="skill-routing-and-migration"></a>
<a id="技能路由与迁移"></a>

## Migration

Replace `$find-blind-spots` with `$unknown-unknowns`. In Claude Code, use `/polish:unknown-unknowns`.
The old command no longer works.

`find-blind-spots` 已改名为 `unknown-unknowns`，旧命令不再保留。直接描述任务仍可自动匹配。

The four aliases below remain available through 0.9. Each standalone legacy entry includes a short fallback.

0.9 系列保留下表中的四个旧名称。单装旧入口提供简版流程，完整流程请安装目标技能。旧名和新名共用一份计数。

| Legacy name 旧名 | Current skill 目标 | Mode 使用模式 |
| --- | --- | --- |
| [`project-bug-hunting`](skills/project-bug-hunting/SKILL.md) | `find-a-bug` | [Repository sweep · 全仓七类契约检查](skills/find-a-bug/references/repository-sweep.md) |
| [`session-ketchup`](skills/session-ketchup/SKILL.md) | `i-have-adhd-actionable-output` | [Read-only recap · 当前会话进度与待决事项](skills/i-have-adhd-actionable-output/references/current-session.md) |
| [`superpowers-verification-before-completion`](skills/superpowers-verification-before-completion/SKILL.md) | `before-git-push` | [Evidence only · 仅核验证据，不做发布评审](skills/before-git-push/references/verification.md) |
| [`superpowers-writing-skills`](skills/superpowers-writing-skills/SKILL.md) | `auditing-agent-skills` | [Pressure tests · 独立对照行为压测](skills/auditing-agent-skills/references/pressure-testing/guide.md) |

## Maintenance

In a checkout, ask your agent to run `update-and-sync` or `update-and-sync google-stitch-frontend-taste-design`.

在仓库内可检查全部上游或指定技能。参见[维护流程](docs/update-and-sync.md)、[上游映射](upstream-sources.json)和[第三方声明](THIRD_PARTY_NOTICES.md)。

Edit [the catalog](docs/skill-routing.csv) and the relevant [skill files](skills/). Use Python 3.10+ with PyYAML.

调整分类、触发条件或示例计数后，重新生成索引和图表并验证。运行 [Notebook](docs/skill-routing.ipynb) 可复算比例和导出自定义 HTML。

```bash
python3 -B scripts/generate_skill_routing_sankey.py
python3 -B scripts/validate_skill_routing.py
```
