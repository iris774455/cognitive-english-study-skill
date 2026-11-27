#!/usr/bin/env python3
"""
Embodied Geometric Schema Primitives Library (`cognitive-english-study` v3)
Low-freedom deterministic drawing engine enforcing the open pure-white canvas aesthetic:
  - NO grey box-in-box dashboard clutter
  - Real spatial action geometry: L-shaped camera zoom brackets, dashed slot cutouts,
    left road-sign tag blocks, curved inversion/end-weight arcs, U-shaped containers,
    continuous polarity scales, and outside-ring idiom dividers.
  - Built-in Noto Sans CJK SC font registration + `parse_math=False` ($-sign safe).
"""
import os
import subprocess
import tempfile
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "matplotlib_cache"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, fontManager
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle
import numpy as np

# ── Controlled Semantic Palette ──
PALETTE = {
    "navy": "#1E3A5F",
    "blue": "#1D4ED8",
    "blue_fill": "#EFF6FF",
    "teal": "#0F766E",
    "teal_fill": "#ECFDF5",
    "amber": "#B45309",
    "amber_fill": "#FFFBEB",
    "coral": "#C8553D",
    "red": "#B91C1C",
    "red_fill": "#FEF2F2",
    "purple": "#6D28D9",
    "purple_fill": "#FAF5FF",
    "slate": "#475569",
    "grey_line": "#94A3B8",
    "grey_fill": "#F8FAFC",
    "text": "#111827",
    "muted": "#64748B",
}


def _init_cjk_font() -> FontProperties:
    plt.rcParams["text.parse_math"] = False
    plt.rcParams["axes.unicode_minus"] = False
    cjk_families = [
        "Noto Sans CJK SC",
        "Noto Sans SC",
        "Microsoft YaHei",
        "SimHei",
        "PingFang SC",
        "STHeiti",
        "Segoe UI Symbol",
        "DejaVu Sans",
    ]

    candidates = []
    try:
        font_file = subprocess.check_output(
            ["fc-match", "-f", "%{file}", "Noto Sans CJK SC"], stderr=subprocess.DEVNULL
        ).decode().strip()
        if font_file:
            candidates.append(font_file)
    except Exception:
        pass

    candidates.extend([
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\seguisym.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    ])

    registered_names = []
    for path in candidates:
        if path and os.path.exists(path):
            try:
                fontManager.addfont(path)
                name = FontProperties(fname=path).get_name()
                if name and name not in registered_names:
                    registered_names.append(name)
            except Exception:
                continue

    installed = {f.name for f in fontManager.ttflist}
    ordered_families = []
    for fam in registered_names + [f for f in cjk_families if f in installed]:
        if fam not in ordered_families:
            ordered_families.append(fam)
    if "DejaVu Sans" not in ordered_families:
        ordered_families.append("DejaVu Sans")
    plt.rcParams["font.sans-serif"] = ordered_families
    # Return family-list FontProperties so Matplotlib falls back per glyph (e.g. CJK -> Segoe UI Symbol / DejaVu Sans)
    return FontProperties(family=ordered_families)


FP = _init_cjk_font()


def init_canvas(width_in=11.0, height_in=5.4, xlim=(0, 14), ylim=(0, 6.8), dpi=300, title="", subtitle=""):
    """Create a clean, open pure-white canvas with optional centered header text (no heavy dark banner box)."""
    fig, ax = plt.subplots(figsize=(width_in, height_in), dpi=dpi)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)

    if title:
        mid_x = (xlim[0] + xlim[1]) / 2.0
        top_y = ylim[1] - 0.30
        ax.text(mid_x, top_y, title, color=PALETTE["navy"], fontsize=13.5, fontweight="bold",
                ha="center", va="center", fontproperties=FP)
        if subtitle:
            ax.text(mid_x, top_y - 0.30, subtitle, color=PALETTE["muted"], fontsize=8.8,
                    ha="center", va="center", fontproperties=FP)
    return fig, ax


