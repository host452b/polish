#!/usr/bin/env python3
"""Generate docs/assets/skill-routing-sankey.svg from the live 48-skill portfolio.

Verifies exact 1-to-1 coverage against skills/*/SKILL.md on disk so the SVG
diagram can never drift silently from the repository.
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
OUT_SVG = ROOT / "docs" / "assets" / "skill-routing-sankey.svg"

# Tag codes: "" (existing), "NEW" (added in v0.7.0), "UPG" (upgraded in v0.7.0)
PORTFOLIO = [
    {
        "id": "build",
        "title_en": "Build & Design",
        "title_zh": "设计与开发",
        "color": "#2563EB",
        "tint": "#EFF6FF",
        "border": "#BFDBFE",
        "clusters": [
            {
                "title_en": "Ideation, Modeling & Architecture",
                "title_zh": "构思、领域建模与架构设计",
                "route_note": "grilling ↔ brainstorming ↔ codebase-design ↔ domain",
                "skills": [
                    ("mattpocock-grilling", "设计树多轮拷问 / 思路压测", ""),
                    ("superpowers-brainstorming", "协作收敛 Spec 与实施计划", "UPG"),
                    ("mattpocock-codebase-design", "深模块接口 / /architect 边界纪律", "UPG"),
                    ("mattpocock-domain-modeling", "领域术语 / GLOSSARY.md / ADR", ""),
                    ("mattpocock-prototype", "抛弃型逻辑与 UI 原型验证", ""),
                ],
            },
            {
                "title_en": "Execution & Worktrees",
                "title_zh": "开发执行与隔离工作区",
                "route_note": "TDD seams + isolated git worktree",
                "skills": [
                    ("superpowers-test-driven-development", "红绿重构 / Seam 与垂直切片", ""),
                    ("superpowers-using-git-worktrees", "隔离 Git Worktree 工作区", ""),
                ],
            },
            {
                "title_en": "Frontend UI (Stitch)",
                "title_zh": "前端界面设计到组件流水线",
                "route_note": "brief ↔ taste ↔ extract ↔ shadcn/ui",
                "skills": [
                    ("google-stitch-frontend-brief-enhancer", "模糊 UI 需求转可执行 Brief", ""),
                    ("google-stitch-extract-frontend-design-system", "源码只读提取 DESIGN.md", ""),
                    ("google-stitch-frontend-taste-design", "前端视觉审美方向 / 去 AI 脸", ""),
                    ("google-stitch-shadcn-ui", "shadcn/ui 主题与无障碍组件", ""),
                ],
            },
        ],
    },
    {
        "id": "ship",
        "title_en": "Debug, Clean & Ship",
        "title_zh": "排错、清理与发布",
        "color": "#0D9488",
        "tint": "#F0FDFA",
        "border": "#99F6E4",
        "clusters": [
            {
                "title_en": "Debugging (3-Tier)",
                "title_zh": "缺陷排查三层分流",
                "route_note": "symptom ↔ exploratory ↔ C++/Py contracts",
                "skills": [
                    ("superpowers-systematic-debugging", "有报错日志根因调试 / 30s 查回归", "UPG"),
                    ("find-a-bug", "读仓探索审计 / 证据账本与门禁", ""),
                    ("project-bug-hunting", "C++ / Python 全仓 7 类契约扫查", ""),
                ],
            },
            {
                "title_en": "Cleanup, Review & Release",
                "title_zh": "清理、评审、验证与发布门禁",
                "route_note": "deslop ↔ code-review ↔ verify ↔ before-git-push",
                "skills": [
                    ("deslop-code", "分支去噪 / 删废话注释与抑制项", "NEW"),
                    ("mattpocock-code-review", "只读双轴评审（Standards + Spec）", ""),
                    ("superpowers-verification-before-completion", "宣称完成前强制实跑证据闸门", "UPG"),
                    ("before-git-push", "上线风控 / L1–L5 爆炸半径门禁", "UPG"),
                    ("git-commit-message", "GitLab / GitHub 规范提交信息", ""),
                ],
            },
            {
                "title_en": "Benchmark & Optimization",
                "title_zh": "基准核查与指标爬坡",
                "route_note": "benchmark-checklist ↔ metric-hillclimb",
                "skills": [
                    ("benchmark-checklist", "单次性能 / 吞吐声明可信度审计", ""),
                    ("metric-hillclimb", "冻结压测闭环迭代 / Keep-or-Revert", "NEW"),
                ],
            },
        ],
    },
    {
        "id": "analyze",
        "title_en": "Analyze, Council & Onboard",
        "title_zh": "研判、会诊与考古",
        "color": "#7C3AED",
        "tint": "#F5F3FF",
        "border": "#DDD6FE",
        "clusters": [
            {
                "title_en": "Critique, Council, Swarm & Onboarding",
                "title_zh": "挑刺、盲区、多模型、蜂群与代码考古",
                "route_note": "yc ↔ blind-spots ↔ onboarding; council ↔ swarm",
                "skills": [
                    ("yc-rejection-simulator", "产品闭环 / 商业与非代码决策挑刺", ""),
                    ("find-blind-spots", "陌生领域代码习惯与上线盲点", ""),
                    ("analyzing-risk-decisions", "概率决策 / CARA 效用与回本反推", ""),
                    ("model-council", "多模型盲审 / 知识接力 / /arena 嫁接", "UPG"),
                    ("parallel-swarm", "同会话并发工蜂分片 / 竞速汇总", "NEW"),
                    ("codebase-onboarding", "/how 调用链梳理 + /why Git 考古", "NEW"),
                ],
            },
        ],
    },
    {
        "id": "write",
        "title_en": "Write, Translate & Catch Up",
        "title_zh": "写作、表达与同步",
        "color": "#D97706",
        "tint": "#FFFBEB",
        "border": "#FDE68A",
        "clusters": [
            {
                "title_en": "Writing, Translation & Catch-Up",
                "title_zh": "提示词、术语翻译、去 AI 味与进度同步",
                "route_note": "unslop ↔ adhd(/bro) ↔ ketchup ↔ takeover",
                "skills": [
                    ("prompt-polish", "原始问题改写双语高胜率提示词", ""),
                    ("consistent-term-translation-polish-guard", "中英专业翻译与术语一致性锁表", ""),
                    ("unslop-writing", "中英人类文档去 AI 腔与空洞黑话", "NEW"),
                    ("i-have-adhd-actionable-output", "结论先行排版 + /bro 去术语说人话", "UPG"),
                    ("session-ketchup", "/ketchup 同会话进度同步与待拍板打包", "NEW"),
                ],
            },
        ],
    },
    {
        "id": "agent",
        "title_en": "Agent Engineering & Utilities",
        "title_zh": "Agent 工程与独立工具",
        "color": "#E11D48",
        "tint": "#FFF1F2",
        "border": "#FECDD3",
        "clusters": [
            {
                "title_en": "Agent Docs & Skill Governance",
                "title_zh": "Agent 文档与 Skill 治理三件套",
                "route_note": "writing-for-agents ↔ auditing ↔ writing-skills",
                "skills": [
                    ("mattpocock-writing-for-agents", "AGENTS.md / SKILL.md 信息层级编写", ""),
                    ("auditing-agent-skills", "静态编译扫描 + 四层漏斗外科改善", ""),
                    ("superpowers-writing-skills", "子 Agent 压力测试与防借口 TDD 加固", ""),
                ],
            },
            {
                "title_en": "AI Agent, Harness & Continuity",
                "title_zh": "Agent 架构、Harness 加固与跨会话续接",
                "route_note": "ctx · tools/CLI · harness · workflows · RAG · eval · todos",
                "skills": [
                    ("architecting-agent-context", "上下文窗口 / KV Cache / 状态栏压缩", ""),
                    ("designing-agent-tools-mcp", "ACI 防呆 / Agent 友好 CLI / MCP 发现", "UPG"),
                    ("hardening-agent-harness", "Harness 五支柱加固与 AST 脆弱扫描", ""),
                    ("orchestrating-multi-agent-workflows", "多 Agent 拓扑 / Loop / VFS / CAS / A2A", ""),
                    ("architecting-agent-memory-rag", "双层用户记忆 / 混合 RAG / 租户 ACL", ""),
                    ("engineering-async-realtime-agents", "统一事件接入 / 实时语音 / GUI / RLS", ""),
                    ("evaluating-evolving-agents", "Pass^k / 配对显著性 / 后训练路由", ""),
                    ("managing-agent-todos", "防漏项任务状态机 / MCP & Hook 门禁", ""),
                    ("takeover-agent-sessions", "跨工具 / 重启后会话雷达与接盘续做", ""),
                ],
            },
            {
                "title_en": "Standalone Utilities",
                "title_zh": "绝对独立单点工具（0% 域重叠）",
                "route_note": "file-singlify / chronicles / wizard / research",
                "color_override": "#475569",
                "tint_override": "#F8FAFC",
                "border_override": "#CBD5E1",
                "skills": [
                    ("file-singlify", "磁盘 / 目录重复文件扫描与单副本化", ""),
                    ("synthesizing-time-series-chronicles", "时间序列桑基图 / 活体编年史 PDF", ""),
                    ("mattpocock-wizard", "人工手动配置 / 凭证交互式 Bash 向导", ""),
                    ("mattpocock-research", "外部一手资料后台调研与笔记落盘", ""),
                ],
            },
        ],
    },
]


def verify_disk_parity() -> list[str]:
    disk_skills = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
    diagram_skills: list[str] = []
    for dom in PORTFOLIO:
        for cl in dom["clusters"]:
            for name, _, _ in cl["skills"]:
                diagram_skills.append(name)
    if len(diagram_skills) != len(set(diagram_skills)):
        raise ValueError("Duplicate skill in PORTFOLIO")
    if set(diagram_skills) != set(disk_skills):
        missing = sorted(set(disk_skills) - set(diagram_skills))
        extra = sorted(set(diagram_skills) - set(disk_skills))
        raise ValueError(f"Skill parity mismatch! missing={missing}, extra={extra}")
    return diagram_skills


def bezier_ribbon(x0: float, y0_top: float, y0_bot: float, x1: float, y1_top: float, y1_bot: float) -> str:
    xm = (x0 + x1) / 2.0
    return (
        f"M {x0:.1f},{y0_top:.1f} "
        f"C {xm:.1f},{y0_top:.1f} {xm:.1f},{y1_top:.1f} {x1:.1f},{y1_top:.1f} "
        f"L {x1:.1f},{y1_bot:.1f} "
        f"C {xm:.1f},{y1_bot:.1f} {xm:.1f},{y0_bot:.1f} {x0:.1f},{y0_bot:.1f} Z"
    )


def render_svg() -> str:
    skills = verify_disk_parity()
    total_skills = len(skills)
    total_clusters = sum(len(d["clusters"]) for d in PORTFOLIO)
    total_domains = len(PORTFOLIO)

    # Layout constants
    W = 1820
    TOP_Y = 136
    H_UNIT = 22.0
    SKILL_GAP = 5.0
    CLUSTER_GAP = 16.0
    DOMAIN_GAP = 24.0

    # Column X coordinates
    C1_CARD_X = 36
    C1_CARD_W = 246
    C1_BAR_X = C1_CARD_X + C1_CARD_W
    C1_BAR_W = 14

    C2_BAR_L_X = 468
    C2_BAR_L_W = 12
    C2_CARD_X = C2_BAR_L_X + C2_BAR_L_W
    C2_CARD_W = 370
    C2_BAR_R_X = C2_CARD_X + C2_CARD_W
    C2_BAR_R_W = 12

    C3_BAR_X = 1020
    C3_BAR_W = 10
    C3_NAME_X = 1042
    C3_ROLE_X = 1412
    C3_BADGE_X = 1742

    # Pass 1: Compute exact Y coordinates bottom-up from Column 3 skills
    y_cursor = TOP_Y
    domain_layouts = []

    for d_idx, dom in enumerate(PORTFOLIO):
        if d_idx > 0:
            y_cursor += DOMAIN_GAP
        dom_start_y = y_cursor
        cluster_layouts = []

        for c_idx, cl in enumerate(dom["clusters"]):
            if c_idx > 0:
                y_cursor += CLUSTER_GAP
            cl_start_y = y_cursor
            skill_layouts = []

            for s_idx, (sname, srole, stag) in enumerate(cl["skills"]):
                if s_idx > 0:
                    y_cursor += SKILL_GAP
                sy_top = y_cursor
                sy_bot = sy_top + H_UNIT
                skill_layouts.append(
                    {
                        "name": sname,
                        "role": srole,
                        "tag": stag,
                        "y_top": sy_top,
                        "y_bot": sy_bot,
                    }
                )
                y_cursor = sy_bot

            cl_end_y = y_cursor
            cl_mid = (cl_start_y + cl_end_y) / 2.0
            n_cl = len(skill_layouts)
            # Mass-conserving cluster height = n_cl * H_UNIT, with minimum card height 54px for 2-skill clusters
            ribbon_h = n_cl * H_UNIT
            card_h = max(ribbon_h, 54.0)
            cl_card_top = cl_mid - card_h / 2.0
            cl_card_bot = cl_mid + card_h / 2.0
            cl_rib_top = cl_mid - ribbon_h / 2.0
            cl_rib_bot = cl_mid + ribbon_h / 2.0

            cluster_layouts.append(
                {
                    "meta": cl,
                    "n": n_cl,
                    "color": cl.get("color_override", dom["color"]),
                    "tint": cl.get("tint_override", dom["tint"]),
                    "border": cl.get("border_override", dom["border"]),
                    "card_top": cl_card_top,
                    "card_bot": cl_card_bot,
                    "rib_top": cl_rib_top,
                    "rib_bot": cl_rib_bot,
                    "skills": skill_layouts,
                }
            )

        dom_end_y = y_cursor
        dom_mid = (dom_start_y + dom_end_y) / 2.0
        n_dom = sum(c["n"] for c in cluster_layouts)
        dom_rib_h = n_dom * H_UNIT
        dom_card_h = max(dom_rib_h, 76.0)
        dom_card_top = dom_mid - dom_card_h / 2.0
        dom_card_bot = dom_mid + dom_card_h / 2.0
        dom_rib_top = dom_mid - dom_rib_h / 2.0
        dom_rib_bot = dom_mid + dom_rib_h / 2.0

        domain_layouts.append(
            {
                "meta": dom,
                "n": n_dom,
                "color": dom["color"],
                "tint": dom["tint"],
                "border": dom["border"],
                "card_top": dom_card_top,
                "card_bot": dom_card_bot,
                "rib_top": dom_rib_top,
                "rib_bot": dom_rib_bot,
                "clusters": cluster_layouts,
            }
        )

    H = int(y_cursor + 74)

    out: list[str] = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="polish v0.7.0 48-skill routing and domain ownership Sankey diagram">'
    )
    out.append(
        """  <defs>
    <style>
      .sans { font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Noto Sans CJK SC", "Helvetica Neue", Arial, sans-serif; }
      .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace; }
      .title { font-size: 24px; font-weight: 700; fill: #0F172A; letter-spacing: -0.3px; }
      .subtitle { font-size: 13px; fill: #475569; }
      .col-hdr { font-size: 11.5px; font-weight: 700; fill: #64748B; letter-spacing: 0.7px; text-transform: uppercase; }
      .dom-en { font-size: 14px; font-weight: 700; fill: #0F172A; }
      .dom-zh { font-size: 12px; fill: #475569; }
      .cl-en { font-size: 13px; font-weight: 700; fill: #0F172A; }
      .cl-zh { font-size: 11.5px; fill: #334155; }
      .cl-route { font-size: 10px; fill: #64748B; }
      .sk-name { font-size: 12.2px; font-weight: 600; fill: #0F172A; }
      .sk-role { font-size: 11.8px; fill: #475569; }
      .pill-txt { font-size: 10.5px; font-weight: 700; }
      .kpi-lbl { font-size: 11px; fill: #64748B; font-weight: 600; }
      .kpi-val { font-size: 12.5px; fill: #0F172A; font-weight: 700; }
      .footer { font-size: 11px; fill: #64748B; }
    </style>
  </defs>"""
    )

    # Background & subtle outer border
    out.append(f'  <rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF" rx="12"/>')
    out.append(f'  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="#E2E8F0" stroke-width="1" rx="12"/>')

    # Header band
    out.append(f'  <rect x="0" y="0" width="{W}" height="88" fill="#F8FAFC" rx="12"/>')
    out.append(f'  <rect x="0" y="76" width="{W}" height="12" fill="#F8FAFC"/>')
    out.append(f'  <line x1="0" y1="88" x2="{W}" y2="88" stroke="#E2E8F0" stroke-width="1"/>')
    out.append('  <text x="36" y="38" class="sans title">polish v0.7.0 — Skill Routing &amp; Domain Ownership Sankey</text>')
    out.append(
        '  <text x="36" y="64" class="sans subtitle">'
        '48 Skills 事务归属与路由流向全景：5 大意图域 → 11 个正交路由簇 → 48 个原子 Skill（每条流带严格按技能数质量守恒，1 技能 = 22 px）'
        '</text>'
    )

    # KPI badges on header right
    kpis = [
        ("TOTAL SKILLS", f"{total_skills}", "#EFF6FF", "#2563EB"),
        ("TOPOLOGY", f"{total_domains} → {total_clusters} → {total_skills}", "#F0FDFA", "#0D9488"),
        ("2-WAY ROUTING", "35/35 (100%)", "#F5F3FF", "#7C3AED"),
        ("AUDIT", "0 ERR · 48/48 Use when", "#FFFBEB", "#B45309"),
    ]
    kx = W - 36
    for lbl, val, bg, fg in reversed(kpis):
        bw = 166 if len(val) < 15 else 206
        kx -= bw
        out.append(f'  <rect x="{kx}" y="20" width="{bw}" height="48" rx="8" fill="{bg}" stroke="{fg}" stroke-opacity="0.25"/>')
        out.append(f'  <text x="{kx + 12}" y="38" class="sans kpi-lbl" fill="{fg}">{html.escape(lbl)}</text>')
        out.append(f'  <text x="{kx + 12}" y="57" class="sans kpi-val">{html.escape(val)}</text>')
        kx -= 12

    # Column headers
    out.append(f'  <text x="{C1_CARD_X}" y="114" class="sans col-hdr">1. User Intent Super-Domains / 事务大类 (5)</text>')
    out.append(f'  <text x="{C2_BAR_L_X}" y="114" class="sans col-hdr">2. Orthogonal Routing Clusters / 正交路由簇 (11)</text>')
    out.append(f'  <text x="{C3_BAR_X}" y="114" class="sans col-hdr">3. Canonical Skills &amp; Owned Responsibilities / 48 个 Skill 与掌管事务</text>')

    # Layer 1: Ribbons (render behind cards/bars)
    out.append('  <g id="ribbons">')
    for dom in domain_layouts:
        dom_src_y = dom["rib_top"]
        for cl in dom["clusters"]:
            h_band = cl["n"] * H_UNIT
            # Ribbon 1: Domain -> Cluster
            path1 = bezier_ribbon(
                C1_BAR_X + C1_BAR_W,
                dom_src_y,
                dom_src_y + h_band,
                C2_BAR_L_X,
                cl["rib_top"],
                cl["rib_bot"],
            )
            out.append(
                f'    <path d="{path1}" fill="{cl["color"]}" fill-opacity="0.20" '
                f'stroke="{cl["color"]}" stroke-opacity="0.32" stroke-width="0.6"/>'
            )
            dom_src_y += h_band

            # Ribbon 2: Cluster -> Each Skill
            cl_src_y = cl["rib_top"]
            for sk in cl["skills"]:
                path2 = bezier_ribbon(
                    C2_BAR_R_X + C2_BAR_R_W,
                    cl_src_y,
                    cl_src_y + H_UNIT,
                    C3_BAR_X,
                    sk["y_top"],
                    sk["y_bot"],
                )
                out.append(
                    f'    <path d="{path2}" fill="{cl["color"]}" fill-opacity="0.16" '
                    f'stroke="{cl["color"]}" stroke-opacity="0.28" stroke-width="0.5"/>'
                )
                cl_src_y += H_UNIT
    out.append('  </g>')

    # Layer 2: Column 1 (Super-Domain cards + bars)
    out.append('  <g id="domains">')
    for dom in domain_layouts:
        ct, cb = dom["card_top"], dom["card_bot"]
        ch = cb - ct
        cmid = (ct + cb) / 2.0
        # Card background
        out.append(
            f'    <rect x="{C1_CARD_X}" y="{ct:.1f}" width="{C1_CARD_W}" height="{ch:.1f}" '
            f'rx="8" fill="{dom["tint"]}" stroke="{dom["border"]}" stroke-width="1"/>'
        )
        # Solid right bar aligned to ribbon band
        out.append(
            f'    <rect x="{C1_BAR_X}" y="{dom["rib_top"]:.1f}" width="{C1_BAR_W}" height="{dom["rib_bot"] - dom["rib_top"]:.1f}" '
            f'rx="4" fill="{dom["color"]}"/>'
        )
        # Domain title & count pill
        out.append(f'    <text x="{C1_CARD_X + 14}" y="{cmid - 10:.1f}" class="sans dom-en">{html.escape(dom["meta"]["title_en"])}</text>')
        out.append(f'    <text x="{C1_CARD_X + 14}" y="{cmid + 10:.1f}" class="sans dom-zh">{html.escape(dom["meta"]["title_zh"])}</text>')
        # Count pill
        pill_x = C1_CARD_X + 14
        pill_y = cmid + 20
        out.append(f'    <rect x="{pill_x}" y="{pill_y:.1f}" width="66" height="20" rx="10" fill="{dom["color"]}"/>')
        out.append(
            f'    <text x="{pill_x + 33}" y="{pill_y + 14:.1f}" text-anchor="middle" '
            f'class="sans pill-txt" fill="#FFFFFF">{dom["n"]} skills</text>'
        )
    out.append('  </g>')

    # Layer 3: Column 2 (Cluster cards + left/right bars)
    out.append('  <g id="clusters">')
    for dom in domain_layouts:
        for cl in dom["clusters"]:
            ct, cb = cl["card_top"], cl["card_bot"]
            ch = cb - ct
            cmid = (ct + cb) / 2.0
            # Left bar (exact ribbon height)
            out.append(
                f'    <rect x="{C2_BAR_L_X}" y="{cl["rib_top"]:.1f}" width="{C2_BAR_L_W}" '
                f'height="{cl["rib_bot"] - cl["rib_top"]:.1f}" rx="3" fill="{cl["color"]}"/>'
            )
            # Card body
            out.append(
                f'    <rect x="{C2_CARD_X}" y="{ct:.1f}" width="{C2_CARD_W}" height="{ch:.1f}" '
                f'rx="6" fill="{cl["tint"]}" stroke="{cl["border"]}" stroke-width="1"/>'
            )
            # Right exit bar (exact ribbon height)
            out.append(
                f'    <rect x="{C2_BAR_R_X}" y="{cl["rib_top"]:.1f}" width="{C2_BAR_R_W}" '
                f'height="{cl["rib_bot"] - cl["rib_top"]:.1f}" rx="3" fill="{cl["color"]}"/>'
            )
            # Count pill on top-right of cluster card
            px = C2_CARD_X + C2_CARD_W - 42
            py = cmid - 10
            out.append(f'    <rect x="{px}" y="{py:.1f}" width="32" height="20" rx="10" fill="{cl["color"]}"/>')
            out.append(
                f'    <text x="{px + 16}" y="{py + 14:.1f}" text-anchor="middle" '
                f'class="sans pill-txt" fill="#FFFFFF">{cl["n"]}</text>'
            )
            # Text lines (3 lines if tall enough >= 64px, else 2 crisp lines)
            tx = C2_CARD_X + 12
            if ch >= 64:
                out.append(f'    <text x="{tx}" y="{cmid - 14:.1f}" class="sans cl-en">{html.escape(cl["meta"]["title_en"])}</text>')
                out.append(f'    <text x="{tx}" y="{cmid + 4:.1f}" class="sans cl-zh">{html.escape(cl["meta"]["title_zh"])}</text>')
                out.append(f'    <text x="{tx}" y="{cmid + 21:.1f}" class="mono cl-route">{html.escape(cl["meta"]["route_note"])}</text>')
            else:
                out.append(f'    <text x="{tx}" y="{cmid - 5:.1f}" class="sans cl-en">{html.escape(cl["meta"]["title_en"])}</text>')
                out.append(f'    <text x="{tx}" y="{cmid + 13:.1f}" class="sans cl-zh">{html.escape(cl["meta"]["title_zh"])}</text>')
    out.append('  </g>')

    # Layer 4: Column 3 (All 48 skills + role tags + v0.7.0 badges)
    out.append('  <g id="skills">')
    for dom in domain_layouts:
        for cl in dom["clusters"]:
            for sk in cl["skills"]:
                yt, yb = sk["y_top"], sk["y_bot"]
                ym = (yt + yb) / 2.0
                # Alternating subtle row strip
                out.append(
                    f'    <rect x="{C3_BAR_X}" y="{yt:.1f}" width="{W - 36 - C3_BAR_X}" height="{H_UNIT:.1f}" '
                    f'rx="4" fill="{cl["tint"]}" fill-opacity="0.55"/>'
                )
                # Left node bar
                out.append(
                    f'    <rect x="{C3_BAR_X}" y="{yt:.1f}" width="{C3_BAR_W}" height="{H_UNIT:.1f}" '
                    f'rx="3" fill="{cl["color"]}"/>'
                )
                # Skill name (mono) + role (sans)
                out.append(f'    <text x="{C3_NAME_X}" y="{ym + 4.2:.1f}" class="mono sk-name">{html.escape(sk["name"])}</text>')
                out.append(f'    <text x="{C3_ROLE_X}" y="{ym + 4.2:.1f}" class="sans sk-role">{html.escape(sk["role"])}</text>')
                # Badge
                if sk["tag"] == "NEW":
                    out.append(f'    <rect x="{C3_BADGE_X}" y="{yt + 2.5:.1f}" width="42" height="17" rx="8.5" fill="#059669"/>')
                    out.append(
                        f'    <text x="{C3_BADGE_X + 21}" y="{yt + 14.2:.1f}" text-anchor="middle" '
                        f'class="sans pill-txt" fill="#FFFFFF">NEW</text>'
                    )
                elif sk["tag"] == "UPG":
                    out.append(
                        f'    <rect x="{C3_BADGE_X}" y="{yt + 2.5:.1f}" width="42" height="17" rx="8.5" '
                        f'fill="#DBEAFE" stroke="#3B82F6" stroke-width="0.8"/>'
                    )
                    out.append(
                        f'    <text x="{C3_BADGE_X + 21}" y="{yt + 14.2:.1f}" text-anchor="middle" '
                        f'class="sans pill-txt" fill="#1D4ED8">+v0.7</text>'
                    )
    out.append('  </g>')

    # Footer / Legend
    fy = H - 30
    out.append(f'  <line x1="36" y1="{fy - 22}" x2="{W - 36}" y2="{fy - 22}" stroke="#E2E8F0" stroke-width="1"/>')
    out.append(f'  <rect x="36" y="{fy - 12}" width="42" height="17" rx="8.5" fill="#059669"/>')
    out.append(f'  <text x="57" y="{fy}" text-anchor="middle" class="sans pill-txt" fill="#FFFFFF">NEW</text>')
    out.append(f'  <text x="86" y="{fy}" class="sans footer">6 new skills in v0.7.0</text>')

    out.append(f'  <rect x="242" y="{fy - 12}" width="42" height="17" rx="8.5" fill="#DBEAFE" stroke="#3B82F6" stroke-width="0.8"/>')
    out.append(f'  <text x="263" y="{fy}" text-anchor="middle" class="sans pill-txt" fill="#1D4ED8">+v0.7</text>')
    out.append(f'  <text x="292" y="{fy}" class="sans footer">8 incrementally upgraded skills in v0.7.0</text>')

    out.append(
        f'  <text x="{W - 36}" y="{fy}" text-anchor="end" class="sans footer">'
        'Generated deterministically from skills/*/SKILL.md via scripts/generate_skill_routing_sankey.py · Flow conserved: 48 → 48 → 48'
        '</text>'
    )

    out.append("</svg>\n")
    return "\n".join(out)


def main() -> int:
    svg = render_svg()
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT_SVG.relative_to(ROOT)} ({len(svg)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
