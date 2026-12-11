# -*- coding: utf-8 -*-
"""图 3-1 用户接口结构图（概要设计说明书 3.1）。
三角色页面对照：角色栏内为该角色可用页面（≤3 层），跨角色的 PiAgent 悬浮入口与公共入口单列成带。
风格与图 2-2 同源，business 色板，600dpi PNG 注入 docx。"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
SKILL_ROOT = Path.home() / ".zcode" / "skills" / "pretty-charts"
PALETTE = json.loads((SKILL_ROOT / "references/assets/palettes/business.json").read_text(encoding="utf-8"))

PRIMARY = PALETTE["primary"]                 # #4E79A7
C_EXT = PALETTE["text"]["tick"]              # #4D4D4D
C_FLOW = PALETTE["text"]["label"]            # #333333
C_TEXT = PALETTE["text"]["title"]
NL = chr(10)

plt.rcParams.update({
    "font.family": ["Times New Roman", "SimHei"],
    "savefig.bbox": None,
})

FIG_W, FIG_H = 6.1, 4.95
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, 100)
ax.set_ylim(0, 118)
ax.axis("off")
ax.set_aspect("auto")


def rbox(cx, cy, w, h, text, fc="white", ec=PRIMARY, lw=1.1, fs=9.2,
         color=C_TEXT, bold=False, ls="-", zorder=3, ls_sp=1.3):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.2,rounding_size=0.7",
                                fc=fc, ec=ec, lw=lw, linestyle=ls, zorder=zorder))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, color=color,
            linespacing=ls_sp, zorder=zorder + 1,
            fontweight="bold" if bold else "normal")


def band(x0, x1, y0, y1, fc, ec, ls="-", lw=1.0):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                boxstyle="round,pad=0.3,rounding_size=1.0",
                                fc=fc, ec=ec, lw=lw, linestyle=ls, zorder=1))


COLS = [
    (17.5, "教务管理员", ["导入教学计划" + NL + "维护基础数据",
                          "配置约束" + NL + "硬／软／偏好",
                          "排课运行" + NL + "冲突报告",
                          "预览课表" + NL + "确认发布",
                          "调课审核" + NL + "审计查询"]),
    (50.0, "任课教师", ["本人课表查询",
                        "调课／代课申请",
                        "提交时段偏好",
                        "变更通知"]),
    (82.5, "学生", ["本人课表查询",
                    "班级课表查询",
                    "变更通知"]),
]
BAND_W = 29.0
BAND_Y0, BAND_Y1 = 40.0, 113.0
ROWS_TOP, ROW_STEP = 91.0, 11.0

# ---- 角色栏 ----
for cx, role, pages in COLS:
    band(cx - BAND_W / 2, cx + BAND_W / 2, BAND_Y0, BAND_Y1, "#F5F8FC", "#CED4E0")
    rbox(cx, 105.5, BAND_W - 3.0, 10.0, role, fc=PRIMARY, ec=PRIMARY, fs=10.5,
         color="white", bold=True)
    y = ROWS_TOP - (5 - len(pages)) * ROW_STEP / 2.0        # 行数少的栏整体下移居中（不得上移，否则压住栏头）
    for txt in pages:
        rbox(cx, y, BAND_W - 3.0, 9.0, txt, fc="white", ec=PRIMARY, fs=9.2)
        y -= ROW_STEP

# ---- 跨角色入口 ----
BAND_X0, BAND_X1 = 3.0, 97.0
band(BAND_X0, BAND_X1, 24.0, 34.0, "#EDF3FA", PRIMARY, ls=(0, (4, 2.5)), lw=1.2)
ax.text((BAND_X0 + BAND_X1) / 2, 29.0,
        "PiAgent 对话入口（各角色界面悬浮窗）：自然语言命令，无需固定语法" + NL +
        "可用工具按角色白名单开放：管理员全量／教师限本人／学生只读",
        ha="center", va="center", fontsize=8.4, color=PRIMARY, zorder=4)

for cx, _r, _p in COLS:
    ax.annotate("", xy=(cx, BAND_Y0), xytext=(cx, 34.0),
                arrowprops=dict(arrowstyle="-|>", color=C_FLOW, lw=1.0,
                                linestyle=(0, (3, 2)), shrinkA=0, shrinkB=0), zorder=2)

# ---- 公共入口 ----
band(BAND_X0, BAND_X1, 12.0, 21.0, "#F7F7F7", "#CED4E0")
ax.text((BAND_X0 + BAND_X1) / 2, 16.5,
        "公共入口（三类角色共用）：登录／退出 · 打印 · 导出（PDF／Excel）",
        ha="center", va="center", fontsize=8.4, color=C_TEXT, zorder=4)

# ---- 图例 ----
ax.text(3.0, 5.0,
        "白底框＝角色页面（操作层级不超过 3 层）　　浅底虚线框＝跨角色共享入口　　虚箭头＝悬浮入口可进入",
        ha="left", va="center", fontsize=7.9, color=C_EXT, zorder=4)

fig.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005)
out = HERE / "图3-1_用户接口结构图_20261205.png"
fig.savefig(out, dpi=600, facecolor="white")
print("saved", out)
