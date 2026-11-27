#!/usr/bin/env python3
"""
Complete Parameterized Visual Schema Templates (`cognitive-english-study` v4)
Encapsulates ALL 15 gold-standard open-canvas templates:
  - Mode B (12 pure corpus relation templates): tpl_b01 .. tpl_b12 (support Word overview & Anki 2B micro-schema)
  - Mode A (3 classic grammar framework templates): tpl_a01 .. tpl_a03

Every template renders on a pure-white open canvas (#FFFFFF) using `schema_primitives.py`,
with built-in Noto Sans CJK SC font locking and `parse_math=False` ($-sign safe).
"""
from pathlib import Path
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

import schema_primitives as sp


def _dims(anki_mode: bool):
    if anki_mode:
        return dict(width_in=5.8, height_in=2.95, xlim=(0, 11.6), ylim=(0, 5.9), dpi=180)
    return dict(width_in=11.0, height_in=5.2, xlim=(0, 14.0), ylim=(0, 6.6), dpi=300)


def _fs(base_size: float, anki_mode: bool) -> float:
    """Scale point font sizes proportionally for compact 5.8x2.95 in Anki cards."""
    if not anki_mode:
        return base_size
    return max(6.4, round(base_size * 0.74, 1))


# =====================================================================
# MODE B: 12 PURE CORPUS RELATION TEMPLATES
# =====================================================================

