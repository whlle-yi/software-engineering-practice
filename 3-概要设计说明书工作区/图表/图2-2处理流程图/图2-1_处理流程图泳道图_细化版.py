# -*- coding: utf-8 -*-
"""图 2-1 期初排课与调课处理流程图（泳道图·概要设计细化版）。

规范：特定图指定方法/处理流程图制作方法.md（老师图书借阅泳道图为风格基准）。
四泳道（教务管理员/排课系统/任课教师/学生），两阶段（期初排课｜学期调课）。

与《可行性研究报告》图 4-1（同一规范、概念级）的差别是本图补入**设计级节点**：
预览课表（草稿态）与发布前人工确认、调课插入性预检、局部重排范围限定（仅受影响块）、
重排后硬约束复检、退回/回退两条异常支路与全程留痕。
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
from pathlib import Path

NAVY, STEP, RED = "#001F5F", "#DEEBF7", "#D34F4F"
BG, LINE, TEXT, EXC = "#F5F8FC", "#CED4E0", "#121212", "#FAE7E7"
plt.rcParams.update({"font.family": ["Times New Roman", "SimHei"]})

H = 158
fig, ax = plt.subplots(figsize=(6.4, 6.4 * H / 100))
ax.set_xlim(0, 100); ax.set_ylim(0, H); ax.axis("off")

# ---- 泳道 ----
LANES = ["教务管理员", "排课系统", "任课教师", "学生"]
LW = 100 / len(LANES)
CX = [i * LW + LW / 2 for i in range(len(LANES))]
for i, name in enumerate(LANES):
    x0 = i * LW
    ax.add_patch(Rectangle((x0, 0), LW, H - 8, fc=BG, ec="none", zorder=1))
    if i:
        ax.plot([x0, x0], [0, H - 8], color=LINE, lw=0.8, zorder=2)
    ax.add_patch(Rectangle((x0 + 1, H - 8), LW - 2, 7, fc=NAVY, ec="none", zorder=3))
    ax.text(x0 + LW / 2, H - 4.5, name, ha="center", va="center",
            fontsize=10, color="white", fontweight="bold", zorder=4)

# ---- 图元 ----
W, DH = 20, 4.8           # 节点宽 / 高（S、T、U 泳道）
WA = 17                    # A 泳道节点略窄，让出左侧走线走廊
DW, DDH = 16, 6.5         # 菱形宽 / 高


def node(cx, cy, text, style="step", w=W, h=DH):
    if style == "end":
        fc, ec, tc = NAVY, NAVY, "white"
    elif style == "exc":
        fc, ec, tc = EXC, RED, RED
    else:
        fc, ec, tc = STEP, NAVY, TEXT
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                 boxstyle="round,pad=0.25,rounding_size=0.7",
                 fc=fc, ec=ec, lw=0.8, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=7.8,
            color=tc, linespacing=1.45, zorder=4)


def diamond(cx, cy, text):
    ax.add_patch(Polygon([(cx, cy + DDH / 2), (cx + DW / 2, cy),
                          (cx, cy - DDH / 2), (cx - DW / 2, cy)],
                 closed=True, fc=STEP, ec=NAVY, lw=0.9, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=7.6, color=RED, zorder=4)


def elbow(pts):
    for i in range(len(pts) - 2):
        ax.plot([pts[i][0], pts[i + 1][0]], [pts[i][1], pts[i + 1][1]],
                color=NAVY, lw=1.05, zorder=2)
    ax.annotate("", xy=pts[-1], xytext=pts[-2],
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.05,
                                shrinkA=0, shrinkB=0), zorder=4)


def branch(x, y, text):
    ax.text(x, y, text, ha="left", va="center", fontsize=7.4, color=RED, zorder=4)


A, S, T, U = CX            # 12.5 / 37.5 / 62.5 / 87.5
# 行高：节点 y（自上而下）
Y = [141.0, 133.6, 126.2, 118.8, 110.8, 102.8, 94.8, 86.8, 79.4,
     68.9, 61.5, 53.5, 45.5, 37.5, 29.5, 21.5, 13.5, 6.1]

# ---- 阶段分界 ----
ax.plot([0, 100], [74.1, 74.1], color=LINE, lw=1.0, ls=(0, (4, 3)), zorder=2)
ax.text(3, 76.0, "期初排课", ha="left", va="center", fontsize=7.6, color="#666666",
        zorder=4, bbox=dict(fc=BG, ec="none", pad=0.4))
ax.text(3, 72.2, "学期调课", ha="left", va="center", fontsize=7.6, color="#666666",
        zorder=4, bbox=dict(fc=BG, ec="none", pad=0.4))

# ---- 阶段一：期初排课 ----
node(A, Y[0], "导入教学计划\n维护基础数据", w=WA)
node(A, Y[1], "配置三级约束\n硬／软／教师偏好", w=WA)
node(A, Y[2], "触发排课求解", w=WA)
node(S, Y[2], "块级贪心构造\n＋GA／SA 寻优")
node(S, Y[3], "全量硬约束扫描")
diamond(S, Y[4], "硬冲突？")
node(A, Y[4], "调整约束\n重新求解", style="exc", w=WA)
node(S, Y[5], "生成预览课表\n（草稿态·版本 v1）")
diamond(A, Y[6], "预览通过？")
node(A, Y[7], "确认并发布课表", w=WA)
node(S, Y[7], "发布课表\n开放四视图")
node(T, Y[8], "教师自助查询")
node(U, Y[8], "学生自助查询")

# ---- 阶段二：学期调课 ----
node(T, Y[9], "提交调课申请\n（原记录·期望·事由）")
node(A, Y[10], "审核调课申请", w=WA)
diamond(A, Y[11], "审核通过？")
node(T, Y[11], "退回申请\n注明原因", style="exc")
node(S, Y[12], "插入性预检\n教师·班级·教室·容量")
diamond(S, Y[13], "可插入？")
node(T, Y[13], "建议替代时段\n并退回", style="exc")
node(S, Y[14], "局部重排\n（仅受影响块）")
diamond(S, Y[15], "复检通过？")
node(T, Y[15], "回退并\n记录原因", style="exc")
node(S, Y[16], "更新课表\n推送变更通知")
node(U, Y[16], "接收变更通知")
node(A, Y[17], "调课办结\n全程留痕", style="end", w=WA)

# ---- 连线：阶段一 ----
elbow([(A, Y[0] - DH / 2), (A, Y[1] + DH / 2)])                       # 导入→配置
elbow([(A, Y[1] - DH / 2), (A, Y[2] + DH / 2)])                       # 配置→触发
elbow([(A + WA / 2, Y[2]), (S - W / 2, Y[2])])                         # 触发→求解
elbow([(S, Y[2] - DH / 2), (S, Y[3] + DH / 2)])                       # 求解→扫描
elbow([(S, Y[3] - DH / 2), (S, Y[4] + DDH / 2)])                      # 扫描→判断
elbow([(S - DW / 2, Y[4]), (A + WA / 2, Y[4])])                        # 否→调整约束
branch(S - DW / 2 - 3.2, Y[4] + 1.6, "否")
elbow([(S, Y[4] - DDH / 2), (S, Y[5] + DH / 2)])                      # 是→预览课表
branch(S + 1.0, Y[4] - DDH / 2 - 1.5, "是")
elbow([(15.5, Y[4] + DH / 2), (15.5, Y[2] - DH / 2)])                 # 调整约束→重新求解（上行回环）
elbow([(S, Y[5] - DH / 2), (S, Y[6]), (A + DW / 2, Y[6])])            # 预览课表→预览判断
elbow([(A - DW / 2, Y[6]), (1.3, Y[6]), (1.3, 106.6), (5.6, 106.6),
       (5.6, Y[4] - DH / 2)])                                                  # 否→回调整约束（左内边绕行，自下方垂直进入）
branch(1.8, Y[6] + 1.8, "否")
branch(A + 1.5, Y[6] - DDH / 2 - 1.25, "是")
elbow([(A + WA / 2, Y[7]), (S - W / 2, Y[7])])                         # 确认→发布
elbow([(S, Y[7] - DH / 2), (S, Y[8]), (T - W / 2, Y[8])])             # 发布→教师查询
elbow([(T + W / 2, Y[8]), (U - W / 2, Y[8])])                         # 教师→学生

# ---- 连线：阶段二 ----
elbow([(T - W / 2, Y[9]), (48, Y[9]), (48, Y[10]), (A + WA / 2, Y[10])])   # 申请→审核
elbow([(A, Y[10] - DH / 2), (A, Y[11] + DDH / 2)])                        # 审核→判断
elbow([(A + DW / 2, Y[11]), (T - W / 2, Y[11])])                          # 否→退回
branch(A + DW / 2 + 2.0, Y[11] + 1.6, "否")
elbow([(A, Y[11] - DDH / 2), (A, Y[12]), (S - W / 2, Y[12])])             # 是→预检
branch(A + 1.0, Y[11] - DDH / 2 - 1.5, "是")
elbow([(S, Y[12] - DH / 2), (S, Y[13] + DDH / 2)])                        # 预检→可插入判断
elbow([(S + DW / 2, Y[13]), (T - W / 2, Y[13])])                          # 否→建议替代
branch(S + DW / 2 + 1.6, Y[13] + 1.6, "否")
elbow([(S, Y[13] - DDH / 2), (S, Y[14] + DH / 2)])                        # 是→局部重排
branch(S + 1.0, Y[13] - DDH / 2 - 1.5, "是")
elbow([(S, Y[14] - DH / 2), (S, Y[15] + DDH / 2)])                        # 重排→复检判断
elbow([(S + DW / 2, Y[15]), (T - W / 2, Y[15])])                          # 否→回退记录
branch(S + DW / 2 + 1.6, Y[15] + 1.6, "否")
elbow([(S, Y[15] - DDH / 2), (S, Y[16] + DH / 2)])                        # 是→更新推送
branch(S + 1.0, Y[15] - DDH / 2 - 1.5, "是")
elbow([(S + W / 2, Y[16]), (U - W / 2, Y[16])])                           # 推送→学生接收
elbow([(S, Y[16] - DH / 2), (S, Y[17]), (A + WA / 2, Y[17])])              # 更新→办结留痕

fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
OUT = str(Path(__file__).resolve().parent / "图2-1_处理流程图泳道图_细化版_20261205.png")
fig.savefig(OUT, dpi=600)
plt.close(fig)
print("已输出:", OUT)
