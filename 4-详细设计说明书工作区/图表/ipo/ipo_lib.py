# -*- coding: utf-8 -*-
"""详细设计说明书 · 各模块 X.2 功能节 IPO 图生成库。

模板 3.2 功能：说明该程序应具有的功能，可采用 IPO 图（输入—处理—输出图）的形式。
本库统一三栏版式：输入（来源）→ 处理（功能分解 F1…Fn）→ 输出（去向），
business 色板、600dpi PNG，宽度按 docx 内嵌 14.65 cm 设计。

文字宽度用真实字形测量（matplotlib renderer），不靠字数估算，避免文字压框。
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads(
    (SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8")
)

PRIMARY = PALETTE["primary"]      # #4E79A7
C_EXT = PALETTE["text"]["tick"]   # #4D4D4D
C_TEXT = PALETTE["text"]["title"] # #333333
LIGHT = "#DEEBF7"
GREY_EDGE = "#CED4E0"

plt.rcParams.update({"font.family": ["Times New Roman", "SimHei"], "savefig.bbox": None})

X_L = (1.5, 29.5)
X_C = (34.5, 65.5)
X_R = (70.5, 98.5)
FIG_W = 14.65 / 2.54          # 100 单位 = 14.65 cm，与 docx 内嵌宽度 1:1

# ---- 真实字形测量：画布 100 单位宽对应 FIG_W 英寸 ----
_M = plt.figure(figsize=(FIG_W, 4), dpi=100)
_MA = _M.add_axes([0, 0, 1, 1])
_MA.set_xlim(0, 100)
_MA.set_ylim(0, 100)
_R = _M.canvas.get_renderer()
_PX_PER_UNIT = FIG_W * 100 / 100.0


def _w(s, fs):
    """字符串在画布单位下的宽度。"""
    t = _MA.text(0, 0, s, fontsize=fs)
    bb = t.get_window_extent(_R)
    t.remove()
    return bb.width / _PX_PER_UNIT, bb.height / _PX_PER_UNIT


def _tokens(text):
    """把字符串切成不可再分的单元：ASCII 词整体、中文逐字、标点随前。"""
    out, buf = [], ""
    for ch in text:
        if ch.isascii() and (ch.isalnum() or ch in ".:/+-_"):
            buf += ch
        else:
            if buf:
                out.append(buf); buf = ""
            out.append(ch)
    if buf:
        out.append(buf)

    merged, i = [], 0
    while i < len(out):
        t = out[i]
        # 行首禁则：标点不单独起行，并入前一个单元
        if merged and t in "，。；：、）”’》］!?%，":
            merged[-1] += t
        else:
            merged.append(t)
        i += 1
    return merged


def _wrap(text, fs, width_units, tol=0.0):
    """按真实宽度折行（ASCII 词不断开、标点不落行首），返回行列表。"""
    lines, cur = [], ""
    for tk in _tokens(text):
        if cur and _w(cur + tk, fs)[0] > width_units:
            lines.append(cur)
            cur = tk
        else:
            cur += tk
    if cur:
        lines.append(cur)
    # 末行仅剩一字时回并至上一行（利用 tol 的余量），避免孤字
    if (len(lines) >= 2 and len(lines[-1]) == 1
            and _w(lines[-2] + lines[-1], fs)[0] <= width_units + tol):
        last = lines.pop()
        lines[-1] += last
    return lines


def _box(ax, x0, y0, w, h, fc, ec, lw=0.9, zorder=3, pad=0.16, rs=0.6):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h,
                                boxstyle=f"round,pad={pad},rounding_size={rs}",
                                fc=fc, ec=ec, lw=lw, zorder=zorder))


def draw_ipo(in_items, funcs, out_items, out_path, tag=""):
    """in_items / out_items: [(标题, 说明)]；funcs: [(标题, 说明)]。"""
    FS_T, FS_D = 8.1, 6.6          # 标题 / 说明字号
    FS_FT, FS_FD = 7.9, 6.3        # 功能行标题 / 说明字号
    C_L = 23.6                     # 左右栏文字可用宽
    C_C = 20.8                     # 中栏文字可用宽（让出 F 徽标）
    LH_T, LH_D = 3.0, 2.55         # 标题 / 说明行距
    PAD_V = 2.5                    # 框内上下留白

    def layout(items, fs_d, cw):
        out = []
        for title, detail in items:
            dl = _wrap(detail, fs_d, cw, tol=0.9) if detail else []
            h = PAD_V * 2 + LH_T + LH_D * len(dl)
            out.append((title, dl, h))
        return out

    L = layout(in_items, FS_D, C_L)
    Rr = layout(out_items, FS_D, C_L)
    F = layout(funcs, FS_FD, C_C)

    GAP = 2.2
    tot = [(sum(h for *_, h in col) + GAP * (len(col) - 1)) if col else 0.0
           for col in (L, F, Rr)]
    region = max(tot[1] + 3.4, tot[0], tot[2])

    HEAD, PAD_T, PAD_B = 7.2, 2.6, 2.8
    H = HEAD + PAD_T + region + PAD_B

    fig = plt.figure(figsize=(FIG_W, FIG_W * H / 100.0))
    ax = fig.add_axes([0, 0, 1, 1])          # 画布即坐标系，100 单位严格等于 FIG_W
    ax.set_xlim(0, 100)
    ax.set_ylim(0, H)
    ax.axis("off")

    top = H - PAD_B * 0.45
    for (x0, x1), label in zip((X_L, X_C, X_R), ("输入", "处理（功能）", "输出")):
        _box(ax, x0, top - HEAD, x1 - x0, HEAD, PRIMARY, PRIMARY, lw=0, zorder=3, rs=0.7)
        ax.text((x0 + x1) / 2, top - HEAD / 2, label, ha="center", va="center",
                fontsize=9.2, color="white", fontweight="bold", zorder=4)

    reg_top = top - HEAD - PAD_T
    reg_bot = reg_top - region
    cy = (reg_top + reg_bot) / 2

    _box(ax, X_C[0], reg_bot, X_C[1] - X_C[0], region, LIGHT, PRIMARY, lw=0.9, zorder=2, rs=0.9)

    def chip_column(items, total, x0, x1, fs_t, fs_d, cw):
        y = cy + total / 2
        for title, dl, h in items:
            _box(ax, x0, y - h, x1 - x0, h, "white", PRIMARY, lw=0.9)
            ax.text(x0 + 2.0, y - PAD_V - LH_T / 2 + 0.5, title, ha="left", va="center",
                    fontsize=fs_t, color=C_TEXT, fontweight="bold", zorder=4)
            for k, line in enumerate(dl):
                ax.text(x0 + 2.0, y - PAD_V - LH_T - 0.8 - LH_D * k, line, ha="left",
                        va="center", fontsize=fs_d, color=C_EXT, zorder=4)
            y -= h + GAP

    chip_column(L, tot[0], X_L[0], X_L[1], FS_T, FS_D, C_L)
    chip_column(Rr, tot[2], X_R[0], X_R[1], FS_T, FS_D, C_L)

    # ---- 中栏：功能分解 ----
    BW = 5.0
    y = cy + tot[1] / 2
    for k, (title, dl, h) in enumerate(F, start=1):
        _box(ax, X_C[0] + 1.5, y - h, X_C[1] - X_C[0] - 3.0, h, "white", GREY_EDGE, lw=0.8, rs=0.5)
        _box(ax, X_C[0] + 2.0, y - PAD_V - LH_T / 2 + 0.5 - 2.0, BW, 4.0,
             PRIMARY, PRIMARY, lw=0, zorder=4, pad=0.10, rs=0.5)
        ax.text(X_C[0] + 2.0 + BW / 2, y - PAD_V - LH_T / 2 + 0.5, tag + str(k),
                ha="center", va="center", fontsize=7.0, color="white",
                fontweight="bold", zorder=5)
        tx = X_C[0] + 2.0 + BW + 1.3
        ax.text(tx, y - PAD_V - LH_T / 2 + 0.5, title, ha="left", va="center",
                fontsize=FS_FT, color=C_TEXT, fontweight="bold", zorder=4)
        for i, line in enumerate(dl):
            ax.text(tx, y - PAD_V - LH_T - 0.8 - LH_D * i, line, ha="left", va="center",
                    fontsize=FS_FD, color=C_EXT, zorder=4)
        y -= h + GAP

    for x0, x1 in ((X_L[1] + 0.5, X_C[0] - 0.4), (X_C[1] + 0.4, X_R[0] - 0.5)):
        ax.add_patch(FancyArrowPatch((x0, cy), (x1, cy), arrowstyle="-|>",
                                     mutation_scale=9.0, color=C_EXT, lw=1.2,
                                     shrinkA=0, shrinkB=0, zorder=6))

    fig.savefig(out_path, dpi=600, facecolor="white")
    plt.close(fig)
    print(out_path)
    return H