def tpl_b01_force_vs_container(
    out_path,
    title="力动态（推生新实体）vs 容器（框内循环执行）",
    left_term="make a decision", left_sub="施力穿透空白 → 产出新结果",
    right_term="do homework", right_sub="既有任务框内循环 · 不造新物",
    overflow_text="外溢作用力\ndo harm / a favour",
    warning="× do a decision  |  × make homework",
    anki_mode=False,
):
    """Mode B #1: Force Dynamics vs Container Juxtaposition (make/do, break/keep)."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]
    mid = W / 2.0

    # Vertical dashed divider
    ax.plot([mid, mid], [0.95, H - 0.85], color="#CBD5E1", lw=1.4, ls=":")

    # Left: Force penetrating creation threshold
    sp.draw_badge(ax, 0.50, H - 1.05, 1, sp.PALETTE["navy"])
    ax.text(0.82, H - 1.05, left_term, color=sp.PALETTE["navy"], fontsize=_fs(10.5, anki_mode), fontweight="bold", va="center", fontproperties=sp.FP)
    cx = 1.10 if anki_mode else 1.35
    ax.add_patch(Circle((cx, H * 0.50), 0.50 if anki_mode else 0.58, facecolor=sp.PALETTE["navy"], edgecolor="none", zorder=4))
    ax.text(cx, H * 0.50, "施力\n主体", color="white", fontsize=_fs(8.6, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)
    # Creation dashed boundary
    bx = mid * (0.44 if anki_mode else 0.50)
    ax.plot([bx, bx], [H * 0.25, H * 0.72], color=sp.PALETTE["amber"], lw=1.8, ls="--")
    ax.text(bx, H * 0.76, "从无到有边界", color=sp.PALETTE["amber"], fontsize=_fs(7.6, anki_mode), fontweight="bold", ha="center", fontproperties=sp.FP)
    # Output block
    out_x = bx + (0.35 if anki_mode else 0.55)
    sp.draw_pill(ax, out_x, H * 0.36, mid - out_x - 0.25, 1.15, left_term, left_sub,
                 fill=sp.PALETTE["blue_fill"], edge=sp.PALETTE["blue"], text_color=sp.PALETTE["navy"], fontsize=_fs(8.8, anki_mode))
    sp.draw_arc_move(ax, (cx + 0.56, H * 0.50), (out_x - 0.05, H * 0.50), label="创造推力", color=sp.PALETTE["blue"], rad=0.0, label_offset=(0, 0.32), fontsize=_fs(7.8, anki_mode))

    # Right: U-shaped container with internal loop + optional overflow
    sp.draw_badge(ax, mid + 0.45, H - 1.05, 2, sp.PALETTE["teal"])
    ax.text(mid + 0.78, H - 1.05, right_term, color=sp.PALETTE["teal"], fontsize=_fs(10.5, anki_mode), fontweight="bold", va="center", fontproperties=sp.FP)
    ux = mid + (0.32 if anki_mode else 0.55)
    uw = (W - mid) * (0.43 if anki_mode else 0.52)
    uy, uh = H * 0.30, H * 0.36
    sp.draw_u_container(ax, ux, uy, uw, uh, label="既有任务容器", color=sp.PALETTE["teal"], fill=sp.PALETTE["teal_fill"])
    ax.text(ux + uw / 2, uy + uh * 0.52, f"{right_term}\n(框内循环执行)", color=sp.PALETTE["teal"],
            fontsize=_fs(8.6, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)
    # Overflow block
    ox = ux + uw + (0.42 if anki_mode else 0.65)
    if ox + 1.2 < W:
        sp.draw_pill(ax, ox, uy + 0.2, W - ox - 0.28, uh - 0.35, overflow_text,
                     fill=sp.PALETTE["red_fill"], edge=sp.PALETTE["coral"], text_color=sp.PALETTE["red"], fontsize=_fs(7.6, anki_mode))
        sp.draw_arc_move(ax, (ux + uw + 0.05, uy + uh * 0.5), (ox - 0.05, uy + uh * 0.5), color=sp.PALETTE["coral"], rad=0.0, lw=1.6)

    ax.text(mid, 0.42, warning, color=sp.PALETTE["red"], fontsize=_fs(8.4, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


def tpl_b02_force_exchange(
    out_path,
    title="力动态施力方向与对价交换",
    term="earn a salary", agent="施力主体", middle="劳动对价", target="a salary / money",
    contrast="灰底对照：make a profit（资本/经营产出）",
    warning="× win a salary（竞赛才用 win） | × get a salary",
    anki_mode=False,
):
    """Mode B #2: Directional Force / Bidirectional Exchange (earn/pay/take)."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    r_agent = 0.54 if anki_mode else 0.62
    r_mid = 0.50 if anki_mode else 0.58
    ax.add_patch(Circle((1.55, H * 0.58), r_agent, facecolor=sp.PALETTE["blue_fill"], edgecolor=sp.PALETTE["blue"], lw=2.0, zorder=4))
    ax.text(1.55, H * 0.58, agent, color=sp.PALETTE["navy"], fontsize=_fs(9.0, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)

    ax.add_patch(Circle((W * 0.46, H * 0.58), r_mid, facecolor=sp.PALETTE["amber_fill"], edgecolor=sp.PALETTE["amber"], lw=1.8, ls="--", zorder=4))
    ax.text(W * 0.46, H * 0.58, middle, color=sp.PALETTE["amber"], fontsize=_fs(8.8, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)

    sp.draw_pill(ax, W * 0.67, H * 0.46, W * 0.28, 1.05, target, f"目标搭配：{term}",
                 fill=sp.PALETTE["blue_fill"], edge=sp.PALETTE["blue"], text_color=sp.PALETTE["navy"], fontsize=_fs(9.2, anki_mode))

    sp.draw_arc_move(ax, (1.55 + r_agent + 0.05, H * 0.66), (W * 0.46 - r_mid - 0.04, H * 0.66), label="① 持续付出", color=sp.PALETTE["blue"], rad=-0.26, label_offset=(0, 0.34), fontsize=_fs(7.8, anki_mode))
    sp.draw_arc_move(ax, (W * 0.46 - r_mid - 0.04, H * 0.50), (1.55 + r_agent + 0.05, H * 0.50), label="② 对价回流", color=sp.PALETTE["amber"], rad=-0.26, label_offset=(0, -0.34), fontsize=_fs(7.8, anki_mode))
    sp.draw_arc_move(ax, (W * 0.46 + r_mid + 0.04, H * 0.58), (W * 0.67 - 0.06, H * 0.58), label=term.split()[0], color=sp.PALETTE["amber"], rad=0.0, label_offset=(0, 0.28), fontsize=_fs(8.4, anki_mode))

    # Grey minimal-pair reference + red warning
    sp.draw_pill(ax, 0.6, 1.05, W - 1.2, 0.68, contrast, fill=sp.PALETTE["grey_fill"], edge=sp.PALETTE["grey_line"], text_color=sp.PALETTE["muted"], lw=1.1, ls="--", fontsize=_fs(8.2, anki_mode), bold=False)
    ax.text(W / 2, 0.45, warning, color=sp.PALETTE["red"], fontsize=_fs(8.4, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


def tpl_b03_path_divergence(
    out_path,
    title="路径拓扑多路分叉（共享原状起点 + 水平常轨）",
    origin="原状\n起点",
    branches=None,
    anki_mode=False,
):
    """Mode B #3: Multi-branch Path Topology (Word overview; binary minimal-pair slice in anki_mode)."""
    if branches is None:
        if anki_mode:
            branches = [
                ("go | 骤然偏离常轨（负面/失能）", "go mad / bald / blind", sp.PALETTE["red"], "up"),
                ("get / become | 灰底对照：平稳入槽（常轨）", "get angry · become famous", sp.PALETTE["muted"], "flat"),
            ]
        else:
            branches = [
                ("go | 骤然偏离常轨（负面/失能）", "go mad / bald / blind", sp.PALETTE["red"], "up"),
                ("turn | 触及阈值翻转（鲜明变色）", "turn red / gold / white", sp.PALETTE["amber"], "mid_up"),
                ("get / become | 平稳入槽（常轨）", "get angry · become famous", sp.PALETTE["blue"], "flat"),
                ("grow | 渐进累积轨迹（离散递增）", "grow older / louder", sp.PALETTE["teal"], "mid_down"),
                ("fall | 重力失控下坠入低谷容器", "fall ill / silent / asleep", sp.PALETTE["purple"], "down"),
            ]
    elif anki_mode and len(branches) > 2:
        branches = [branches[0], branches[1]]

    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    ox, oy = 1.25, H * 0.48
    ax.add_patch(Circle((ox, oy), 0.50 if anki_mode else 0.55, facecolor=sp.PALETTE["navy"], edgecolor="none", zorder=5))
    ax.text(ox, oy, origin, color="white", fontsize=_fs(8.8, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=6)

    n = len(branches)
    # Horizontal baseline rail (only needed for multi-branch fan-out)
    if n > 2:
        ax.plot([ox + 0.52, W * 0.44], [oy, oy], color=sp.PALETTE["grey_line"], lw=1.8, ls="--", zorder=2)

    ys = [H * 0.66, H * 0.30] if n == 2 else np.linspace(H - 1.15, 0.78, n)
    bx = W * 0.48 if n == 2 else W * 0.46
    bw = W - bx - 0.4
    bh = 1.12 if n == 2 else min(0.82, (H - 1.6) / n * 0.82)

    for idx, (lbl, ex, col, kind) in enumerate(branches):
        y = ys[idx]
        is_grey_ref = anki_mode and idx == 1
        fill_c = sp.PALETTE["grey_fill"] if is_grey_ref else "#FFFFFF"
        ls_c = "--" if is_grey_ref else "-"
        sp.draw_pill(ax, bx, y - bh / 2, bw, bh, lbl, ex, fill=fill_c, edge=col, text_color=col, lw=1.4 if is_grey_ref else 1.7, ls=ls_c, fontsize=_fs(8.4, anki_mode))
        rad = 0.0 if kind == "flat" else (-0.18 if "up" in kind else 0.18)
        sp.draw_badge(ax, bx - 0.35, y, idx + 1, col, radius=0.16)
        sp.draw_arc_move(ax, (ox + 0.55, oy), (bx - 0.56, y), color=col, rad=rad, lw=1.6 if is_grey_ref else 1.9, ls=ls_c)
        if kind == "mid_down":
            for t in (0.35, 0.65):
                px = ox + 0.58 + (bx - ox - 0.63) * t
                py = oy + (y - oy) * t - 0.12
                ax.scatter([px], [py], s=36, c=[col], zorder=6)

    sp.save_canvas(fig, out_path)


def tpl_b04_uncountable_vs_countable(
    out_path,
    title="容器界限：[U] 虚线无界连续体 vs [C] 实线硬壳个体",
    u_term="travel [U]", u_desc="广义抽象漫游过程（禁加 a/an）",
    c_items=("a (long) journey [C] — 单次两地路程", "a (business) trip [C] — 单次往返出差"),
    warning="× a travel  |  × a business travel",
    anki_mode=False,
):
    """Mode B #4: Container Boundary [U] vs [C] (weather/travel/research)."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    # Left: dashed uncountable wave container
    lx, ly, lw, lh = 0.55, 1.35, W * 0.38, H - 2.45
    ax.add_patch(FancyBboxPatch((lx, ly), lw, lh, boxstyle="round,pad=0.04,rounding_size=0.14",
                                facecolor=sp.PALETTE["teal_fill"], edgecolor=sp.PALETTE["teal"], lw=2.0, ls="--", zorder=3))
    xs = np.linspace(lx + 0.25, lx + lw - 0.25, 60)
    for wy in (ly + lh * 0.78, ly + lh * 0.22):
        ax.plot(xs, wy + 0.08 * np.sin((xs - lx) * 4.2), color="#10B981", lw=1.2, alpha=0.65, zorder=4)
    ax.text(lx + lw / 2, ly + lh * 0.56, u_term, color=sp.PALETTE["teal"], fontsize=_fs(13, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)
    ax.text(lx + lw / 2, ly + lh * 0.38, u_desc, color="#047857", fontsize=_fs(8.4, anki_mode), ha="center", va="center", fontproperties=sp.FP, zorder=5)

    # Center cut arrow
    sp.draw_arc_move(ax, (lx + lw + 0.15, H * 0.50), (W * 0.55, H * 0.50), label="定界切分", color=sp.PALETTE["amber"], rad=0.0, label_offset=(0, 0.34), fontsize=_fs(8.2, anki_mode))

    # Right: hard-shell countable boxes
    rx = W * 0.56
    rw = W - rx - 0.55
    n = len(c_items)
    ys = np.linspace(H - 1.75, 1.85, n) if n > 1 else [H * 0.50]
    for idx, item in enumerate(c_items):
        sp.draw_pill(ax, rx, ys[idx] - 0.52, rw, 1.04, item, fill="#FFFFFF", edge=sp.PALETTE["slate"], text_color=sp.PALETTE["navy"], lw=1.8, fontsize=_fs(8.8, anki_mode))

    ax.text(W / 2, 0.55, warning, color=sp.PALETTE["red"], fontsize=_fs(8.6, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


def tpl_b05_polarity_scale(
    out_path,
    title="连续极性标尺（绿适度甜蜜带 + 红越界阈值）",
    sweet_label="适度甜蜜带", threshold_label="越界警戒红线",
    points=None,
    warning="语境分界：越过红线即转为明显贬义/异常状态",
    anki_mode=False,
):
    """Mode B #5: Continuous Polarity & Degree Scale."""
    if points is None:
        points = [
            (2.2, "determined", "褒·适度坚定", sp.PALETTE["teal"], 90, False),
            (5.4, "stubborn", "轻贬·固执", sp.PALETTE["amber"], 115, True),
            (8.2, "obstinate", "中贬·顽固", sp.PALETTE["coral"], 135, False),
            (10.6, "pig-headed", "极贬·死脑筋", sp.PALETTE["red"], 155, False),
        ]
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    # Rescale point x to canvas
    scaled = [(0.9 + (px / 12.0) * (W - 1.8), lbl, sub, col, sz, hl) for px, lbl, sub, col, sz, hl in points]
    y = H * 0.50
    sp.draw_polarity_scale(ax, 0.75, W - 0.75, y, (0.9, W * 0.34), W * 0.36, scaled, threshold_label=threshold_label)
    ax.text(W * 0.21, y + 0.34, sweet_label, color=sp.PALETTE["teal"], fontsize=_fs(8.2, anki_mode), fontweight="bold", ha="center", fontproperties=sp.FP)
    ax.text(W / 2, 0.55, warning, color=sp.PALETTE["muted"], fontsize=_fs(8.2, anki_mode), ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


def tpl_b06_root_prefix_radial(
    out_path,
    title="词根原型核 + 前缀空间矢量放射",
    root="CEDE", root_mean="走 / 移步",
    left_term="concede", left_prefix="con-（受压后退让步）",
    right_term="proceed", right_prefix="pro-（灰底·向前推进）",
    warning="对照：proceed 向前推进 vs. concede 退让一步但守住底线",
    anki_mode=False,
):
    """Mode B #6: Center-Periphery Root Core + Directional Prefix Vectors."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]
    cx, cy = W / 2.0, H * 0.52

    # Dashed boundary ring around root
    ax.add_patch(Circle((cx, cy), 1.15 if anki_mode else 1.35, facecolor="none", edgecolor="#CBD5E1", lw=1.4, ls="--", zorder=2))
    r_core = 0.64 if anki_mode else 0.72
    r_side = 0.68 if anki_mode else 0.78
    ax.add_patch(Circle((cx, cy), r_core, facecolor=sp.PALETTE["amber_fill"], edgecolor=sp.PALETTE["amber"], lw=2.2, zorder=4))
    ax.text(cx, cy, f"{root}\n{root_mean}", color=sp.PALETTE["amber"], fontsize=_fs(9.8, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)

    # Left highlighted target
    ax.add_patch(Circle((W * 0.16, cy), r_side, facecolor=sp.PALETTE["blue_fill"], edgecolor=sp.PALETTE["navy"], lw=2.2, zorder=4))
    ax.text(W * 0.16, cy, left_term, color=sp.PALETTE["navy"], fontsize=_fs(10.2, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)
    sp.draw_arc_move(ax, (cx - r_core - 0.04, cy), (W * 0.16 + r_side + 0.06, cy), label=left_prefix, color=sp.PALETTE["navy"], rad=0.0, label_offset=(0, 0.36), fontsize=_fs(8.0, anki_mode))

    # Right grey reference
    ax.add_patch(Circle((W * 0.84, cy), r_side - 0.04, facecolor=sp.PALETTE["grey_fill"], edgecolor=sp.PALETTE["grey_line"], lw=1.4, ls="--", zorder=4))
    ax.text(W * 0.84, cy, right_term, color=sp.PALETTE["muted"], fontsize=_fs(9.6, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=5)
    sp.draw_arc_move(ax, (cx + r_core + 0.04, cy), (W * 0.84 - r_side - 0.02, cy), label=right_prefix, color=sp.PALETTE["grey_line"], rad=0.0, ls="--", label_offset=(0, 0.36), fontsize=_fs(7.8, anki_mode))

    ax.text(W / 2, 0.55, warning, color=sp.PALETTE["muted"], fontsize=_fs(8.2, anki_mode), ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


def tpl_b07_metonymy_ripple(
    out_path,
    title="转喻邻近激活：点亮局部触发点 → 激活整体事件",
    literal="字面局部：a phone（电话器物）",
    trigger="局部\n触发点", whole="整体事件：make a phone call（完成通话）",
    anki_mode=False,
):
    """Mode B #7: Metonymy Eccentric Ripple Activation."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    sp.draw_pill(ax, 0.55, H * 0.36, W * 0.28, 1.35, "灰底字面参照", literal,
                 fill=sp.PALETTE["grey_fill"], edge=sp.PALETTE["grey_line"], text_color=sp.PALETTE["muted"], lw=1.3, ls="--", fontsize=_fs(8.4, anki_mode))
    sp.draw_arc_move(ax, (0.55 + W * 0.28 + 0.1, H * 0.50), (W * 0.43, H * 0.50), label="邻近转喻", color=sp.PALETTE["amber"], rad=0.0, label_offset=(0, 0.32), fontsize=_fs(8.0, anki_mode))

    # Outer whole-event ellipse + inner glowing trigger dot + concentric dashed ripple
    from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((W * 0.69, H * 0.50), W * 0.48, H * 0.50, facecolor=sp.PALETTE["teal_fill"], edgecolor=sp.PALETTE["teal"], lw=2.0, zorder=3))
    ax.add_patch(Circle((W * 0.55, H * 0.50), 0.80 if anki_mode else 0.92, facecolor="none", edgecolor=sp.PALETTE["amber"], lw=1.3, ls="--", zorder=4))
    ax.add_patch(Circle((W * 0.55, H * 0.50), 0.46 if anki_mode else 0.52, facecolor=sp.PALETTE["amber"], edgecolor="white", lw=1.6, zorder=5))
    ax.text(W * 0.55, H * 0.50, trigger, color="white", fontsize=_fs(8.4, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=6)
    ax.text(W * 0.77, H * 0.50, whole, color=sp.PALETTE["teal"], fontsize=_fs(9.2, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=6)

    sp.save_canvas(fig, out_path)


def tpl_b08_frame_event_flow(
    out_path,
    title="场景脚本与事件流（Frame Semantics）",
    stage1="① board the plane\n（灰底前序阶段）",
    cutoff="起飞截止红线",
    stage2="② miss a connecting flight\n（衔接截断 · 目标搭配）",
    warning="同场景语料：fasten seatbelts / delayed taking off  |  × lose a flight",
    anki_mode=False,
):
    """Mode B #8: Scenario Frame Event Flow with Cutoff Line."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    sp.draw_pill(ax, 0.65, H * 0.36, W * 0.30, 1.35, stage1, fill=sp.PALETTE["grey_fill"], edge=sp.PALETTE["grey_line"], text_color=sp.PALETTE["muted"], lw=1.3, ls="--", fontsize=_fs(8.6, anki_mode))
    cx = W * 0.48
    ax.plot([cx, cx], [H * 0.22, H * 0.78], color=sp.PALETTE["red"], lw=2.2, ls="--", zorder=5)
    ax.text(cx, H * 0.82, cutoff, color=sp.PALETTE["red"], fontsize=_fs(8.2, anki_mode), fontweight="bold", ha="center", fontproperties=sp.FP)
    sp.draw_arc_move(ax, (0.65 + W * 0.30 + 0.1, H * 0.50), (cx - 0.10, H * 0.50), color=sp.PALETTE["red"], rad=0.0, lw=2.0)

    sp.draw_pill(ax, cx + 0.55, H * 0.34, W - cx - 1.15, 1.45, stage2, fill=sp.PALETTE["teal_fill"], edge=sp.PALETTE["teal"], text_color=sp.PALETTE["teal"], lw=2.0, fontsize=_fs(9.0, anki_mode))
    ax.text(W / 2, 0.52, warning, color=sp.PALETTE["muted"], fontsize=_fs(8.2, anki_mode), ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


def tpl_b09_register_zoom(
    out_path,
    title="语域视角缩放三阶梯（口语近景 → 中性 → 书面远景）",
    infml="OK / got it\n口语近景 (infml)",
    neutral="accept\n中性中景 (neutral)",
    fml="acknowledge\n书面远景 (fml)",
    anki_mode=False,
):
    """Mode B #9: Register Perspective Zoom 3-Tier Frame."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    sp.draw_pill(ax, 0.55, H * 0.36, W * 0.21, 1.15, infml, fill=sp.PALETTE["grey_fill"], edge=sp.PALETTE["grey_line"], text_color=sp.PALETTE["muted"], lw=1.2, ls="--", fontsize=_fs(8.4, anki_mode))
    sp.draw_pill(ax, W * 0.33, H * 0.33, W * 0.22, 1.35, neutral, fill="#FFFFFF", edge=sp.PALETTE["slate"], text_color=sp.PALETTE["slate"], lw=1.5, fontsize=_fs(8.8, anki_mode))

    # Rightmost: real L-shaped zoom viewfinder brackets around formal word
    fx, fy, fw, fh = W * 0.68, H * 0.28, W * 0.28, 1.68
    sp.draw_zoom_frame(ax, fx, fy, fw, fh, color=sp.PALETTE["teal"])
    sp.draw_pill(ax, fx + 0.18, fy + 0.20, fw - 0.36, fh - 0.40, fml, fill=sp.PALETTE["teal_fill"], edge=sp.PALETTE["teal"], text_color=sp.PALETTE["teal"], lw=1.9, fontsize=_fs(9.4, anki_mode))

    sp.draw_arc_move(ax, (0.55 + W * 0.21 + 0.08, H * 0.48), (W * 0.33 - 0.08, H * 0.48), color=sp.PALETTE["grey_line"], rad=0.0, lw=1.5)
    sp.draw_arc_move(ax, (W * 0.55 + 0.08, H * 0.48), (fx - 0.08, H * 0.48), label="拉远正式化", color=sp.PALETTE["teal"], rad=0.0, label_offset=(-0.05, 0.38), fontsize=_fs(7.8, anki_mode))
    sp.save_canvas(fig, out_path)


def tpl_b10_logic_gate(
    out_path,
    title="逻辑连接闸门：承认补充 vs 180°推翻前提",
    premise="前提 P",
    grey_term="on the other hand", grey_sub="✓ 承认 P + 补充另一面（灰底）",
    target_term="on the contrary", target_sub="× 直接推翻 P + 180°翻转真相",
    anki_mode=False,
):
    """Mode B #10: Logical Connector Gate / Premise Fork."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    ax.add_patch(Circle((1.45, H * 0.50), 0.54 if anki_mode else 0.62, facecolor=sp.PALETTE["navy"], edgecolor="none", zorder=5))
    ax.text(1.45, H * 0.50, premise, color="white", fontsize=_fs(9.4, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP, zorder=6)

    sp.draw_pill(ax, W * 0.42, H * 0.58, W * 0.52, 1.05, grey_term, grey_sub, fill=sp.PALETTE["grey_fill"], edge=sp.PALETTE["grey_line"], text_color=sp.PALETTE["muted"], lw=1.3, ls="--", fontsize=_fs(9.0, anki_mode))
    sp.draw_pill(ax, W * 0.42, H * 0.20, W * 0.52, 1.12, target_term, target_sub, fill=sp.PALETTE["red_fill"], edge=sp.PALETTE["red"], text_color=sp.PALETTE["red"], lw=2.0, fontsize=_fs(9.4, anki_mode))

    sp.draw_arc_move(ax, (2.05, H * 0.56), (W * 0.42 - 0.08, H * 0.67), color=sp.PALETTE["grey_line"], rad=-0.12, ls="--", lw=1.5)
    sp.draw_arc_move(ax, (2.05, H * 0.44), (W * 0.42 - 0.08, H * 0.30), label="180°翻转", color=sp.PALETTE["red"], rad=0.14, label_offset=(0, -0.30), fontsize=_fs(8.0, anki_mode))
    sp.save_canvas(fig, out_path)


def tpl_b11_sound_confusable_fork(
    out_path,
    title="相变与易混双轨分叉对照",
    anchor="冻硬固体\n(同源起点)",
    top_term="thaw（回软解冻）", top_sub="冻土/冻肉保持固态变软（the ground thaws）",
    bot_term="melt（化为液体）", bot_sub="冰/雪液化成水（ice/snow melts）",
    anki_mode=False,
):
    """Mode B #11: Phase-Change / Sound-Symbolism / Confusable Dual Fork."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    sp.draw_pill(ax, 0.65, H * 0.38, W * 0.22, 1.30, anchor, fill="#EFF6FF", edge=sp.PALETTE["navy"], text_color=sp.PALETTE["navy"], lw=1.9, radius=0.05, fontsize=_fs(9.0, anki_mode))
    sp.draw_pill(ax, W * 0.44, H * 0.58, W * 0.50, 1.05, top_term, top_sub, fill=sp.PALETTE["teal_fill"], edge=sp.PALETTE["teal"], text_color=sp.PALETTE["teal"], lw=1.8, ls="--", radius=0.22, fontsize=_fs(9.0, anki_mode))
    sp.draw_pill(ax, W * 0.44, H * 0.18, W * 0.50, 1.05, bot_term, bot_sub, fill=sp.PALETTE["amber_fill"], edge=sp.PALETTE["amber"], text_color=sp.PALETTE["amber"], lw=1.8, fontsize=_fs(9.0, anki_mode))

    sp.draw_arc_move(ax, (0.65 + W * 0.22 + 0.08, H * 0.56), (W * 0.44 - 0.08, H * 0.68), color=sp.PALETTE["teal"], rad=-0.10, lw=1.8)
    sp.draw_arc_move(ax, (0.65 + W * 0.22 + 0.08, H * 0.44), (W * 0.44 - 0.08, H * 0.28), color=sp.PALETTE["amber"], rad=0.10, lw=1.8)
    sp.save_canvas(fig, out_path)


def tpl_b12_idiom_outside_ring(
    out_path,
    title="非理据惯例环外四维解析（反过度脑补红线）",
    term="make or break",
    angle_label="合法视角④：语音韵律粘性",
    detail="重-轻-重拍点（● — ○ — ●）+ 尾韵锁定 -ake ↔ -eak",
    is_rhythm=True,
    warning="× do or break（破坏韵律与固化搭配）",
    anki_mode=False,
):
    """Mode B #12: Outside-Ring Non-Motivated Idiom 4-Angle Anchor (with rhythm beats & rhyme arc)."""
    d = _dims(anki_mode)
    fig, ax = sp.init_canvas(**d, title=title)
    W, H = d["xlim"][1], d["ylim"][1]

    # Left: dashed spatial ring (clearly marked outside)
    ax.add_patch(Circle((W * 0.18, H * 0.52), 0.90 if anki_mode else 1.05, facecolor=sp.PALETTE["grey_fill"], edgecolor=sp.PALETTE["grey_line"], lw=1.6, ls="--", zorder=3))
    ax.text(W * 0.18, H * 0.52, "共时理据环\n（本词位于环外\n禁止强行脑补）", color=sp.PALETTE["muted"], fontsize=_fs(8.0, anki_mode), ha="center", va="center", fontproperties=sp.FP, zorder=4)

    # Red anti-overinterpretation divider
    dx = W * 0.34
    ax.plot([dx, dx], [1.0, H - 0.95], color=sp.PALETTE["red"], lw=2.0, ls="--")
    ax.text(dx, H - 0.80, "反脑补边界", color=sp.PALETTE["red"], fontsize=_fs(7.8, anki_mode), fontweight="bold", ha="center", fontproperties=sp.FP)

    # Right: legal anchor card
    rx, rw = dx + 0.45, W - dx - 0.95
    ax.text(rx + rw / 2, H - 1.15, angle_label, color=sp.PALETTE["purple"], fontsize=_fs(9.4, anki_mode), fontweight="bold", ha="center", fontproperties=sp.FP)

    if is_rhythm:
        # Rhythm beats ● — ○ — ● above term + rhyme arc below
        by = H * 0.65
        ax.plot([rx + rw * 0.25, rx + rw * 0.75], [by, by], color=sp.PALETTE["grey_line"], lw=1.4, zorder=3)
        ax.scatter([rx + rw * 0.25, rx + rw * 0.50, rx + rw * 0.75], [by, by, by],
                   s=[110, 65, 110], c=[sp.PALETTE["coral"], "#FFFFFF", sp.PALETTE["coral"]],
                   edgecolors=sp.PALETTE["coral"], linewidths=1.8, zorder=5)
        ax.text(rx + rw / 2, H * 0.48, term, color=sp.PALETTE["navy"], fontsize=_fs(14, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP)
        sp.draw_arc_move(ax, (rx + rw * 0.26, H * 0.37), (rx + rw * 0.74, H * 0.37), label="尾韵锁定", color=sp.PALETTE["coral"], rad=0.28, label_offset=(0, -0.30), fontsize=_fs(7.8, anki_mode))
    else:
        sp.draw_pill(ax, rx + 0.3, H * 0.36, rw - 0.6, 1.30, term, detail, fill=sp.PALETTE["purple_fill"], edge=sp.PALETTE["purple"], text_color=sp.PALETTE["purple"], lw=1.9, fontsize=_fs(10.0, anki_mode))

    ax.text(W / 2, 0.48, warning, color=sp.PALETTE["red"], fontsize=_fs(8.4, anki_mode), fontweight="bold", ha="center", va="center", fontproperties=sp.FP)
    sp.save_canvas(fig, out_path)


# =====================================================================
# MODE A: 3 CLASSIC GRAMMAR FRAMEWORK TEMPLATES
# =====================================================================

def tpl_a01_zoom_slot_endweight(
    out_path,
    title="具身极简图式｜视角缩放（取景框压缩）+ 层级/槽位嵌套（凹槽卡扣与尾重滑轨）",
    tokens=("He", "is", "smart"),
    tag="that", clause_body="he is smart",
    main_verb="is true",
    endweight_left="It is true",
):
    """Mode A #1: Gold-standard Ch12 Viewfinder Zoom + Slot Nesting + End-Weight Slide."""
    fig, ax = sp.init_canvas(width_in=11.4, height_in=5.4, xlim=(0, 14.2), ylim=(0, 6.75), dpi=300, title=title)

    # Top-left viewfinder zoom
    sp.draw_badge(ax, 0.45, 5.75, 1, sp.PALETTE["navy"])
    sp.draw_zoom_frame(ax, 0.55, 4.05, 3.85, 1.65, label="近景动态事件（独立小句）", color=sp.PALETTE["navy"])
    xs = [0.75, 1.98, 3.05]
    ws = [1.02, 0.85, 1.15]
    for tok, x, w in zip(tokens, xs, ws):
        sp.draw_pill(ax, x, 4.35, w, 0.76, tok, fill=sp.PALETTE["blue_fill"], edge=sp.PALETTE["blue"], text_color=sp.PALETTE["navy"], fontsize=9.4)
    ax.plot([0.85, 1.15], [3.98, 2.72], color=sp.PALETTE["slate"], lw=1.4, ls="--")
    ax.plot([4.15, 3.85], [3.98, 2.72], color=sp.PALETTE["slate"], lw=1.4, ls="--")
    ax.text(2.48, 3.35, "拉远缩放：事件物化", color=sp.PALETTE["slate"], fontsize=8.2, fontweight="bold", ha="center", va="center", fontproperties=sp.FP,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#CBD5E1", lw=0.9))

    # Compressed clause brick
    sp.draw_badge(ax, 0.72, 2.60, 2, sp.PALETTE["teal"])
    sp.draw_tag_block(ax, 0.82, 1.82, 1.15, 2.35, 0.80, tag, clause_body, tag_color=sp.PALETTE["teal"], body_fill=sp.PALETTE["teal_fill"], fontsize=9.6)

    # Right top: main clause backbone with dashed slots
    ax.add_patch(FancyBboxPatch((5.35, 3.65), 8.45, 2.15, boxstyle="round,pad=0.04,rounding_size=0.18", facecolor="white", edgecolor=sp.PALETTE["navy"], lw=1.8, zorder=2))
    ax.text(9.58, 5.52, "主句五种基本句型骨架（带虚线凹槽缺口）", color=sp.PALETTE["navy"], fontsize=9.4, fontweight="bold", ha="center", fontproperties=sp.FP)
    sp.draw_slot_cutout(ax, 5.65, 3.92, 2.55, 1.25, "主语凹槽 [S]", "可嵌入主语从句", color=sp.PALETTE["blue"], fill=sp.PALETTE["blue_fill"])
    sp.draw_pill(ax, 8.42, 4.02, 2.25, 1.05, "主句核心谓语", f"[{main_verb} / V]", fill=sp.PALETTE["navy"], edge=sp.PALETTE["navy"], text_color="white", fontsize=9.2)
    sp.draw_slot_cutout(ax, 10.90, 3.92, 2.62, 1.25, "宾/表/宾补槽", "可嵌入宾从/表从/宾补从", color=sp.PALETTE["blue"], fill=sp.PALETTE["blue_fill"])

    # Blue insertion arc into [S] slot
    sp.draw_arc_move(ax, (4.35, 2.30), (6.35, 3.88), label="③ 对位卡入凹槽", color=sp.PALETTE["blue"], rad=-0.20, label_offset=(-0.35, 0.35), fontsize=8.2)

    # Bottom right: End-weight slide
    ax.add_patch(FancyBboxPatch((5.35, 0.95), 8.45, 1.75, boxstyle="round,pad=0.04,rounding_size=0.18", facecolor=sp.PALETTE["teal_fill"], edgecolor=sp.PALETTE["teal"], lw=1.6, zorder=2))
    ax.text(9.58, 2.42, "尾重原则（End-Weight）：主语过重时 It 占位、重块沿滑轨后移", color=sp.PALETTE["teal"], fontsize=9.0, fontweight="bold", ha="center", fontproperties=sp.FP)
    sp.draw_pill(ax, 5.65, 1.18, 2.65, 0.88, endweight_left, fill="#FFFBEB", edge=sp.PALETTE["amber"], text_color=sp.PALETTE["amber"], fontsize=9.4)
    sp.draw_tag_block(ax, 8.65, 1.18, 1.15, 3.65, 0.88, tag, f"{clause_body}（重块落尾）", tag_color=sp.PALETTE["teal"], body_fill="white", fontsize=9.2)
    sp.draw_arc_move(ax, (7.05, 3.85), (9.45, 2.75), label="④ 尾重滑轨后移", color=sp.PALETTE["amber"], rad=0.14, ls="--", label_offset=(0.85, 0.12), fontsize=8.0)

    sp.save_canvas(fig, out_path)


def tpl_a02_path_calibration(
    out_path,
    title="具身极简图式｜路径校准 + 路标卡扣装配（红弧归位 vs 锁定不动）",
    src_a=("Will", "people live...?"), tag_a="whether", body_a="people will live...",
    src_b=("Who(主)", "is late?"), tag_b="who", body_b="is late（本身作主语）",
):
    """Mode A #2: Gold-standard Ch12 Path Calibration (red inversion-return arc vs locked order)."""
    fig, ax = sp.init_canvas(width_in=11.4, height_in=4.4, xlim=(0, 14.2), ylim=(0, 5.4), dpi=300, title=title)

    # Track 1: Inversion return
    sp.draw_badge(ax, 0.50, 3.75, 1, sp.PALETTE["red"])
    sp.draw_pill(ax, 0.85, 3.30, 1.25, 0.88, src_a[0], fill=sp.PALETTE["red_fill"], edge=sp.PALETTE["red"], text_color=sp.PALETTE["red"], fontsize=9.6)
    sp.draw_pill(ax, 2.22, 3.30, 2.45, 0.88, src_a[1], fill=sp.PALETTE["teal_fill"], edge=sp.PALETTE["teal"], text_color=sp.PALETTE["navy"], fontsize=9.4)
    sp.draw_arc_move(ax, (1.48, 4.22), (3.10, 4.22), label="红弧归位·取消倒装", color=sp.PALETTE["red"], rad=-0.38, label_offset=(0.0, 0.36), fontsize=8.0)
    sp.draw_arc_move(ax, (4.75, 3.74), (6.05, 3.74), label="加卡扣", color=sp.PALETTE["teal"], rad=0.0, label_offset=(0, 0.28), fontsize=8.0)
    sp.draw_tag_block(ax, 6.15, 3.30, 1.45, 3.65, 0.88, tag_a, body_a, tag_color=sp.PALETTE["teal"], body_fill=sp.PALETTE["teal_fill"], fontsize=9.4)
    ax.text(11.55, 3.74, "助动词归位恢复 S+V\n前端卡扣补回疑问义", color=sp.PALETTE["text"], fontsize=8.5, va="center", fontproperties=sp.FP)

    # Track 2: Locked order (subject wh-)
    sp.draw_badge(ax, 0.50, 1.55, 2, sp.PALETTE["teal"])
    sp.draw_pill(ax, 0.85, 1.10, 3.82, 0.88, f"{src_b[0]}  {src_b[1]}", fill=sp.PALETTE["teal_fill"], edge=sp.PALETTE["teal"], text_color=sp.PALETTE["navy"], fontsize=9.4)
    sp.draw_arc_move(ax, (4.75, 1.54), (6.05, 1.54), label="锁定不动", color=sp.PALETTE["teal"], rad=0.0, label_offset=(0, 0.28), fontsize=8.0)
    sp.draw_tag_block(ax, 6.15, 1.10, 1.45, 3.65, 0.88, tag_b, body_b, tag_color=sp.PALETTE["navy"], body_fill=sp.PALETTE["blue_fill"], fontsize=9.4)
    ax.text(11.55, 1.54, "wh- 本身作主语\n已是正序，直接入槽", color=sp.PALETTE["teal"], fontsize=8.5, fontweight="bold", va="center", fontproperties=sp.FP)

    sp.save_canvas(fig, out_path)


def tpl_a03_c1_synthesis_spine(
    out_path,
    title="C1 闭卷合成总图｜四步合拢推演总枢纽",
    step1=("路标", "陈述语序 S + V"),
    slots=(("名词从句 [S/O/P]", "核心必选·删之残缺"), ("定语从句 [← N]", "NP 内部后置限定"), ("状语从句 [+ Adv]", "外围背景·删之完整")),
    fork=("缺主/宾/表 → 代词路标", "不缺主宾 → 副词/纯路标"),
    triad=("宾语从句 · 主观未预料", "非限定从 · 事实+补评", "比较状从 · 差额对比"),
):
    """Mode A #3: Dedicated C1 Closed-Book 4-Step Synthesis Spine."""
    fig, ax = sp.init_canvas(width_in=11.4, height_in=5.4, xlim=(0, 14.2), ylim=(0, 6.75), dpi=300, title=title)

    sp.draw_badge(ax, 0.55, 5.45, 1, sp.PALETTE["navy"])
    ax.text(0.85, 5.45, "步① 进化归位", color=sp.PALETTE["navy"], fontsize=9.2, fontweight="bold", va="center", fontproperties=sp.FP)
    sp.draw_tag_block(ax, 0.55, 4.35, 1.05, 2.15, 0.78, step1[0], step1[1], tag_color=sp.PALETTE["navy"], body_fill="#EFF6FF", fontsize=9.2)
    sp.draw_arc_move(ax, (3.85, 4.74), (4.65, 4.74), color=sp.PALETTE["navy"], rad=0.0, lw=2.0)

    sp.draw_badge(ax, 4.85, 5.75, 2, sp.PALETTE["teal"])
    ax.text(5.15, 5.75, "步② 看主句定槽位", color=sp.PALETTE["teal"], fontsize=9.2, fontweight="bold", va="center", fontproperties=sp.FP)
    cols = [sp.PALETTE["teal"], sp.PALETTE["amber"], sp.PALETTE["purple"]]
    fills = [sp.PALETTE["teal_fill"], sp.PALETTE["amber_fill"], sp.PALETTE["purple_fill"]]
    for idx, ((st_t, st_s), col, fl) in enumerate(zip(slots, cols, fills)):
        sp.draw_slot_cutout(ax, 4.78, 4.92 - idx * 0.72, 3.65, 0.58, st_t, st_s, color=col, fill=fl)
    sp.draw_arc_move(ax, (8.55, 4.50), (9.35, 4.50), color=sp.PALETTE["coral"], rad=0.0, lw=2.0)

    sp.draw_badge(ax, 9.55, 5.75, 3, sp.PALETTE["coral"])
    ax.text(9.85, 5.75, "步③ 看从句定连词", color=sp.PALETTE["coral"], fontsize=9.2, fontweight="bold", va="center", fontproperties=sp.FP)
    sp.draw_pill(ax, 9.48, 4.78, 4.15, 0.72, fork[0], fill=sp.PALETTE["red_fill"], edge=sp.PALETTE["coral"], text_color=sp.PALETTE["red"], fontsize=8.8)
    sp.draw_pill(ax, 9.48, 3.78, 4.15, 0.72, fork[1], fill=sp.PALETTE["teal_fill"], edge=sp.PALETTE["teal"], text_color=sp.PALETTE["teal"], fontsize=8.8)

    sp.draw_arc_move(ax, (7.10, 3.35), (7.10, 2.45), label="步④ 闭环互换", color=sp.PALETTE["navy"], rad=0.0, lw=2.0, label_offset=(1.15, 0.0), fontsize=8.2)
    sp.draw_badge(ax, 0.55, 2.15, 4, sp.PALETTE["navy"])
    ax.text(0.88, 2.15, "步④ 同义情景按焦点自由切换", color=sp.PALETTE["navy"], fontsize=9.4, fontweight="bold", va="center", fontproperties=sp.FP)
    for idx, (txt, col, fl) in enumerate(zip(triad, cols, fills)):
        sp.draw_pill(ax, 0.55 + idx * 4.52, 0.75, 4.05, 1.02, txt, fill=fl, edge=col, text_color=sp.PALETTE["navy"], fontsize=8.8)
    ax.annotate("", xy=(5.04, 1.26), xytext=(4.64, 1.26), arrowprops=dict(arrowstyle="<->", color=sp.PALETTE["navy"], lw=1.8))
    ax.annotate("", xy=(9.56, 1.26), xytext=(9.17, 1.26), arrowprops=dict(arrowstyle="<->", color=sp.PALETTE["navy"], lw=1.8))

    sp.save_canvas(fig, out_path)
