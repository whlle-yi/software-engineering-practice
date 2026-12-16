# -*- coding: utf-8 -*-
"""图 2-1 程序系统层次结构图（详细设计说明书第 2 章）。
按模板第 2 章要求，只列程序（模块与子程序）的名称、标识符与层次关系：
系统 → 两个服务层 → M1–M8 → M4 的三个子程序。不画用户、数据库、外部系统与调用协议。
business 色板，600dpi PNG，内嵌宽 14.65 cm（与画布 1:1）。"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads(
    (SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8")
)
PRIMARY = PALETTE["primary"]          # #4E79A7
C_TEXT = PALETTE["text"]["title"]     # #333333
C_LINE = PALETTE["text"]["label"]     # #333333
LIGHT = "#DEEBF7"

plt.rcParams.update({"font.family": ["Times New Roman", "SimHei"], "savefig.bbox": None})

FIG_W, FIG_H = 14.65 / 2.54, 7.6 / 2.54
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

LINE_W = 1.0


def box(cx, cy, w, h, fc="white", ec=PRIMARY, lw=1.0, z=3):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.22,rounding_size=0.5",
                                fc=fc, ec=ec, lw=lw, zorder=z))


def label(cx, cy, text, fs=8.0, color=C_TEXT, bold=False):
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, color=color,
            fontweight="bold" if bold else "normal", linespacing=1.18, zorder=4)


def seg(x0, y0, x1, y1):
    ax.plot([x0, x1], [y0, y1], color=C_LINE, lw=LINE_W, solid_capstyle="butt", zorder=2)


# ---- 根 ----
ROOT_Y = 90.5
box(50, ROOT_Y, 34, 9, fc=PRIMARY, ec=PRIMARY)
label(50, ROOT_Y, "PiAgent 赋能的高校排课系统", fs=9.6, color="white", bold=True)

# ---- 服务层 ----
LAYER_Y = 71.5
APP_X, PUB_X = 38.35, 88.25
box(APP_X, LAYER_Y, 24, 7.4, fc=LIGHT)
label(APP_X, LAYER_Y, "应用服务层", fs=9.0, bold=True)
box(PUB_X, LAYER_Y, 17, 7.4, fc=LIGHT)
label(PUB_X, LAYER_Y, "公共服务层", fs=9.0, bold=True)

# 根 → 服务层
seg(50, ROOT_Y - 4.5, 50, 82.0)
seg(APP_X, 82.0, PUB_X, 82.0)
seg(APP_X, 82.0, APP_X, LAYER_Y + 3.7)
seg(PUB_X, 82.0, PUB_X, LAYER_Y + 3.7)

# ---- 模块层 ----
MOD_Y, MOD_W, MOD_H, MOD_GAP = 49.0, 10.1, 17.0, 0.6
X0 = 1.2
mods = [
    ("M1", "用户与\n权限管理"),
    ("M2", "基础数据\n管理"),
    ("M3", "排课约束\n配置"),
    ("M4", "自动排课\n引擎"),
    ("M5", "调课申请\n与审核"),
    ("M6", "课表查询\n与通知"),
    ("M7", "PiAgent\n智能体"),
]
centers = []
for i, (mid, name) in enumerate(mods):
    cx = X0 + MOD_W / 2 + i * (MOD_W + MOD_GAP)
    centers.append(cx)
    box(cx, MOD_Y, MOD_W, MOD_H)
    label(cx, MOD_Y + 3.9, mid, fs=7.6, color=PRIMARY, bold=True)
    label(cx, MOD_Y - 2.2, name, fs=7.2)

# 应用服务层 → M1–M7
BUS1_Y = 60.5
seg(APP_X, LAYER_Y - 3.7, APP_X, BUS1_Y)
seg(centers[0], BUS1_Y, centers[-1], BUS1_Y)
for cx in centers:
    seg(cx, BUS1_Y, cx, MOD_Y + MOD_H / 2)

# 公共服务层 → M8
box(PUB_X, MOD_Y, 17, MOD_H)
label(PUB_X, MOD_Y + 3.9, "M8", fs=7.6, color=PRIMARY, bold=True)
label(PUB_X, MOD_Y - 2.2, "数据访问\n与审计", fs=7.2)
seg(PUB_X, LAYER_Y - 3.7, PUB_X, MOD_Y + MOD_H / 2)

# ---- 子程序层（M4 下）----
SUB_Y, SUB_W, SUB_H = 17.0, 12.6, 10.5
m4x = centers[3]
subs = [("M4-1", "约束建模"), ("M4-2", "搜索求解"), ("M4-3", "冲突检测")]
sub_centers = [m4x - (SUB_W + 1.4), m4x, m4x + (SUB_W + 1.4)]
for cx, (sid, name) in zip(sub_centers, subs):
    box(cx, SUB_Y, SUB_W, SUB_H, fc=LIGHT)
    label(cx, SUB_Y + 2.2, sid, fs=7.6, color=PRIMARY, bold=True)
    label(cx, SUB_Y - 1.7, name, fs=7.4)

BUS2_Y = 30.5
seg(m4x, MOD_Y - MOD_H / 2, m4x, BUS2_Y)
seg(sub_centers[0], BUS2_Y, sub_centers[-1], BUS2_Y)
for cx in sub_centers:
    seg(cx, BUS2_Y, cx, SUB_Y + SUB_H / 2)

stem = "图2-1_程序系统层次结构图_20261216"
fig.savefig(HERE / (stem + ".png"), dpi=600)
plt.close(fig)
print("saved", stem + ".png")
