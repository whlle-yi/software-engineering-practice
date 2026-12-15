# -*- coding: utf-8 -*-
"""图 3-2 外部接口关系图（概要设计说明书 3.2）。
系统边界居中，四周为五个对接方（E1–E5）：教务主系统、外部大模型服务、浏览器／客户机、
MySQL 8.0 支持软件与底部的服务器与网络环境。E1–E4 以双向箭头表示数据往来，E5 无方向（承载）。
接口方式写在对接方框内，图内不写长句，细节留给表 3-2 与正文。600dpi PNG 注入 docx。"""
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
C_EXT = PALETTE["text"]["tick"]     # #4D4D4D
C_FLOW = PALETTE["text"]["label"]   # #333333
C_TEXT = PALETTE["text"]["title"]
NL = chr(10)

plt.rcParams.update({
    "font.family": ["Times New Roman", "SimHei"],
    "savefig.bbox": None,
})

FIG_W, FIG_H = 6.1, 2.62
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(4.0, 47.0)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
ax.axis("off")


def rbox(cx, cy, w, h, ec, fc="white", lw=1.1, ls="-", rounding=0.7, pad=0.2, zorder=3):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle=f"round,pad={pad},rounding_size={rounding}",
                                fc=fc, ec=ec, lw=lw, linestyle=ls, zorder=zorder))


def badge(x, y, label, w=4.8, h=3.4, fs=7.1):
    """接口编号标牌（白字实心）。"""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.12,rounding_size=0.55",
                                fc=PRIMARY, ec="none", zorder=6))
    ax.text(x, y, label, ha="center", va="center", fontsize=fs, color="white",
            fontweight="bold", zorder=7)


def darrow(p0, p1):
    """双向箭头（数据往来）。"""
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", mutation_scale=8.5,
                                 color=C_FLOW, lw=1.05, shrinkA=0, shrinkB=0,
                                 zorder=2))


# ---------- 中心：系统边界 ----------
rbox(50, 34, 33, 23, ec=PRIMARY, fc="#EDF3FA", lw=1.5, rounding=1.0)
ax.text(50, 36.6, "PiAgent 赋能的高校排课系统", ha="center", va="center",
        fontsize=9.0, color=C_TEXT, fontweight="bold", zorder=5)
ax.text(50, 31.4, "系统边界 · M1–M8", ha="center", va="center",
        fontsize=7.2, color=C_EXT, zorder=5)

# ---------- 四个对接方 ----------
EXT = [
    (12.0, 41.0, "教务主系统", "Excel／CSV 文件"),
    (12.0, 26.5, "浏览器／客户机", "HTTP／HTTPS"),
    (88.0, 41.0, "外部大模型服务", "HTTPS · 模型 API"),
    (88.0, 26.5, "MySQL 8.0", "SQLAlchemy／SQL"),
]
for cx, cy, name, form in EXT:
    rbox(cx, cy, 19, 10.2, ec=C_EXT, fc="white", lw=1.1)
    ax.text(cx, cy + 1.9, name, ha="center", va="center", fontsize=8.7,
            color=C_TEXT, zorder=5)
    ax.text(cx, cy - 2.3, form, ha="center", va="center", fontsize=7.2,
            color=C_EXT, zorder=5)

# ---------- 数据往来箭头与编号 ----------
darrow((21.5, 41.0), (33.0, 41.0))
darrow((21.5, 26.5), (33.0, 26.5))
darrow((67.0, 41.0), (78.5, 41.0))
darrow((67.0, 26.5), (78.5, 26.5))
badge(27.25, 43.5, "E1")
badge(27.25, 29.0, "E3")
badge(72.75, 43.5, "E2")
badge(72.75, 29.0, "E4")

# ---------- 底部：服务器与网络（承载，无方向） ----------
rbox(50, 9.0, 96, 8.6, ec="#CED4E0", fc="#F5F7FA", lw=1.0, rounding=0.9)
badge(13.2, 9.0, "E5")
ax.text(51.0, 9.0, "服务器与网络 · 以太网接入（无专用外部硬件接口）", ha="center",
        va="center", fontsize=7.8, color=C_FLOW, zorder=5)
ax.plot([50, 50], [13.4, 22.3], color="#9AA5B5", lw=1.0, ls=(0, (3, 2.4)), zorder=1)
ax.text(51.6, 17.6, "承载", ha="left", va="center", fontsize=6.9, color=C_EXT, zorder=5)

out = HERE / "图3-2_外部接口关系图_20261215.png"
fig.savefig(out, dpi=600, facecolor="white")
print(out)
