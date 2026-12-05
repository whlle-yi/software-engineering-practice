# -*- coding: utf-8 -*-
"""生成详设八张接口关系图（图 X-3）的 .tex 源。几何统一，只换内容。
用法：py make_iface.py  →  fig3-3...fig10-3*.tex
"""
import pathlib

HERE = pathlib.Path(__file__).parent

Y_U, Y_M, Y_D, Y_DB = 0.0, -2.55, -5.05, -7.15

SPECS = [
    dict(
        file="fig3-3_M1接口关系图",
        title="M1 用户与权限管理",
        self_name="M1 用户与权限管理（AUTH）",
        self_sig=r"login(name, pwd)$\rightarrow$token；鉴权 fail-closed",
        up=[("表示层 · 登录页", r"POST /api/auth/login"),
            ("表示层 · 业务请求头", "携带会话令牌"),
            ("M2–M7 业务模块", r"authorize(token, 资源, 操作)")],
        up_tags=["HTTPS POST", "HTTPS", "进程内调用"],
        down=[("M8 数据访问与审计", r"读 sys\_user；写 audit\_log")],
        down_tags=["进程内调用"],
        data=[r"读：\textbf{sys\_user}（用户编号、登录名、密码散列、角色、关联身份编号）",
              r"写：\textbf{audit\_log}（认证失败与越权结论）"],
        data_tag="读／写",
    ),
    dict(
        file="fig4-3_M2接口关系图",
        title="M2 基础数据管理",
        self_name="M2 基础数据管理（BASE）",
        self_sig="导入 · 校验 · 维护；文件与表单同路校验",
        up=[("表示层 · 上传接口", r"POST /api/base/import"),
            ("表示层 · 维护表单", r"POST /api/base/\{域\}/save"),
            ("M4／M6／M7", r"query(域, 条件)$\rightarrow$记录集")],
        up_tags=["HTTPS", "HTTPS", "进程内调用"],
        down=[("M8 数据访问与审计", "单事务写入七表")],
        down_tags=["进程内调用"],
        data=[r"读写：course、teacher、student、class\_info、classroom、term、teaching\_task",
              "查重键：开课任务＝学期＋课程＋授课班级＋授课教师"],
        data_tag="读／写",
    ),
    dict(
        file="fig5-3_M3接口关系图",
        title="M3 排课约束配置",
        self_name="M3 排课约束配置（CONF）",
        self_sig="约束录入 · 状态生效 · 取有效集",
        up=[("表示层 · 约束配置页", r"POST /api/conf/*"),
            ("M7 智能体", r"save\_preference(偏好项)"),
            ("M4 排课引擎", r"get\_active\_constraints\\[0pt](term\_id)")],
        up_tags=["HTTPS", "进程内调用", "进程内调用"],
        down=[("M8 数据访问与审计", "读写两表")],
        down_tags=["进程内调用"],
        data=[r"读写：constraint\_config（类型、作用域、权重、生效状态）",
              r"teacher\_preference（教师、偏好项、确认状态）"],
        data_tag="读／写",
    ),
    dict(
        file="fig6-3_M4接口关系图",
        title="M4 自动排课引擎",
        self_name="M4 自动排课引擎（ENGINE）",
        self_sig="两阶段求解：构造 ＋ 优化；冲突检测兜底",
        up=[("管理员页面 · 期初排课", r"solve(term\_id)$\rightarrow$全量解"),
            ("M5 调课审核（事务内）", r"relocal(term\_id, affected)")],
        up_tags=["进程内调用", "进程内调用"],
        down=[("约束建模", r"build\_model"),
              ("搜索求解", r"greedy / optimize"),
              ("冲突检测", r"full\_scan"),
              ("M8 数据访问", "读写分离")],
        down_tags=["", "", "", "读写"],
        data=[r"读：teaching\_task、classroom、teacher、constraint\_config",
              r"写：schedule\_record（写锁串行，与调课重排互斥）"],
        data_tag="读／写",
        n_down=4,
        data_from=4,
    ),
    dict(
        file="fig7-3_M5接口关系图",
        title="M5 调课申请与审核",
        self_name="M5 调课申请与审核（ADJUST）",
        self_sig="申请—审核—重排同一事务",
        up=[("教师申请页", r"apply(...)$\rightarrow$申请编号"),
            ("管理员审核页", r"review(id, verdict)")],
        up_tags=["HTTPS", "HTTPS"],
        down=[("M4 局部重排", r"relocal(term\_id, affected)"),
              ("M6 通知事件", r"notify\_change(affected)"),
              ("M8 数据访问", "读写两表")],
        down_tags=["进程内调用", "进程内调用", "读写"],
        data=[r"读写：adjust\_request（申请编号、任务、原安排、期望、理由、状态、意见）",
              r"schedule\_record（安排与状态变更，与审核同事务提交）"],
        data_tag="读／写",
        n_down=3,
    ),
    dict(
        file="fig8-3_M6接口关系图",
        title="M6 课表查询与通知",
        self_name="M6 课表查询与通知（QUERY）",
        self_sig="视图渲染 · 导出 · 变更触达（全链路只读）",
        up=[("表示层 · 课表查询", r"GET /api/query/*"),
            ("表示层 · 导出下载", "GET /api/query/export"),
            ("M5 调课模块", r"notify\_change(affected)")],
        up_tags=["HTTPS", "HTTPS", "进程内调用"],
        down=[("M8 数据访问与审计", "只读四表，不写审计")],
        down_tags=["只读"],
        data=[r"只读：schedule\_record、teaching\_task、student、class\_info",
              "查询链路不产生写入（导出文件由表示层落盘）"],
        data_tag="只读",
    ),
    dict(
        file="fig9-3_M7接口关系图",
        title="M7 PiAgent 智能体",
        self_name="M7 PiAgent 智能体（AGENT）",
        self_sig="指令解析 · 白名单工具 · 写操作待确认",
        up=[("表示层 · 对话页", r"invoke(instruction, token)"),
            ("表示层 · 待确认项", r"confirm(pending\_id)")],
        up_tags=["HTTPS 流式", "HTTPS"],
        down=[("M1 鉴权", r"authorize(token)"),
              ("M2/M3/M4/M6", "白名单工具调用"),
              ("M8 数据访问", "读写偏好"),
              ("外部大模型 API", "HTTPS ＋ 密钥")],
        down_tags=["进程内调用", "进程内调用", "读写", "HTTPS"],
        data=[r"读写：teacher\_preference（偏好项与确认状态）",
              r"写：audit\_log（工具调用与确认留痕）；模型服务不直接访问数据库"],
        data_tag="读／写",
        n_down=4,
        ext_idx=3,
        data_from=3,
    ),
    dict(
        file="fig10-3_M8接口关系图",
        title="M8 数据访问与审计",
        self_name="M8 数据访问与审计（DAO）",
        self_sig="统一事务边界 · 连接池 · 审计落库",
        up=[("M1–M7 业务模块", "进程内仓储调用（实体）"),
            ("管理员 · 审计查询", r"audit\_query(operator, 区间)")],
        up_tags=["进程内调用", "进程内调用（经 M1）"],
        down=[("MySQL 8.0", "JDBC 连接池（HikariCP）")],
        down_tags=["JDBC"],
        data=[r"13 张表：sys\_user、teacher、student、class\_info、course、classroom、term、",
              r"teaching\_task、schedule\_record、adjust\_request、constraint\_config、",
              r"teacher\_preference、audit\_log"],
        data_tag="SQL",
    ),
]

