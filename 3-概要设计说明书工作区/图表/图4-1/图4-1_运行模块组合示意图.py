# -*- coding: utf-8 -*-
"""图 4-1 运行模块组合示意图（概要设计说明书 4.1）。

五种外界运行控制 → 五种运行组合（纵向模块链）→ 公共认证 M1 / 公共数据访问 M8，
底部横带标注支持软件与外部依赖。列长差异直接表达「不同运行历经不同模块」。
business 色板，600dpi PNG 注入 docx。"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = Path(__file__).resolve().parent
SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads((SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8"))

PRIMARY = PALETTE["primary"]                 # #4E79A7
C_EXT = PALETTE["text"]["tick"]              # #4D4D4D
C_TEXT = PALETTE["text"]["title"]            # #333333
LIGHT = "#DEEBF7"
ACCENT = "#F28E2B"
BAND = "#F5F7FA"
GREY_EDGE = "#CED4E0"

plt.rcParams.update({
    "font.family": ["Times New Roman", "SimHei"],
    "savefig.bbox": None,
})

FIG_W, FIG_H = 6.1, 5.5
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(0.4, 97.4)
ax.axis("off")
ax.set_aspect("auto")


def band(x0, x1, y0, y1, fc, ec, lw=1.0, ls="-", zorder=1):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                boxstyle="round,pad=0.22,rounding_size=0.9",
                                fc=fc, ec=ec, lw=lw, linestyle=ls, zorder=zorder))


def node(cx, cy, w, h, code, desc, fc="white", ec=PRIMARY, code_c=PRIMARY,
         desc_c=C_TEXT, zorder=3):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.16,rounding_size=0.6",
                                fc=fc, ec=ec, lw=1.0, zorder=zorder))
    ax.text(cx, cy + 1.35, code, ha="center", va="center", fontsize=7.0,
            color=code_c, zorder=zorder + 1, fontweight="bold")
    ax.text(cx, cy - 0.85, desc, ha="center", va="center", fontsize=7.8,
            color=desc_c, zorder=zorder + 1)


def arrow(x0, y0, x1, y1, color=C_EXT, lw=1.0, zorder=4):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                                 mutation_scale=7.0, color=color, lw=lw,
                                 shrinkA=0, shrinkB=0, zorder=zorder))


# ---------------- 顶部：五种外界运行控制 ----------------
band(1.5, 98.5, 89.8, 96.6, BAND, GREY_EDGE, lw=0.9)
ax.text(50, 93.2, "外界运行控制（授权用户经 Web 界面触发，或系统定时任务触发）",
        ha="center", va="center", fontsize=8.2, color=C_EXT)

COLS = [10, 30, 50, 70, 90]
RUNS = [
    ("R1", "期初排课", "学期初 · 写密集"),
    ("R2", "课表查询", "学期内 · 读密集"),
    ("R3", "调课处理", "学期中 · 不定期"),
    ("R4", "智能问答", "PiAgent · 按需"),
    ("R5", "数据维护", "低频 · 留痕"),
]
Y_RUN, H_RUN = 81.5, 8.6
for cx, (rid, n1, n2) in zip(COLS, RUNS):
    ax.add_patch(FancyBboxPatch((cx - 9.0, Y_RUN - H_RUN / 2), 18.0, H_RUN,
                                boxstyle="round,pad=0.16,rounding_size=0.6",
                                fc="white", ec=PRIMARY, lw=1.1, zorder=3))
    ax.text(cx, Y_RUN + 1.9, f"{rid}  {n1}", ha="center", va="center",
            fontsize=7.7, color=C_TEXT, fontweight="bold", zorder=4)
    ax.text(cx, Y_RUN - 2.0, n2, ha="center", va="center",
            fontsize=7.3, color=C_EXT, zorder=4)
    arrow(cx, Y_RUN - H_RUN / 2 - 0.16, cx, 76.4)

# ---------------- 公共认证入口 M1 ----------------
band(1.5, 98.5, 68.0, 76.0, LIGHT, PRIMARY, lw=1.0, zorder=2)
ax.text(50, 72.0, "M1 用户与权限管理 · 全部运行组合的统一认证与 RBAC 鉴权入口",
        ha="center", va="center", fontsize=8.4, color=C_TEXT)

# ---------------- 五种运行组合的模块链 ----------------
LAYERS = [61.0, 52.0, 43.0, 34.0, 25.0]
NODE_H = 6.4
CHAINS = {
    "R1": [("M2", "教学计划导入", "white", PRIMARY, C_TEXT),
           ("M3", "约束与偏好配置", "white", PRIMARY, C_TEXT),
           ("M7", "偏好提取·可选", "white", ACCENT, C_TEXT),
           ("M4", "求解与冲突检测", PRIMARY, PRIMARY, "white"),
           ("M6", "预览·发布·通知", "white", PRIMARY, C_TEXT)],
    "R2": [("M6", "课表查询与导出", "white", PRIMARY, C_TEXT)],
    "R3": [("M5", "申请受理与审核", "white", PRIMARY, C_TEXT),
           ("M4", "局部重排与复检", PRIMARY, PRIMARY, "white"),
           ("M6", "更新并推送通知", "white", PRIMARY, C_TEXT)],
    "R4": [("M7", "意图与函数编排", "white", ACCENT, C_TEXT),
           ("M2/M3/M4/M6", "查询类工具", "white", ACCENT, C_TEXT)],
    "R5": [("M2/M3", "基础数据维护", "white", PRIMARY, C_TEXT)],
}

for (rid, _, _), cx in zip(RUNS, COLS):
    prev_y = 68.0
    for k, (code, desc, fc, ec, dc) in enumerate(CHAINS[rid]):
        cy = LAYERS[k]
        code_c = "white" if fc == PRIMARY else ec
        node(cx, cy, 17.6, NODE_H, code, desc, fc=fc, ec=ec,
             code_c=code_c, desc_c=dc)
        arrow(cx, prev_y, cx, cy + NODE_H / 2 + 0.16)
        prev_y = cy - NODE_H / 2 - 0.16
    arrow(cx, prev_y, cx, 19.2)

# ---------------- 公共数据访问 M8 ----------------
band(1.5, 98.5, 11.0, 19.0, LIGHT, PRIMARY, lw=1.0, zorder=2)
ax.text(50, 15.0, "M8 数据访问与审计 · 统一事务与加锁串行 · 全部读写经此落库（MySQL 8.0）",
        ha="center", va="center", fontsize=8.4, color=C_TEXT)

# ---------------- 底部：支持软件与外部依赖 ----------------
band(1.5, 98.5, 0.9, 9.5, BAND, GREY_EDGE, lw=0.9)
ax.text(50, 7.3,
        "支持软件：Linux／Windows Server｜Python 3.10+（Flask 3 + SQLAlchemy）｜MySQL 8.0",
        ha="center", va="center", fontsize=7.0, color=C_EXT)
ax.text(50, 4.8,
        "客户端：Vue 3 单页应用，浏览器访问、无需安装",
        ha="center", va="center", fontsize=7.0, color=C_EXT)
ax.text(50, 2.3,
        "外部依赖：大语言模型 API（HTTPS，仅 R4；不可用时 R4 降级停用，其余组合不受影响）",
        ha="center", va="center", fontsize=7.0, color=ACCENT)

out = HERE / "图4-1_运行模块组合示意图_20261205.png"
fig.savefig(out, dpi=600, facecolor="white")
print(out)