def draw_badge(ax, x, y, num, color=None, radius=0.19):
    """Draw a solid numbered anchor circle (①②③...) synchronized with step-by-step explanations."""
    c = color or PALETTE["navy"]
    ax.add_patch(Circle((x, y), radius, facecolor=c, edgecolor="white", linewidth=1.2, zorder=8))
    ax.text(x, y - 0.01, str(num), color="white", fontsize=9.5, fontweight="bold",
            ha="center", va="center", fontproperties=FP, zorder=9)


def draw_zoom_frame(ax, x, y, w, h, label="", corner_len=0.28, color=None):
    """Draw real L-shaped camera viewfinder corner brackets (Perspective / Zoom primitive)."""
    c = color or PALETTE["navy"]
    lw = 2.4
    # Top-left
    ax.plot([x, x + corner_len], [y + h, y + h], color=c, lw=lw, solid_capstyle="round")
    ax.plot([x, x], [y + h - corner_len, y + h], color=c, lw=lw, solid_capstyle="round")
    # Top-right
    ax.plot([x + w - corner_len, x + w], [y + h, y + h], color=c, lw=lw, solid_capstyle="round")
    ax.plot([x + w, x + w], [y + h - corner_len, y + h], color=c, lw=lw, solid_capstyle="round")
    # Bottom-left
    ax.plot([x, x + corner_len], [y, y], color=c, lw=lw, solid_capstyle="round")
    ax.plot([x, x], [y, y + corner_len], color=c, lw=lw, solid_capstyle="round")
    # Bottom-right
    ax.plot([x + w - corner_len, x + w], [y, y], color=c, lw=lw, solid_capstyle="round")
    ax.plot([x + w, x + w], [y, y + corner_len], color=c, lw=lw, solid_capstyle="round")
    if label:
        ax.text(x + w / 2, y + h - 0.18, label, color=c, fontsize=9.2, fontweight="bold",
                ha="center", va="center", fontproperties=FP)