TEMPLATE = r"""% 图 {num}  {title} · 接口关系图
% 依据：详设 {sec} 接口；pretty-charts T2 报告级，business 色板，四层带版式
\documentclass[border=8pt,10pt]{{standalone}}
\input{{../flow/tikz/preamble.tex}}
\input{{../flow/tikz/flowchart-styles.tex}}
\input{{../flow/tikz/bizmode.tex}}
\input{{ifcommon.tex}}
\setmainfont{{Times New Roman}}
\setCJKmainfont{{SimHei}}
\pcBizMode
\begin{{document}}
\begin{{tikzpicture}}[x=1cm,y=1cm]
{body}
\end{{tikzpicture}}
\end{{document}}
"""


def node_line(key, x, y, name, sig, style="iface up"):
    return ("  \\node[%s] (%s) at (%.2f, %.2f) {%s\\\\[1pt]\n"
            "      {\\small %s}};" % (style, key, x, y, name, sig))


def build(sp):
    num = sp["file"].split("_")[0].replace("fig", "").replace("-", "-")
    num = num[:1] + "-" + num[2:]        # 3-3 / 10-3
    sec = num.split("-")[0] + ".8"
    n_up = len(sp["up"])
    n_dn = sp.get("n_down", len(sp["down"]))

    up_x = {1: [0.0], 2: [-2.3, 2.3], 3: [-4.25, 0.0, 4.25]}[n_up]
    dn_x = {1: [0.0], 2: [-2.3, 2.3], 3: [-4.25, 0.0, 4.25],
            4: [-4.75, -1.58, 1.58, 4.75]}[n_dn]

    L = []
    L.append("  % ---- 上层：调用方 ----")
    for i, ((nm, sg), x) in enumerate(zip(sp["up"], up_x), 1):
        L.append(node_line("u%d" % i, x, Y_U, nm, sg))
    L.append("")
    L.append("  % ---- 本模块 ----")
    L.append(node_line("m", 0, Y_M, sp["self_name"], sp["self_sig"], "iface self"))
    L.append("")
    L.append("  % ---- 下层：子程序／被调模块 ----")
    for i, ((nm, sg), x) in enumerate(zip(sp["down"], dn_x), 1):
        st = "iface ext" if i - 1 == sp.get("ext_idx", -1) else (
            "iface down" if n_dn == 4 else "iface down wide")
        L.append(node_line("d%d" % i, x, Y_D, nm, sg, st))
    L.append("")
    L.append("  % ---- 关联数据结构 ----")
    L.append("  \\node[iface data] (db) at (0, %.2f) {%s};" %
             (Y_DB, "\\\\\n      ".join(sp["data"])))
    L.append("")
    L.append("  % ---- 层名 ----")
    for txt, y in (("上层", Y_U), ("本模块", Y_M), ("下层", Y_D), ("数据结构", Y_DB)):
        L.append("  \\node[iface band, rotate=90] at (-6.62, %.2f) {%s};" % (y, txt))
    L.append("")
    L.append("  % ---- 连线 ----")
    for i, tag in enumerate(sp["up_tags"], 1):
        side = "left=2pt" if i == 1 and n_up == 3 else "right=2pt"
        L.append("  \\draw[iface call] (u%d.south) -- node[iface tag, %s]{%s} "
                 "(m.north -| u%d.south);" % (i, side, tag, i))
    for i, tag in enumerate(sp["down_tags"], 1):
        lab = (" node[iface tag, right=2pt]{%s}" % tag) if tag else ""
        L.append("  \\draw[iface call] (m.south -| d%d.north) --%s (d%d.north);" % (i, lab, i))
    src = sp.get("data_from", len(sp["down"]))
    L.append("  \\draw[iface dataflow] (d%d.south) -- node[iface tag, right=2pt]{%s} (db.north -| d%d.south);"
             % (src, sp["data_tag"], src))
    body = "\n".join(L)
    return TEMPLATE.format(num=num, title=sp["title"], sec=sec, body=body)


for sp in SPECS:
    (HERE / (sp["file"] + ".tex")).write_text(build(sp), encoding="utf-8")
    print("wrote", sp["file"] + ".tex")
