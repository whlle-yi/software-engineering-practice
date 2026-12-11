# -*- coding: utf-8 -*-
"""图 2-1 需求规定总览（概要设计说明书 2.1）：(a) 七项功能在学期进程中的活跃区间；
(b) 六项性能门槛的对数刻度。

(a) 把「功能在什么时候起作用」画成时间带：常驻类（F1、F6、F7）占满学期，期初集中类
（F2、F3、F4 主段）压在开学前两周到第 1 周，事件触发类（F4 的局部重排、F5 调课）以短段
散布在学期中。(b) 六项指标跨 2 s–5 min 三个量级，按限值降序排成阶梯，用对数轴 +
交互／秒级／分钟级三段背景带，端点菱形标出限值，取代原表 2-2 的三线表。600dpi PNG 注入 docx。
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FixedFormatter, FixedLocator

HERE = Path(__file__).resolve().parent
SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads((SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8"))

PRIMARY = PALETTE["primary"]        # #4E79A7
ACCENT = PALETTE["accent"]          # #F28E2B
TEAL = PALETTE["categorical"][3]    # #76B7B2
C_TEXT = PALETTE["text"]["label"]   # #333333
C_TICK = PALETTE["text"]["tick"]    # #4D4D4D
GRID = "#E5E9F0"

plt.rcParams.update({
    "font.family": ["Times New Roman", "SimHei"],
    "axes.edgecolor": "#BFC6D2",
    "axes.linewidth": 0.8,
})

# ---------- 数据 ----------
# 功能：编号 + 短名、活跃区间（起始周, 终止周, 类别）
FUNC = [
    ("F1 权限管理", [(-2.0, 16.0, "steady")]),
    ("F2 基础数据", [(-2.0, 0.2, "init")]),
    ("F3 约束配置", [(-2.0, 1.0, "init")]),
    ("F4 自动排课", [(-2.0, 1.0, "init"), (5.2, 5.9, "event"),
                     (9.2, 9.9, "event"), (13.2, 13.9, "event")]),
    ("F5 调课审核", [(1.0, 16.0, "event")]),
    ("F6 课表查询", [(0.0, 16.0, "steady")]),
    ("F7 智能助手", [(-2.0, 16.0, "steady")]),
]
FCOLOR = {"steady": PRIMARY, "init": ACCENT, "event": TEAL}

# 性能：编号 + 短名、限值（秒）、限值文字，按限值降序
PERF = [
    ("P2 期初排课", 300, "5 min"),
    ("P3 局部重排", 60, "1 min"),
    ("P4 数据导入", 30, "30 s"),
    ("P5 课表发布", 5, "5 s"),
    ("P6 首字返回", 5, "5 s"),
    ("P1 页面响应", 2, "2 s"),
]

FIG_W, FIG_H = 5.24, 3.07
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FIG_W, FIG_H))
fig.subplots_adjust(left=0.118, right=0.990, bottom=0.185, top=0.918, wspace=0.62)

# ---------- (a) 功能活跃区间 ----------
ax1.set_xlim(-2.7, 16.5)
ax1.set_ylim(len(FUNC) - 0.4, -1.45)

ax1.axvspan(-2.0, 0.0, color="#F4F6FA", zorder=0)
ax1.axvline(0.0, color="#BFC6D2", lw=0.9, ls=(0, (3, 3)), zorder=2)
ax1.text(-2.5, -0.72, "期初", ha="left", va="center", fontsize=6.6, color=C_TICK)
ax1.text(0.4, -0.72, "学期运行", ha="left", va="center", fontsize=6.6, color=C_TICK)

for i, (label, spans) in enumerate(FUNC):
    ev = [s for s in spans if s[2] == "event"]
    if len(ev) > 2:  # 事件触发段用细虚线串起来，表示不定期
        ax1.plot([ev[0][1], ev[-1][0]], [i, i], color=TEAL, lw=0.9,
                 ls=(0, (2, 2)), alpha=0.75, zorder=2)
    for x0, x1, kind in spans:
        ax1.barh(i, x1 - x0, left=x0, height=0.46, color=FCOLOR[kind],
                 alpha=0.78 if kind == "steady" else 0.92, zorder=3)
    if i < len(FUNC) - 1:
        ax1.axhline(i + 0.5, color=GRID, lw=0.7, zorder=1)

ax1.set_yticks(range(len(FUNC)))
ax1.set_yticklabels([f[0] for f in FUNC], fontsize=6.9, color=C_TEXT)
ax1.tick_params(axis="y", length=0, pad=4)
ax1.set_xticks([-2, 0, 4, 8, 12, 16])
ax1.set_xticklabels(["-2", "0", "4", "8", "12", "16"], fontsize=6.8, color=C_TICK)
ax1.tick_params(axis="x", length=2.6, width=0.8, pad=2.5)
ax1.set_xlabel("学期周次", fontsize=7.0, color=C_TICK, labelpad=3)
for side in ("top", "right", "left"):
    ax1.spines[side].set_visible(False)

ax1.text(0.0, 1.02, "(a)", transform=ax1.transAxes, ha="left", va="bottom",
         fontsize=8.2, color=C_TEXT, fontweight="bold")
legend1 = [
    Patch(facecolor=PRIMARY, alpha=0.78, label="常驻在线"),
    Patch(facecolor=ACCENT, label="期初集中"),
    Patch(facecolor=TEAL, label="事件触发"),
]
ax1.legend(handles=legend1, loc="upper center", bbox_to_anchor=(0.5, -0.155),
           ncol=3, fontsize=6.6, frameon=False, handlelength=1.4,
           handleheight=0.85, handletextpad=0.4, columnspacing=0.9,
           borderaxespad=0.0)

# ---------- (b) 性能门槛 ----------
ax2.set_xscale("log")
ax2.set_xlim(1.0, 950)
ax2.set_ylim(len(PERF) - 0.4, -1.45)

ax2.axvspan(1.0, 2, color=PRIMARY, alpha=0.08, zorder=0)
ax2.axvspan(2, 30, color=ACCENT, alpha=0.06, zorder=0)
ax2.axvspan(30, 950, color="#8C8C8C", alpha=0.055, zorder=0)
for x0, x1, txt, c in ((1.02, 2, "交互", PRIMARY), (2, 30, "秒级", ACCENT),
                       (30, 950, "分钟级", "#666666")):
    ax2.text((x0 * x1) ** 0.5 if x0 > 1.02 else 1.30, -0.72, txt, ha="center",
             va="center", fontsize=6.4, color=c, alpha=0.95, zorder=2)

for i, (label, val, note) in enumerate(PERF):
    ax2.plot([1.0, val], [i, i], color=PRIMARY, lw=4.4, alpha=0.33,
             solid_capstyle="round", zorder=3)
    ax2.plot([val], [i], marker="D", ms=4.8, mfc=PRIMARY, mec="white", mew=0.9, zorder=5)
    left = val > 250
    ax2.annotate(note, xy=(val, i), xytext=(-6 if left else 6, 0),
                 textcoords="offset points", va="center",
                 ha="right" if left else "left", fontsize=6.8,
                 color=C_TEXT, fontweight="bold", zorder=5,
                 path_effects=[pe.withStroke(linewidth=2.6, foreground="white")])
    if i < len(PERF) - 1:
        ax2.axhline(i + 0.5, color=GRID, lw=0.7, zorder=1)

ax2.set_yticks(range(len(PERF)))
ax2.set_yticklabels([p[0] for p in PERF], fontsize=6.9, color=C_TEXT)
ax2.tick_params(axis="y", length=0, pad=4)
ax2.xaxis.set_major_locator(FixedLocator([1, 5, 60, 300]))
ax2.xaxis.set_major_formatter(FixedFormatter(["1 s", "5 s", "1 min", "5 min"]))
ax2.xaxis.set_minor_locator(FixedLocator([]))
ax2.tick_params(axis="x", labelsize=6.6, colors=C_TICK, length=2.6, width=0.8)
ax2.grid(axis="x", color=GRID, lw=0.7, zorder=1)
for side in ("top", "right", "left"):
    ax2.spines[side].set_visible(False)
ax2.set_xlabel("单次操作允许耗时（对数刻度）", fontsize=7.0, color=C_TICK, labelpad=3)

ax2.text(0.0, 1.02, "(b)", transform=ax2.transAxes, ha="left", va="bottom",
         fontsize=8.2, color=C_TEXT, fontweight="bold")

out = HERE / "图2-1_需求规定功能与性能图_20261211.png"
fig.savefig(out, dpi=600, facecolor="white")
print(out)
