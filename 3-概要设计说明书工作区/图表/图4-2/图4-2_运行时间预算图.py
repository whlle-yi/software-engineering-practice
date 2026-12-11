# -*- coding: utf-8 -*-
"""图 4-2 各运行组合的时间预算与资源占用特性（概要设计说明书 4.3）。

横向棒棒糖 + 对数时间轴：七项操作的单次耗时上限跨 2 s–5 min 三个量级，
对数轴使量级差可比；颜色区分「计算密集型批处理 / IO 等待型交互 / 外部服务」，
端点形状区分「设计预算」与「超时保护值」。600dpi PNG 注入 docx。"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FixedFormatter

HERE = Path(__file__).resolve().parent
SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads((SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8"))

PRIMARY = PALETTE["primary"]                 # #4E79A7
C_EXT = PALETTE["text"]["tick"]              # #4D4D4D
C_TEXT = PALETTE["text"]["title"]            # #333333
ACCENT = "#F28E2B"
GREY = "#8C8C8C"

plt.rcParams.update({
    "font.family": ["Times New Roman", "SimHei"],
    "axes.edgecolor": "#BFC6D2",
    "axes.linewidth": 0.8,
})

# (y, 左侧标签, 秒值, 右侧标注, 类别)
DATA = [
    (0, "R1  排课求解与冲突检测", 300, "≤ 5 min", "calc"),
    (1, "R3  调课局部重排（仅受影响块）", 60, "≤ 1 min", "calc"),
    (2, "R1  教学计划全量导入", 30, "≤ 30 s", "calc"),
    (3, "R4  模型 API 单次请求超时", 30, "超时保护 30 s", "ext"),
    (4, "R1  课表发布到各端可见", 5, "≤ 5 s", "io"),
    (5, "R4  PiAgent 首字返回", 5, "≤ 5 s", "io"),
    (6, "R2／R5  页面操作响应", 2, "≤ 2 s", "io"),
]
COLOR = {"calc": ACCENT, "io": PRIMARY, "ext": GREY}

FIG_W, FIG_H = 6.1, 3.75
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
fig.subplots_adjust(left=0.315, right=0.965, top=0.90, bottom=0.145)

ax.set_xscale("log")
ax.set_xlim(1.0, 900)
ax.set_ylim(6.75, -0.95)

for y, label, val, note, kind in DATA:
    c = COLOR[kind]
    ax.plot([1.0, val], [y, y], color=c, lw=3.4, alpha=0.28,
            solid_capstyle="round", zorder=2)
    ax.plot([val], [y], marker="o", ms=6.2, mfc=c, mec="white", mew=1.1, zorder=4)
    ax.plot([val], [y], marker="o", ms=11.0, mfc="none", mec=c, mew=0.8,
            alpha=0.45, zorder=3)
    ax.text(val * 1.20, y, note, va="center", ha="left", fontsize=7.6,
            color=c, fontweight="bold", zorder=5)

# 交互响应的用户可感知阈值
ax.axvline(2, color=PRIMARY, lw=0.9, ls=(0, (3, 3)), alpha=0.55, zorder=1)
ax.text(2, -0.72, "2 s 交互阈值", ha="center", va="bottom", fontsize=7.0,
        color=PRIMARY, alpha=0.9)

ax.set_yticks([d[0] for d in DATA])
ax.set_yticklabels([d[1] for d in DATA], fontsize=7.6, color=C_TEXT)
ax.tick_params(axis="y", length=0, pad=6)
for tl, d in zip(ax.get_yticklabels(), DATA):
    tl.set_color(C_TEXT)

ax.xaxis.set_major_locator(FixedLocator([1, 2, 5, 10, 30, 60, 300]))
ax.xaxis.set_major_formatter(FixedFormatter(
    ["1 s", "2 s", "5 s", "10 s", "30 s", "1 min", "5 min"]))
ax.xaxis.set_minor_locator(FixedLocator([]))
ax.tick_params(axis="x", labelsize=7.4, colors=C_EXT, length=3, width=0.8)
ax.grid(axis="x", color="#E5E9F0", lw=0.7, zorder=0)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

legend = [
    Line2D([], [], color=ACCENT, lw=2.6, marker="o", ms=5.5, mfc=ACCENT,
           mec="white", label="批处理 · 计算密集（单实例串行）"),
    Line2D([], [], color=PRIMARY, lw=2.6, marker="o", ms=5.5, mfc=PRIMARY,
           mec="white", label="交互式 · IO 等待（可并发）"),
    Line2D([], [], color=GREY, lw=2.6, marker="o", ms=5.5, mfc=GREY,
           mec="white", label="外部服务超时保护"),
]
ax.legend(handles=legend, loc="lower right", bbox_to_anchor=(1.0, 0.03),
          fontsize=7.2, frameon=False, handlelength=2.4, handletextpad=0.6,
          labelspacing=0.35, borderaxespad=0.0, ncol=1)

ax.set_xlabel("单次运行耗时上限（对数刻度）", fontsize=7.8, color=C_EXT, labelpad=6)

out = HERE / "图4-2_运行时间预算图_20261205.png"
fig.savefig(out, dpi=600, facecolor="white")
print(out)
