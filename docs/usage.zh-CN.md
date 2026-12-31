# polish 使用指南

[技能索引](../README.md#skills) · [English](usage.md)

下文保留典型用例和技术细节。要查全部技能的触发条件、边界和反例，请下载[交互页](skill-routing.html)后打开。

[缺陷与交付](#缺陷与交付) · [开发与设计](#开发与设计) · [写作与会话](#写作与会话) · [智能体工程](#智能体工程) · [分析与协作](#分析与协作) · [教学与视频](#教学与视频)

## 缺陷与交付

### `find-a-bug`

使用 `find-a-bug` 定位已知故障或从模块边界和契约出发排查未知缺陷。改写自用户提供的 **Uncertainty-First Planning Protocol**：区分 `VERIFIED`、`USER-STATED`、`INFERRED` 和 `UNKNOWN`，保留竞争解释，优先验证最可能改变下一步动作的 1–3 个未知数。

根据项目实际文件、契约、工具和运行状态选择调查方法。每轮报告 `GO`、`TEST FIRST`、`ASK USER`、`LIMITED EXPERIMENT` 或 `STOP` 门槛，以及证据边界和下一检查点。在 Git 仓库内确认 bug 根因后，会通过 `scripts/prompt-regression-commit.sh` 提示是否继续定位引入该问题的 **regression commit**（交互终端默认倒数 30 秒，超时或全自动/非交互模式下默认不阻塞自动寻找）。已要求修复且证据充分时继续修复；本轮没有发现已确认 bug 也是有效结论。

示例：`使用 $find-a-bug 从仓库模块边界出发做探索性缺陷排查，先验证关键未知数，确认 bug 后一并定位引入它的 regression commit。` Claude Code 中可用 `/polish:find-a-bug`。

完整流程与输出契约见 [skills/find-a-bug/SKILL.md](../skills/find-a-bug/SKILL.md)。

### `find-a-bug` 全仓模式

用于没有现成报错时的项目级未知功能缺陷探索。将契约关系、运行场景、验证手段分开组织，建立项目地图、契约清单与候选问题池，覆盖文档与使用、接口与调用、配置与分派、数据与产物、状态与生命周期、版本与交付、测试与真实行为七组关系。

每个候选独立记录契约依据、适用条件、验证过程、替代解释、状态与影响；行为错误是否确认和根因是否确定分别记录。bpftrace、Python 监控和 GPU 观测是可选取证手段，必须校验探针有效性并说明覆盖限制。交付发现报告、可复现证据、已检查与未覆盖范围；没有确认缺陷也是有效结果。

示例：`使用 $find-a-bug 的全仓模式，在 30 分钟预算内探索这个 C++/Python 仓库中的未知功能缺陷，报告证据与覆盖边界。` Claude Code 中可用 `/polish:find-a-bug`。

入口见 [skills/find-a-bug/references/repository-sweep.md](../skills/find-a-bug/references/repository-sweep.md)，按需加载[契约关系](../skills/find-a-bug/references/contracts.md)、[运行时取证](../skills/find-a-bug/references/runtime-tracing.md)及[报告格式](../skills/find-a-bug/references/report-format.md)。

### `benchmark-checklist`

在报告加速或回退前，使用 `$benchmark-checklist` 核对测量证据。例如，“GPU 请求提交速率提高了，现有数据能支持完成吞吐提升的结论吗？” Claude Code 中使用 `/polish:benchmark-checklist`。

### `security-audit`

「对照季度权限复核制度，看看这份安全审计报告里哪些整改有证据支持，哪些还不能确认？」

[安全审计](../skills/security-audit/SKILL.md)可以复核安全设计、权限控制和已有审计记录。工单关闭只能证明流程状态。要确认整改生效，还需核对相应期间和环境的实际记录。
每项结论区分有证据支持、证据直接矛盾、证据不足和范围外。需要机器可读的结果时，可使用 [JSON 示例和格式检查工具](../skills/security-audit/references/report.md)。

只判断改动能否上线时用 `before-git-push`，排查智能体运行时故障时用 `hardening-agent-harness`。本技能不探测系统，也不签发合规认证。

### `polish-anything`

「把这份演示稿改到明天能直接汇报，导出 PDF 并逐页检查，发现问题就修好。」

[打磨与验收](../skills/polish-anything/SKILL.md)保留已验证的最佳版本，在相同条件下比较每次修改。新改动让结果变差时，只撤销自己做的修改，保护用户原有工作。

有[参考对象](../skills/polish-anything/references/reference-analysis.md)时，只对齐指定的特征。例如，按截图调整间距，保留原有品牌和交互。没有参考对象时，主智能体会依据专业标准和实际使用目标检查作品。

分析多个项目时，项目本身是比较对象。[复杂报告](../skills/polish-anything/references/information-design.md)先讲清主要关系和影响，再给出可追溯的证据。主智能体每轮都检查实际产物。

首次完成时，主智能体把成品视为初稿。条件允许时，它会调用一个使用相同模型、没有创作历史的全新子智能体，进行一次独立、只读的专业审查。无法委派时，它会换一种方法自查，并说明未做独立审查。审查意见经过核实后，优先修复最影响产品质感和工程质量的问题。没有实质问题就直接复验。

最终验收要打开或运行实际交付物。修改后重测受影响的部分。若仍有实质缺陷或无法验证必要条件，说明阻塞原因和影响，不宣称已经完成。

可与专业技能配合，按需查看[分领域验收示例](../skills/polish-anything/references/checks.md)。99% 表达品质追求，不代表测得的分数。快速草稿、机械修改和只读评审跳过这套流程。定稿不等于授权发布。

### `evaluating-deliverables`

「按需求盲评两版周报。哪些检查会让错误数据蒙混过关？先别改稿。」

[成品验收](../skills/evaluating-deliverables/SKILL.md)默认只读。先拿正确和错误样本检验同一条标准，再给出结论、依据和下一项最有用的验证。例如两稿都有七类计数，一稿用 75 个分类项次代替 68 个不同条目作分母。只数类别会让两稿同时过关。

两份独立文件可以用[盲评工具](../skills/evaluating-deliverables/scripts/blind_pair.py)随机分配 A、B。只把需求、验收标准、证据和两份副本交给评审者。共享目录里，评审者可能读到上层的对照表。无法隔离原稿与对照表，或稿内标记暴露了版本顺序时，要说明限制，按公开比较报告。

旧稿可以胜出，也可能平局、两稿均不合格或证据不足。如果只授权修正胜稿一处，保留原稿，对副本做这项修改。再次盲评要重新随机编号，换一位没看过上轮材料的评审者。平局时保留合格的原稿。

如果目标是直接改成可交付的定稿，用 `polish-anything`。如果要判断某次提交能否上线，用 `before-git-push`。

### `before-git-push`

在 `git push`、提 PR、上线之前运行。它以资深发布工程师 / SRE 视角，**只依据真实 diff** 走一遍固定清单：最发虚的一行、未验证假设与盲区、老用户数据兼容风险（缓存、数据库 schema/迁移、持久化格式、API 契约）、最可能击穿的失败路径，以及回滚 + feature toggle 是否就绪。

- **只审查、不执行。** 只产出建议与理由，是否 push 由人决定；绝不代替你执行 `git push`。
- **以 diff 为准。** 看不到真实 diff 就要求补充，绝不凭空评审。
- **结论落到 PUSH / HOLD。** 经反向验证（3 条反证并打分）后输出 `▶︎▶︎PUSH▶︎▶︎` 或 `▶︎▶︎HOLD▶︎▶︎`；HOLD 时写明第一件要修的事。没把握时倾向 HOLD。

详见 [skills/before-git-push/SKILL.md](../skills/before-git-push/SKILL.md)。

### `git-commit-message`

生成或检查 commit message、最终 squash 标题及 MR/PR 标题。根据用户指定目标和仓库证据选择平台，读取对应规范，优先遵守仓库 CONTRIBUTING 与 CI 规则。

- **GitLab：** 标准格式或团队约定的 Issue 前缀格式；验证、风险与追溯 footer；受控自动化提交例外。
- **GitHub：** 标准 Conventional Commits 格式；完整标题建议不超过 50 字符、硬上限 72；正文解释原因，footer 关联 Issue 或说明迁移。
- **基于证据：** 使用选定 diff 和已知验证结果，缺失信息明确说明，不虚构 Issue 或测试结果。仅生成信息不会执行暂存、提交、推送或修改 Git 配置。

Claude Code 中使用 `/polish:git-commit-message`；支持 skill 名称调用的环境中使用 `$git-commit-message`。例如：“根据暂存改动生成 GitLab 提交信息，关联 PROJ-1234。”

工作流与两套平台参考规范见 [skills/git-commit-message/SKILL.md](../skills/git-commit-message/SKILL.md)。

## 开发与设计

### `game-playtest`

试试 `$game-playtest 比较两个构建，在相同存档和路线下验证茶水间休息后体力是否恢复。`

用 `verify` 核对实际运行目标，按 F2 生成本地反馈包，使用 `capture` 读取。
`evaluate` 评估一次试玩，`compare` 对比两个会话的同一检查点。
[Godot 4 适配器](../skills/game-playtest/references/godot.md)需接入测试构建并通过配套工具启用。
已有录像也可直接按[评价指南](../skills/game-playtest/references/evaluation.md)分析。
没有真人试玩证据时，重玩意愿和乐趣评分留空。

### Google Stitch 前端审美工作流

`google-stitch-frontend-taste-design` 适配自
[`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills)，
运行时不依赖 Stitch 服务、MCP、project、screen 或上传链。用于建立或审查前端视觉方向，配套定量检查基线（`references/quantitative-checks.md`），并可生成可移植的 `DESIGN.md`，严格区分已确认事实、可逆假设与待决问题。固定的来源版本和 Apache-2.0 归属信息见 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。

### Prefixed Superpowers 工作流

直接说「另开工作区，保留未提交的代码」「帮我比较这两个设计方案」或「先写失败测试再修复」。Codex 可以根据任务匹配技能。验证与技能测试见[迁移表](../README.md#migration)。

这些 skills 适配自 [`obra/superpowers`](https://github.com/obra/superpowers)。固定的上游版本和 MIT license 见 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。

### Matt Pocock 模块设计

本技能改编自[`mattpocock/skills`](https://github.com/mattpocock/skills)。

`mattpocock-codebase-design` 统一深模块设计词汇（`module`、`interface`、`depth`、`seam`、`adapter`）、写前 `/architect` 与边界纪律，附 `DEEPENING.md` 与 `DESIGN-IT-TWICE.md`。

此外，在不引入重复触发的前提下，向现有 skills 隔离式补充了三组精选参考：

- `find-a-bug`：[references/feedback-loops.md](../skills/find-a-bug/references/feedback-loops.md) 与 [scripts/hitl-loop.template.sh](../skills/find-a-bug/scripts/hitl-loop.template.sh)（精选自 `mattpocock/skills` `diagnosing-bugs`）。
- `superpowers-test-driven-development`：[seam-and-slicing-guide.md](../skills/superpowers-test-driven-development/seam-and-slicing-guide.md)（精选自 `mattpocock/skills` `tdd`）。
- `google-stitch-frontend-taste-design`：[references/quantitative-checks.md](../skills/google-stitch-frontend-taste-design/references/quantitative-checks.md)（精选自 `nextlevelbuilder/ui-ux-pro-max-skill`）。

固定上游版本与 MIT 归属见 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)，面向后续 `update-and-sync` 的机器可读来源清单见 [upstream-sources.json](../upstream-sources.json)。

## 写作与会话

### `prompt-polish`

请它优化一段提问或任务描述。默认回复只有一个代码块，内含 `English Prompt` 和 `中文提示词`。两版都可以单独复制使用，原任务留给目标模型执行。

改写保留你的意图、语气和限制。清楚的请求可以很短。需要时，提示词会写明该核对哪些来源、如何验证结果、判断依赖哪些前提。只有缺少关键信息、无法继续时，才让目标模型追问。

多项约束或步骤相互依赖时，参见[改写示例](../references/strategies.md)。

### `consistent-term-translation-polish-guard`

适用于含专业术语、专有名词、行业黑话或缩写的中英双向翻译、双语摘要与译文润色。按“源词＋义项”锁定唯一主译名，区分近义概念，绑定缩写与已知全称，并确认尚未解决的核心术语歧义。英译中首次可标注原词及别名，后文统一；中译英保持自然表达和术语一致。

默认附五列《双向术语一致性对照表》，用户指定的严格格式或纯译文要求优先。沿用当前可见的系列术语表；新会话需提供可访问的术语约定，不承诺永久记忆。保留源文结构、格式与代码。

示例：`使用 $consistent-term-translation-polish-guard 把这份技术报告译成中文，沿用附件术语表，并检查全文术语一致性。` Claude Code 中使用 `/polish:consistent-term-translation-polish-guard`。

见 [skill 正文](../skills/consistent-term-translation-polish-guard/SKILL.md)。

### `i-have-adhd-actionable-output`

用于用户要求 ADHD 友好、易跟进的回答、简洁可执行的交接，或重新组织结论和进度
难以找到的回复。它精选迁移 `ayghri/i-have-adhd` 的核心内容，整合为一个按当前
任务生效的 skill：答案优先、步骤明确、进度可见、信息完整、错误陈述有据可查。

保留详细解释和精确输出格式，支持 agent 直接完成已授权工作；仅有未完成事项时
才给出下一步。不设五项硬上限，不推断诊断，不安装 hooks 或全局会话设置。
按照描述中的具体请求场景自动发现，使用一次不会开启永久模式。

示例：`使用 $i-have-adhd-actionable-output 把这些工作记录整理成清晰交接，保留每项状态，区分已验证和未验证。`
Claude Code 中使用 `/polish:i-have-adhd-actionable-output`。

见 [skill 正文](../skills/i-have-adhd-actionable-output/SKILL.md) 和
[上游归属](../THIRD_PARTY_NOTICES.md#i-have-adhd-actionable-output)。

### `takeover-agent-sessions`

适用于跨窗口排查哪些本地会话仍在运行、停在等待拍板、因重启或关窗中断遗留未完待办、或并发修改同一仓库，以及在任意 coding agent 中接手其他工具没干完的任务（支持 `claude`、`codex`、`cursor`、`windsurf`、`copilot`、`kiro`、`opencode`、`zed` 与 `devin`，覆盖 macOS、Windows、Linux 及 WSL 跨系统挂载）。

内置零第三方依赖的只读解析脚本 `skills/takeover-agent-sessions/scripts/takeover_session.py`（自动处理 SQLite `?mode=ro` 只读快照、`zstd` 压缩会话、Windsurf `.pb` AES-256-GCM 认证解密与 `CortexTrajectory` Protobuf 解析、VS Code Copilot 增量状态归约及密钥脱敏），提供零双写的 `radar` 态势巡检子命令（结合进程锁存活、尾帧状态、内置 `todo_write` / `TodoWrite` / `update_plan` 未完项及关联 `git worktree` / 触碰仓库自动分桶为运行中、中断遗留、等待回复与同仓并发占用），并提炼五要素 Takeover Brief 与仓库内 Git Checkpoint 及实时 `git status` / `git diff` 对账后继续施工。

示例：`使用 $takeover-agent-sessions 巡检本机等待处理或中断遗留的会话，读取当前仓库最近一次会话并核对磁盘改动后把剩下的测试跑完。` Claude Code 与 Devin CLI 中使用 `/polish:takeover-agent-sessions`。

见 [skill 正文](../skills/takeover-agent-sessions/SKILL.md) 和 [存储路径与解析坑点参考](../skills/takeover-agent-sessions/references/storage-and-pitfalls.md)。

## 智能体工程

### `distilling-prompt-techniques`

「逐个读这些技能，连同评审模板一起看。找出最能改变决策的原句，按价值排名，解释哪里能复用、哪里会失效。」

[提示词蒸馏](../skills/distilling-prompt-techniques/SKILL.md)会区分来源原句、中文改写和分析。先问“拿掉这句话，智能体会做出什么不同决定”，再用另一个领域的案例检验能否迁移。相同手法合并，互相冲突的建议要说明各自成立的条件。

[本地扫描工具](../skills/distilling-prompt-techniques/scripts/scan.py)可以列目录、查关键词、按文件和行号核验摘录。它只读文本，不执行样本。扫描命中数、实际读过的文件数和有原文证据的技能数要分开报告。核验通过只说明引文能定位。要判断行为是否真的改善，还需要对照实验。

逐个分析时，给每个指定技能和评审模板单独记一行。区分未读、无法取得和读过但未入选。扫描器会列出嵌套技能。用 `--all-skills` 核验所有发现的技能，或用 `--targets` 指定范围。例如要求主文件和评分模板分别有引文时，清单写成 `["x/SKILL.md", "x/agents/grader.md"]`。

仅检查技能结构和触发冲突用 `auditing-agent-skills`。只改写一条用户提问用 `prompt-polish`。

### AI Agent 与 Harness 工程系列（8 个 Skills）

系统提炼与重构自《深入理解 AI Agent：设计原理与工程实践》（[`bojieli/ai-agent-book`](https://github.com/bojieli/ai-agent-book) v3.0，Apache-2.0），将全书 10 章原理、实验证据与原附带 skills 的缺陷修复整合为 8 个自包含工程包：

1. `auditing-agent-skills` — 零依赖静态编译器与基线验证器（`scripts/audit_skills.py`：YAML 裸冒号、描述剧透、`#anchor` 锚点、跨技能 DAG 环路、重复文字规则转脚本、模糊完成条件/可逆操作打扰检测，以及 `--save-baseline` / `--verify-against` 真实产物防放宽验证）、大输出子 Agent 隔离与 `Audit / Polish` 双模改善。
2. `architecting-agent-context` — 无状态 API 循环、KV Cache 前缀冻结、各厂商思考块协议、代码状态栏成本估算器与五层压缩/隔离。
3. `designing-agent-tools-mcp` — ACI 防呆工具 schema、Agent 友好型 CLI 与验证脚手架指南（`references/agent-friendly-cli-guide.md`）、Code Mode 取舍、Unicode 参数保真、MCP 供应链防御与百级工具两阶段主动发现。
4. `hardening-agent-harness` — 附零依赖 Agent 代码库静态脆弱性扫描器（`scripts/scan_agent_repo.py`）与 `SHIP_HARNESS / BLOCK_HARNESS` 门禁，拦截超时硬编码假数据、流式静默卡死、退出钩子死亡螺旋、非幂等重发与跨厂商签名崩溃。
5. `orchestrating-multi-agent-workflows` — 新信息判据（`KEEP_SINGLE_AGENT` 门禁）、`load_skill` vs 换 `system`、Proposer–Reviewer / LoopX / MEA 循环、SQLite 原子 CAS 抢锁级联取消与四区虚拟文件系统。
6. `architecting-agent-memory-rag` — 双层用户记忆（`Advanced JSON Cards` + `User as Code` + 只增不改日志）、上下文感知混合 `BM25`/稠密 RRF 检索、`RAPTOR`/`GraphRAG`、检索层权限过滤与异源 PR 审核。
7. `engineering-async-realtime-agents` — 统一事件接入层（先落盘秒回 ACK + 三进度分离）、快慢双脑实时语音、Computer Use 视觉定位与坐标反算，以及生成式 UI + 数据层 RLS。
8. `evaluating-evolving-agents` — `Pass@k` / `Pass^k`、双控环境、McNemar/Bootstrap 配对显著性计算器、首错前缀回归与四载体/后训练分流。

## 分析与协作

### `unknown-unknowns`

「定时任务要从一台机器扩到三台，有什么我没想到的？」

四象限从两个维度看问题。一阶看你是否掌握具体知识。二阶看你是否清楚自己掌握了什么、还缺什么。

聚焦技术与工程盲区：特别适用于进入不熟悉的技术领域、语言/框架或陌生代码库时排查“我不熟的代码习惯（idioms）、框架潜规则或行业工程惯例”，也用于架构、技术选型、改造后恢复能力和同行工程实践差距审视。分别处理觉察、证据、信心和决策影响，明确“已知未知”不一定是关键假设；纯产品与非代码商业决策挑刺交由 `yc-rejection-simulator`。

默认只给一个最有价值的发现，附 ASCII 四象限表，每格按重要程度用 1、2、3 编号、最多三项，有几项列几项，无证据不凑数；随后说明依据、最小验证及通过／失败后的选择。当需求与对话完全未提及所属领域或综合系统天然绕不开的高权重规则／后期核心瓶颈（如分布式系统的通信延迟、连接稳定性与部分失败可靠性）时，会在 `Unknown Unknowns` 主动点亮 1–2 项最高价值的 `[领域隐含]` 必考项并保留残余未知兜底，客观指出方案缺口而不做“用户不懂”的心理揣测。隐式触发仅在关键决策处轻量检查，保留主任务；已处理事项不反复提醒。

示例：`使用 $unknown-unknowns，基于当前聊天和项目证据，找出这次架构改造最容易遗漏的一个上线后问题，并给出最小验证和结果分支。`
Claude Code 中使用 `/polish:unknown-unknowns`。

见 [skill 正文](../skills/unknown-unknowns/SKILL.md)、[认知模型与来源](../skills/unknown-unknowns/references/knowledge-model.md)、[决策视角](../skills/unknown-unknowns/references/decision-lenses.md) 和 [提示词策略取舍与来源](../skills/unknown-unknowns/references/prompt-strategies.md)。

### `analyzing-risk-decisions`

适用于存在不确定成本、收益或大额损失的多方案权衡（保险/延保配置、云服务 SLA/容灾备份、QA/CI 回归资源分配、AI 模型与工具档位选择、设备租买更新、分阶段验证投入）。强制区分 `fact`（合同与报价事实）、`estimate`（经验统计）、`assumption`（压力假设）与 `preference`（预算、承受线与风险偏好），按组合增量扣减免赔、比例、封顶及已赔余额，并在多期持有决策中计入当前退出机会成本、剔除沉没成本。

内置零外部依赖的可审计计算脚本 `skills/analyzing-risk-decisions/scripts/decision_engine.py`，支持四种子命令：`compare`（期望净损失、增量 RTP、深尾部 `VaR`/`ES`、缓冲突破概率、CARA 确定等价损失 $CE_R$ 与严格支配检测）、`invert`（反推回本概率 $p^*$、解析保留价格 $P^*(R)$、无差异风险承受参数 $R^*$ 分段与预算—尾部 Pareto 前沿）、`calibrate`（由取舍题反推一致 $[R_{\min}, R_{\max}]$ 区间并定位矛盾回答）与 `cashflow`。

示例：`使用 $analyzing-risk-decisions 在含共同故障状态的单 AZ、多 AZ 与跨区容灾方案间反推满足 0.5% 尾部突破上限的最低成本，并给出选择切换边界。` Claude Code 中使用 `/polish:analyzing-risk-decisions`。

见 [skill 正文](../skills/analyzing-risk-decisions/SKILL.md) 和 [JSON Schema 与领域模式](../skills/analyzing-risk-decisions/references/schemas-and-patterns.md)。

### `yc-rejection-simulator`

直接粘贴创业想法、路演材料、商业计划或 YC 申请，也可以上传附件。独立模拟评审会在首句点明核心问题、证据缺口或最大风险，给出最多三条有据可查的质疑和一个能改变判断的测试。它不预测录取结果。

中文回答用短句说清判断和感受。专名、术语和指标用英文。比如，“你给的是 p50 latency。我担心有些用户还得等很久。你测过 p95 latency 吗？”

评审会选一个足以改变判断的问题追问。只有想法时，问最近发生的具体经历。有原型时，对比同一个任务用新旧办法怎么做。已有用户时，追问他们实际做了什么。

- `用 $yc-rejection-simulator 挑一下这份方案的毛病。` 默认得到精简短评。
- 加上 `展开依据`，查看最强成立理由、逐条质疑的证据和能推翻质疑的结果。
- 加上 `带评分`，文末会分别给出 Problem 和 Solution 两项评分（0–100）及依据。
- 指定 `反向推演`，则跳过拒信，用三幕写出从窄切口到意外扩张、再到规模化的可能路径。

Claude Code 中使用 `/polish:yc-rejection-simulator`。也可用它审视产品闭环、市场假设与非代码决策。工程和架构盲区交给 `unknown-unknowns`。

见 [skill 正文](../skills/yc-rejection-simulator/SKILL.md)。

### `parallel-swarm`

「用 $parallel-swarm 并行检查 API、测试和文档。」

[主 Agent](../skills/parallel-swarm/SKILL.md#choose-models-before-dispatch) 会列出每个子任务、建议模型和推理强度，集中询问尚未指定的模型，等你回答后再启动整批任务。
你可以回复「全部跟主模型」，也可以说「API 用模型甲，测试和文档用模型乙」。如果宿主不支持你的选择，主 Agent 会说明限制，请你另选。

「开 10 个子 Agent，模型甲和模型乙各一半，只允许这两个模型。」

这表示甲 5 个、乙 5 个，分批执行也按整次任务累计。甲不可用时，不能改成乙 10 个，也不能用第三个模型补位。
如果宿主无法锁定模型，整批先不启动。若总数是 9 个，主 Agent 会先问多出的 1 个给谁。

[上下文传递](../skills/parallel-swarm/SKILL.md#choose-the-worker-context)与模型选择分开。默认情况下，这 10 个子 Agent 都从新上下文开始，收到相同的公共目标、约束、已核实的事实和来源，再各自收到任务说明。选「全部跟主模型」也不会自动带入聊天记录。

任务彼此独立时，可以说「只发各自的任务说明」。需要完整历史时，明确说「继承完整对话」。如果完整历史和指定模型无法同时使用，主 Agent 会在启动前请你选择兼容的方案。

### `model-council`

适用于需要多模型讨论综合结果、询问多个模型对争议问题的看法，或面对冷门/长尾领域（底层寄存器/固件、生僻协议标准、跨学科边缘细节）需要跨模型预训练知识分布接力的场景。多 Agent 应用代码架构设计分流至 `orchestrating-multi-agent-workflows`；显式收益/损失概率与 CARA 数学反推分流至 `analyzing-risk-decisions`。

深度融合三种多模型范式的互补长板：**Model Council**（首轮跨模型家族零串通盲审，结构化映射共识、冲突断层与 `1/N` 独有发现）、**Multiagent**（最多 1 轮跨知识缝隙交叉核验与片段拼接）与 **Devin Fusion**（`1x` 无倾向 Fact Pack 侦察避免 $N$ 倍重复扫仓、持久缓存隔离，以及带「按序尝试保留首个通过方案」阶梯的 `Lead -> Sidekick` 执行简报）。内置零第三方依赖脚本 `skills/model-council/scripts/council_runner.py`，提供密钥脱敏的本机多模型通道探测（`probe`）、白名单 `shell=False` 并行盲审派发（`dispatch`，含 `--dry-run` 倾向性污染静态检查）以及反多数票暴政认知账本（`ledger`，自动识别同族回声 `HOMOGENEOUS_ECHO_WARNING`、保护具体 `1/N` 长尾锚点 `PROTECT_1_OF_N`，并拦截单模型降级下的伪共识）。

示例：`使用 $model-council 就这个冷门 Amlogic CEC 待机唤醒竞态组织异构多模型盲审与知识接力，核验 1/N 寄存器锚点并输出 Fusion 执行简报。` Claude Code 与 Devin CLI 中使用 `/polish:model-council`。

见 [skill 正文](../skills/model-council/SKILL.md)、[中英双语技术架构与流程图](../skills/model-council/README.md) 和 [三范式融合原理、提示契约与 Schema 参考](../skills/model-council/references/paradigm-synthesis-and-schemas.md)。

### `synthesizing-time-series-chronicles`

适用于把任意带时间戳的数据集或事件流（故障复盘记录、Git/发布演进日志、RFC/架构决策流、工单与用户反馈、行业/监管事件归档或论文专利库）系统提炼为跨期趋势研判、桑基流向与速度热力可视化，以及可持续增量更新的多章节编年史或欧美教材风合编 PDF。单次延迟/吞吐加速比验证则交由 `benchmark-checklist`。

内置零第三方依赖的 Python 标准库引擎 `skills/synthesizing-time-series-chronicles/scripts/chronicle_engine.py`，自动区分「事件切片口径」与「唯一实体去重口径」、识别不完整首尾边界周期（`*`）、基于多标签共现计算质量守恒 Sinkhorn 跨期转移流矩阵、判定微观子信号生命周期状态（点燃、达峰、高位稳态、沉淀基建、衰退），输出零标签碰撞的 5 图正交矢量 SVG 套件，并提供跨年列动态扩展的 `AUTO-SYNC` 章节同步与金额安全的 Typst 排版转译。

示例：`使用 $synthesizing-time-series-chronicles 分析过去三年的线上故障复盘记录，生成季度 Sinkhorn 桑基流向图与子根因热力图，并合编成活体可靠性编年史 PDF。` Claude Code 与 Devin CLI 中使用 `/polish:synthesizing-time-series-chronicles`。

见 [skill 正文](../skills/synthesizing-time-series-chronicles/SKILL.md) 和 [视觉语法、Schema 与 Typst 版式参考](../skills/synthesizing-time-series-chronicles/references/visual-grammar-and-typst.md)。

### `file-singlify`

把它指向某个磁盘、目录或挂载路径。它会找出因多次复制、备份、同步、迁移产生的重复文件和整目录重复副本，并生成「单副本化」方案：每组保留一份 canonical copy，其余映射到它。

- **默认只读、dry-run。** 绝不删除、移动、覆盖、改写、建硬/软链接。任何破坏性操作都是独立的、需用户明确确认的一步。
- **目录优先。** 整个目录被多次复制是最大空间浪费来源，所以先做目录级冗余检测和展示，再对候选文件做 hash。
- **hash 确认。** 文件名/大小/时间只用于筛候选；最终「相同」结论来自内容 hash（`md5`、`sha256` 或 `both`）。

扫描逻辑在 `skills/file-singlify/scripts/scan_file_singlify.py`（支持 markdown/json/csv 输出）。详见 [skills/file-singlify/references/matching-rules.md](../skills/file-singlify/references/matching-rules.md) 与 [skills/file-singlify/references/safety-rules.md](../skills/file-singlify/references/safety-rules.md)。

## 教学与视频

### 英语教学视频制作

`heygen-` 与 `elevenlabs-` 前缀表明来源。首版移植两个上游仓库中的四个外部 Skill，另加本地业务 Skill `english-course-director`。

| 职责 | Skill |
| --- | --- |
| HTML 场景与渲染契约 | `heygen-hyperframes` |
| 检查、预览、本地渲染与恢复 | `heygen-hyperframes-cli` |
| 已有素材、混音与音量闪避 | `heygen-media-use` |
| 旁白生成及实际音频对齐 | `elevenlabs-text-to-speech` |
| 教学规则与三项验收 | `english-course-director` |

使用 `$english-course-director` 从教材图片制作课程；Claude Code 使用 `/polish:english-course-director`。
按单个 Skill 安装时，请同时安装上述五项。
只安装教学相关技能时，在终端执行以下命令。

```bash
npx skills add host452b/polish --skill heygen-hyperframes --skill heygen-hyperframes-cli --skill heygen-media-use --skill elevenlabs-text-to-speech --skill english-course-director
```

HyperFrames CLI 独立固定版本，本地渲染要求 Node.js 22.19+、FFmpeg 和 FFprobe。
ElevenLabs 合成需要已有授权的 API Key、音色与预算。
时间轴流程使用带时间戳接口，普通音频合成示例不会自动返回对齐数据。

未捆绑可选 registry、样片重建、Emil 或 Scribe Skill。
仓库不包含虚构 Golden Sample，也不假设模型具有宿主未提供的视听工具。
无法检查最终成片及其音轨时，必须报告未验证。
来源提交与本地改动见 [第三方声明](../THIRD_PARTY_NOTICES.md) 及各 Skill 的 `PROVENANCE.md`。