def draw_pill(ax, x, y, w, h, text, subtext="", fill="#EFF6FF", edge="#1D4ED8",
              text_color="#111827", lw=1.6, ls="-", fontsize=9.8, bold=True, radius=0.14):
    """Draw a clean rounded semantic block (clause, core verb, slot, or word token)."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={radius}",
                                facecolor=fill, edgecolor=edge, linewidth=lw, linestyle=ls, zorder=4))
    if subtext:
        ax.text(x + w / 2, y + h * 0.63, text, color=text_color, fontsize=fontsize,
                fontweight="bold" if bold else "normal", ha="center", va="center", fontproperties=FP, zorder=5)
        ax.text(x + w / 2, y + h * 0.28, subtext, color=PALETTE["muted"] if text_color != "white" else "#CBD5E1",
                fontsize=max(fontsize - 2.0, 7.2), ha="center", va="center", fontproperties=FP, zorder=5)
    else:
        ax.text(x + w / 2, y + h / 2, text, color=text_color, fontsize=fontsize,
                fontweight="bold" if bold else "normal", ha="center", va="center", fontproperties=FP, zorder=5)


def draw_tag_block(ax, x, y, tag_w, body_w, h, tag_text, body_text,
                   tag_color="#0F766E", body_fill="#ECFDF5", body_edge=None, fontsize=9.5):
    """Draw a clause brick with a solid colored road-sign tag on the left + connected clause body on the right."""
    be = body_edge or tag_color
    # Body first (slightly overlapping tag right edge for seamless dock look)
    ax.add_patch(FancyBboxPatch((x + tag_w - 0.08, y), body_w + 0.08, h,
                                boxstyle="round,pad=0.02,rounding_size=0.14",
                                facecolor=body_fill, edgecolor=be, linewidth=1.6, zorder=4))
    # Solid tag cap on left
    ax.add_patch(FancyBboxPatch((x, y), tag_w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.14",
                                facecolor=tag_color, edgecolor=tag_color, linewidth=1.6, zorder=5))
    ax.text(x + tag_w / 2, y + h / 2, tag_text, color="white", fontsize=fontsize, fontweight="bold",
            ha="center", va="center", fontproperties=FP, zorder=6)
    ax.text(x + tag_w + body_w / 2, y + h / 2, body_text, color=PALETTE["text"], fontsize=fontsize,
            fontweight="bold", ha="center", va="center", fontproperties=FP, zorder=6)


def draw_slot_cutout(ax, x, y, w, h, title, subtitle="", color="#1D4ED8", fill="#EFF6FF"):
    """Draw a dashed hollow slot cutout inside a main clause backbone."""
    draw_pill(ax, x, y, w, h, title, subtitle, fill=fill, edge=color, text_color=color,
              lw=1.8, ls="--", fontsize=9.2, bold=True, radius=0.14)


def draw_arc_move(ax, start, end, label="", color="#B91C1C", rad=-0.35, ls="-", lw=2.0,
                  label_offset=(0, 0.22), fontsize=8.4):
    """Draw a curved spatial motion / inversion-return / end-weight slide arrow."""
    arrow = FancyArrowPatch(
        start, end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=6.5,head_width=3.8",
        color=color, linewidth=lw, linestyle=ls, zorder=7
    )
    ax.add_patch(arrow)
    if label:
        mx = (start[0] + end[0]) / 2 + label_offset[0]
        my = (start[1] + end[1]) / 2 + label_offset[1]
        ax.text(mx, my, label, color=color, fontsize=fontsize, fontweight="bold",
                ha="center", va="center", fontproperties=FP,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=color, lw=0.8, alpha=0.95),
                zorder=8)


def draw_u_container(ax, x, y, w, h, label="", color="#0F766E", fill="#ECFDF5", lw=2.6):
    """Draw a thick-walled open-top U-shaped container trough (Container primitive)."""
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor="none", zorder=2))
    ax.plot([x, x, x + w, x + w], [y + h, y, y, y + h], color=color, lw=lw, solid_joinstyle="round", zorder=4)
    if label:
        ax.text(x + w / 2, y + h + 0.16, label, color=color, fontsize=8.8, fontweight="bold",
                ha="center", va="bottom", fontproperties=FP, zorder=5)


def draw_polarity_scale(ax, x1, x2, y, sweet_range, threshold_x, points, threshold_label="越界红线"):
    """Draw a continuous polarity/degree scale axis with green sweet band, red threshold, and graded dots."""
    ax.plot([x1, x2], [y, y], color=PALETTE["grey_line"], lw=2.4, zorder=3)
    sx1, sx2 = sweet_range
    ax.add_patch(Rectangle((sx1, y - 0.16), sx2 - sx1, 0.32, facecolor="#DCFCE7", edgecolor="none", zorder=2))
    ax.plot([threshold_x, threshold_x], [y - 0.55, y + 0.55], color=PALETTE["red"], lw=1.8, ls="--", zorder=4)
    ax.text(threshold_x, y + 0.65, threshold_label, color=PALETTE["red"], fontsize=7.8, fontweight="bold",
            ha="center", va="bottom", fontproperties=FP)
    for px, lbl, sub, col, sz, is_hl in points:
        ax.scatter([px], [y], s=[sz], c=[col], edgecolors="white", linewidths=1.2, zorder=6)
        ax.text(px, y - 0.34, lbl, color=col, fontsize=8.4 if is_hl else 7.8,
                fontweight="bold" if is_hl else "normal", ha="center", va="top", fontproperties=FP)
        if sub:
            ax.text(px, y - 0.62, sub, color=PALETTE["muted"], fontsize=7.2,
                    ha="center", va="top", fontproperties=FP)


def save_canvas(fig, out_path):
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(out_path), dpi=fig.dpi, facecolor="#FFFFFF")
    plt.close(fig)
