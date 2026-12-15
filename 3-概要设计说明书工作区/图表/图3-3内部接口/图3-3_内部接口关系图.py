# -*- coding: utf-8 -*-
"""图 3-3 内部接口关系图（概要设计说明书 3.3）。
三层结构自上而下：表示层 → 应用服务层（M1–M7）→ 公共服务层（M8）。图中只标五类接口
I1–I5 的调用关系：I1 表示层→应用服务（REST／JSON），I2 M4→M3、I3 M5→M4（进程内调用，
橙色弧线 I4 为 M7 经 M1 鉴权后对 M1–M4、M6 的白名单工具调用），I5 各业务模块→M8。
细节（输入输出与错误）留给表 3-3 与正文。600dpi PNG 注入 docx。"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = Path(__file__).resolve().parent
SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads((SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8"))

PRIMARY = PALETTE["primary"]        # #4E79A7
ACCENT = PALETTE["accent"]          # #F28E2B
C_EXT = PALETTE["text"]["tick"]     # #4D4D4D
C_FLOW = PALETTE["text"]["label"]   # #333333
C_TEXT = PALETTE["text"]["title"]
NL = chr(10)

plt.rcParams.update({
    "font.family": ["Times New Roman", "SimHei"],
    "savefig.bbox": None,
})

FIG_W, FIG_H = 6.1, 3.60
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(2.2, 61.2)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
ax.axis("off")


def rbox(cx, cy, w, h, ec, fc="white", lw=1.1, ls="-", rounding=0.7, pad=0.2,
         zorder=3):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle=f"round,pad={pad},rounding_size={rounding}",
                                fc=fc, ec=ec, lw=lw, linestyle=ls, zorder=zorder))


def band(x0, x1, y0, y1):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                boxstyle="round,pad=0.3,rounding_size=1.0",
                                fc="none", ec="#7F8A9B", lw=1.0,
                                linestyle=(0, (4, 3)), zorder=1))


def badge(x, y, label, color=PRIMARY, w=4.4, h=3.2, fs=6.8):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.12,rounding_size=0.55",
                                fc=color, ec="none", zorder=8))
    ax.text(x, y, label, ha="center", va="center", fontsize=fs, color="white",
            fontweight="bold", zorder=9)


def arrow(p0, p1, color=C_FLOW, lw=1.1, ms=8.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=5))


# ---------- 表示层 ----------
band(5.5, 94.5, 51.2, 60.4)
ax.text(7.6, 58.5, "表示层", ha="left", va="center", fontsize=7.8, color=C_EXT)
rbox(50, 54.2, 58, 4.4, ec=PRIMARY)
ax.text(50, 54.2, "Vue 3 单页应用（浏览器端）", ha="center", va="center",
        fontsize=8.6, color=C_TEXT, zorder=5)

# ---------- I1 ----------
arrow((50, 51.2), (50, 45.9), lw=1.15)
badge(54.7, 48.6, "I1")
ax.text(58.2, 48.6, "REST／JSON", ha="left", va="center", fontsize=7.8, color=C_FLOW)

# ---------- 应用服务层 ----------
band(5.5, 94.5, 22.0, 45.8)
ax.text(7.6, 43.6, "应用服务层", ha="left", va="center", fontsize=7.8, color=C_EXT)

MODS = [
    (12.7, "M1", "用户权限"),
    (24.1, "M2", "基础数据"),
    (35.5, "M3", "约束配置"),
    (49.9, "M4", "排课引擎"),
    (64.3, "M5", "调课审核"),
    (75.7, "M6", "查询通知"),
    (87.1, "M7", "PiAgent"),
]
MY, MW, MH = 30.4, 10.2, 6.4
for cx, code, name in MODS:
    if code == "M4":                       # 核心求解模块实心
        rbox(cx, MY, MW, MH, ec=PRIMARY, fc=PRIMARY, lw=1.2)
        tc, fw = "white", "bold"
    elif code == "M7":                     # 智能体模块橙描边（对应 I4）
        rbox(cx, MY, MW, MH, ec=ACCENT, fc="white", lw=1.3)
        tc, fw = C_TEXT, "normal"
    else:
        rbox(cx, MY, MW, MH, ec=PRIMARY, fc="white", lw=1.1)
        tc, fw = C_TEXT, "normal"
    ax.text(cx, MY, code + NL + name, ha="center", va="center", fontsize=8.3,
            color=tc, fontweight=fw, linespacing=1.16, zorder=6)

# I2: M4 → M3（约束集）
arrow((44.8, MY), (40.65, MY), lw=1.15, ms=7.6)
badge(42.7, 33.1, "I2", w=3.6, h=2.8, fs=6.2)
ax.text(42.7, 25.6, "约束集", ha="center", va="center", fontsize=7.1, color=C_EXT)

# I3: M5 → M4（受影响课程子集 → 局部重排）
arrow((59.2, MY), (55.05, MY), lw=1.15, ms=7.6)
badge(57.1, 33.1, "I3", w=3.6, h=2.8, fs=6.2)
ax.text(57.1, 25.6, "局部重排", ha="center", va="center", fontsize=7.1, color=C_EXT)

# I4: M7 经 M1 鉴权的白名单工具调用（橙色总线，落点 M1、M2、M3、M4、M6）
BUS_Y = 37.9
ax.plot([87.1, 87.1], [MY + MH / 2, BUS_Y], color=ACCENT, lw=1.15, zorder=4)
ax.plot([12.7, 87.1], [BUS_Y, BUS_Y], color=ACCENT, lw=1.15, zorder=4)
for tx in (12.7, 24.1, 35.5, 49.9, 75.7):
    arrow((tx, BUS_Y), (tx, MY + MH / 2 + 0.3), color=ACCENT, lw=1.05, ms=6.8)
badge(37.4, 40.3, "I4", color=ACCENT, w=3.9, h=2.9, fs=6.4)
ax.text(40.2, 40.3, "白名单工具（经 M1 鉴权）", ha="left", va="center",
        fontsize=7.7, color=C_FLOW)

# ---------- I5 ----------
arrow((50, 22.0), (50, 12.9), lw=1.15)
badge(54.7, 19.7, "I5")
ax.text(58.2, 19.7, "实体仓储／事务边界", ha="left", va="center", fontsize=7.8, color=C_FLOW)

# ---------- 公共服务层 ----------
band(5.5, 94.5, 3.6, 17.6)
ax.text(7.6, 15.6, "公共服务层", ha="left", va="center", fontsize=7.8, color=C_EXT)
rbox(50, 9.0, 58, 7.2, ec=PRIMARY)
ax.text(50, 9.0, "M8 数据访问与审计（统一仓储 · 事务）", ha="center", va="center",
        fontsize=8.5, color=C_TEXT, zorder=5)

out = HERE / "图3-3_内部接口关系图_20261215.png"
fig.savefig(out, dpi=600, facecolor="white")
print(out)
