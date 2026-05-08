"""
Closed Loop GEO Agent — Workflow Overview Diagram
1800 x 1200 px editorial style
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os

# ── Canvas ────────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(18, 12), dpi=100, facecolor='white')
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 18)
ax.set_ylim(12, 0)   # inverted: 0=top, 12=bottom
ax.axis('off')
ax.set_facecolor('white')

# ── Palette ───────────────────────────────────────────────────────────────────
MAIN    = '#37474F'
ACCENT  = '#C44536'
LGRAY   = '#E0E0E0'
MGRAY   = '#888888'
BGBOX   = '#F7F8F9'
DARK    = '#1A1A1A'
MID     = '#444444'
LITE    = '#999999'
NOVEL   = '#FFF8E7'   # warm cream tint for novel-observation highlight
NOVELBORDER = '#F0C060'

# ─────────────────────────────────────────────────────────────────────────────
# TITLE AREA  (must-fix #1: title changed)
# ─────────────────────────────────────────────────────────────────────────────
ax.text(9, 0.60, 'Closed Loop GEO Agent',
        ha='center', va='center', fontsize=30, fontweight='bold',
        color=DARK, fontfamily='DejaVu Sans')

ax.text(9, 1.10,
        'An agentic system that discovers brand-level suppression mechanisms'
        ' and produces layered transformation interventions',
        ha='center', va='center', fontsize=11, color=MID,
        fontfamily='DejaVu Sans')

ax.plot([0.5, 17.5], [1.52, 1.52], color=LGRAY, linewidth=1)

# ─────────────────────────────────────────────────────────────────────────────
# STAGE LAYOUT
# ─────────────────────────────────────────────────────────────────────────────
BOX_TOP = 1.70
BOX_BTM = 10.80
BOX_H   = BOX_BTM - BOX_TOP   # 9.10

S = [
    (0.40, 5.40),   # Stage 1
    (6.30, 5.40),   # Stage 2
    (12.20, 5.40),  # Stage 3
]

for (sx, sw) in S:
    rect = FancyBboxPatch((sx, BOX_TOP), sw, BOX_H,
                          boxstyle='round,pad=0.12',
                          edgecolor=LGRAY, facecolor=BGBOX, linewidth=1.0, zorder=1)
    ax.add_patch(rect)

# Arrows
ARROW_Y = BOX_TOP + BOX_H / 2
for i in range(2):
    x1 = S[i][0] + S[i][1] + 0.06
    x2 = S[i+1][0] - 0.06
    ax.annotate('', xy=(x2, ARROW_Y), xytext=(x1, ARROW_Y),
                arrowprops=dict(arrowstyle='->', color=MAIN, lw=2.0,
                                mutation_scale=18),
                zorder=5)

# ─────────────────────────────────────────────────────────────────────────────
# STAGE HEADERS
# must-fix #2: "53" everywhere; #3: no em dash in method text
# should-fix #6: method text updated
# ─────────────────────────────────────────────────────────────────────────────
HEADER_TITLES = ['Deep Audit', 'Mechanism Discovery', 'Intervention Design']
STAGE_LABELS  = ['STAGE  1', 'STAGE  2', 'STAGE  3']
METHOD_TEXTS  = [
    '53 grounded Gemini queries across real shopper angles,\ngrouped into 11 query dimensions',
    'Three structurally distinct suppression mechanisms emerged.\nNot predefined. Surfaced from cluster data.',
    'Each mechanism receives a different deliverable form.\nNot the same content piece in three flavors.',
]

for i, (sx, sw) in enumerate(S):
    cx = sx + sw / 2

    pill = FancyBboxPatch((cx - 0.70, BOX_TOP + 0.18), 1.40, 0.38,
                          boxstyle='round,pad=0.05',
                          edgecolor='none', facecolor=MAIN, linewidth=0, zorder=3)
    ax.add_patch(pill)
    ax.text(cx, BOX_TOP + 0.37, STAGE_LABELS[i],
            ha='center', va='center', fontsize=7.5, color='white',
            fontfamily='DejaVu Sans', fontweight='bold', zorder=4)

    ax.text(cx, BOX_TOP + 0.90, HEADER_TITLES[i],
            ha='center', va='center', fontsize=14, fontweight='bold',
            color=DARK, fontfamily='DejaVu Sans', zorder=3)

    ax.plot([sx + 0.25, sx + sw - 0.25],
            [BOX_TOP + 1.18, BOX_TOP + 1.18],
            color=LGRAY, linewidth=0.8, zorder=3)

    ax.text(cx, BOX_TOP + 1.30, METHOD_TEXTS[i],
            ha='center', va='top', fontsize=8.5, color='#555555',
            fontfamily='DejaVu Sans', linespacing=1.55,
            multialignment='center', zorder=3)

    ax.plot([sx + 0.25, sx + sw - 0.25],
            [BOX_TOP + 2.28, BOX_TOP + 2.28],
            color=LGRAY, linewidth=0.8, zorder=3)

# ─────────────────────────────────────────────────────────────────────────────
# STAGE 1  — Cluster bar chart
# must-fix #3: "0% (absent)" instead of em-dash; #4: label font +2pt -> 9.8
# ─────────────────────────────────────────────────────────────────────────────
clusters = [
    ('trust framing',       75, False),
    ('material specific',   60, False),
    ('generic category',    60, False),
    ('use case: cooking',   60, False),
    ('other attribute',     25, False),
    ('PFAS label',          14, False),
    ('teflon framing',       0, True),
    ('use case: family',     0, True),
    ('use case: diet',       0, True),
    ('value framing',        0, True),
    ('discovery',            0, True),
]

sx0, sw0 = S[0]
CHART_TOP   = BOX_TOP + 2.42
CHART_BTM   = BOX_BTM - 0.45
CHART_H     = CHART_BTM - CHART_TOP
N           = len(clusters)
ROW_H       = CHART_H / N
BAR_H       = ROW_H * 0.55
LABEL_RIGHT = sx0 + 2.00                  # wider label column for bigger font
BAR_LEFT    = LABEL_RIGHT + 0.08
BAR_MAX_W   = sw0 - 2.00 - 0.55

for i, (name, rate, is_zero) in enumerate(clusters):
    ry    = CHART_TOP + i * ROW_H
    bar_y = ry + (ROW_H - BAR_H) / 2

    # Label  (must-fix #4: fontsize 9.8)
    ax.text(LABEL_RIGHT - 0.05, ry + ROW_H / 2, name,
            ha='right', va='center', fontsize=9.8, color='#555555',
            fontfamily='DejaVu Sans', zorder=3)

    if rate > 0:
        bw        = BAR_MAX_W * rate / 100
        alpha_val = 0.35 + 0.65 * (rate / 100)
        rect = mpatches.Rectangle(
            (BAR_LEFT, bar_y), bw, BAR_H,
            facecolor=MAIN, alpha=alpha_val, edgecolor='none', zorder=3)
        ax.add_patch(rect)
        ax.text(BAR_LEFT + bw + 0.08, ry + ROW_H / 2,
                f'{rate}%', ha='left', va='center',
                fontsize=8.5, color=DARK, fontfamily='DejaVu Sans', zorder=3)
    else:
        # must-fix #3: no em-dash -> "(absent)"
        rect = mpatches.Rectangle(
            (BAR_LEFT, bar_y), 0.09, BAR_H,
            facecolor=ACCENT, alpha=0.85, edgecolor='none', zorder=3)
        ax.add_patch(rect)
        ax.text(BAR_LEFT + 0.16, ry + ROW_H / 2,
                '0%  (absent)', ha='left', va='center',
                fontsize=8.5, color=ACCENT, fontweight='bold',
                fontfamily='DejaVu Sans', zorder=3)

# ─────────────────────────────────────────────────────────────────────────────
# STAGE 2  — Mechanism mini-table
# should-fix #5: Mechanism 3 highlight with novel-observation tint
# should-fix #7: uniform row backgrounds (none), special treatment for row 2
# ─────────────────────────────────────────────────────────────────────────────
mechs = [
    ('Chemical-label\nexclusion',   'PFAS label: 14%\nvs Trust framing: 75%'),
    ('Pool-identity\nmismatch',     'Cooking 60%\nvs Family 0%'),
    ('Source cited,\nbrand absent', '11 queries: own site indexed\nbut brand never cited'),
]

sx1, sw1 = S[1]
TBL_TOP   = BOX_TOP + 2.48
TBL_BTM   = BOX_BTM - 0.55
TBL_H     = TBL_BTM - TBL_TOP
ROW_TBL   = TBL_H / len(mechs)

COL1_L = sx1 + 0.35
COL2_L = sx1 + sw1 * 0.54

# Column headers
ax.text(COL1_L, TBL_TOP - 0.05, 'MECHANISM',
        ha='left', va='bottom', fontsize=7.5, color=MGRAY,
        fontfamily='DejaVu Sans', fontweight='bold')
ax.text(COL2_L, TBL_TOP - 0.05, 'EVIDENCE',
        ha='left', va='bottom', fontsize=7.5, color=MGRAY,
        fontfamily='DejaVu Sans', fontweight='bold')
ax.plot([COL1_L - 0.05, sx1 + sw1 - 0.35],
        [TBL_TOP + 0.02, TBL_TOP + 0.02],
        color=LGRAY, linewidth=0.7, zorder=3)

for i, (mname, evid) in enumerate(mechs):
    ry = TBL_TOP + 0.12 + i * ROW_TBL
    cy = ry + ROW_TBL / 2

    if i == 2:
        # should-fix #5: novel observation — warm cream highlight
        bg = mpatches.Rectangle(
            (COL1_L - 0.12, ry + 0.06),
            sw1 - 0.48, ROW_TBL - 0.10,
            facecolor=NOVEL, edgecolor=NOVELBORDER,
            linewidth=0.8, alpha=0.9, zorder=2)
        ax.add_patch(bg)
        # "novel" badge
        novel_pill = FancyBboxPatch(
            (sx1 + sw1 - 1.55, ry + 0.22), 1.22, 0.36,
            boxstyle='round,pad=0.04',
            edgecolor=NOVELBORDER, facecolor=NOVEL, linewidth=1.0, zorder=5)
        ax.add_patch(novel_pill)
        ax.text(sx1 + sw1 - 0.94, ry + 0.40, 'novel finding',
                ha='center', va='center', fontsize=7.0,
                color='#8B6914', fontfamily='DejaVu Sans',
                fontweight='bold', zorder=6)

    # Number badge
    badge_color = '#8B6914' if i == 2 else MAIN
    circ = plt.Circle((COL1_L + 0.18, cy), 0.20, color=badge_color, zorder=4)
    ax.add_patch(circ)
    ax.text(COL1_L + 0.18, cy, str(i + 1),
            ha='center', va='center', fontsize=8, color='white',
            fontfamily='DejaVu Sans', fontweight='bold', zorder=5)

    # Mechanism name
    ax.text(COL1_L + 0.46, cy, mname,
            ha='left', va='center', fontsize=9.0, color=DARK,
            fontfamily='DejaVu Sans', fontweight='bold',
            linespacing=1.5, zorder=4)

    # Evidence
    ax.text(COL2_L, cy, evid,
            ha='left', va='center', fontsize=8.8, color=ACCENT,
            fontfamily='DejaVu Sans', fontweight='bold',
            linespacing=1.5, zorder=4)

    if i < len(mechs) - 1:
        ax.plot([COL1_L - 0.05, sx1 + sw1 - 0.35],
                [ry + ROW_TBL, ry + ROW_TBL],
                color=LGRAY, linewidth=0.5, zorder=3)

# ─────────────────────────────────────────────────────────────────────────────
# STAGE 3  — Intervention deliverable list
# nice-to-have #8: impact line non-italic, bold
# ─────────────────────────────────────────────────────────────────────────────
interventions = [
    (
        'Sub-entity architecture',
        'Define "Made In PFAS-Free Lines" as a named,\nbounded, LLM-retrievable entity separate from\nthe PTFE-based ProCoat line.',
        'Targets: PFAS label + teflon framing clusters',
    ),
    (
        'Source-targeting brief',
        'Map 3rd-party editorial sources\n(wellnessmama, bcpp.org, nutritiontwins)\nthat own absent query pools. Pitch entry included.',
        'Targets: use case family + use case diet clusters',
    ),
    (
        'Register-shift rewrites',
        'Before/after rewrites for 3 key site pages.\nShift from informational register (educational)\nto positioning register (brand as answer).',
        'Targets: source-cited-but-brand-absent anomaly',
    ),
]

sx2, sw2 = S[2]
DEL_TOP  = BOX_TOP + 2.42
DEL_BTM  = BOX_BTM - 0.45
DEL_H    = DEL_BTM - DEL_TOP
ROW_DEL  = DEL_H / len(interventions)

for i, (title, desc, impact) in enumerate(interventions):
    ry = DEL_TOP + i * ROW_DEL

    # Left accent bar
    accent = mpatches.Rectangle(
        (sx2 + 0.35, ry + 0.22), 0.06, ROW_DEL - 0.44,
        facecolor=MAIN, edgecolor='none', alpha=0.35, zorder=3)
    ax.add_patch(accent)

    # Number badge
    circ = plt.Circle((sx2 + 0.62, ry + 0.58), 0.20,
                       color=MAIN, zorder=4)
    ax.add_patch(circ)
    ax.text(sx2 + 0.62, ry + 0.58, str(i + 1),
            ha='center', va='center', fontsize=8, color='white',
            fontfamily='DejaVu Sans', fontweight='bold', zorder=5)

    TEXT_X = sx2 + 0.90

    # Title
    ax.text(TEXT_X, ry + 0.30, title,
            ha='left', va='top', fontsize=9.5, color=DARK,
            fontfamily='DejaVu Sans', fontweight='bold', zorder=3)

    # Description
    ax.text(TEXT_X, ry + 0.80, desc,
            ha='left', va='top', fontsize=8.5, color='#555555',
            fontfamily='DejaVu Sans', linespacing=1.45, zorder=3)

    # Impact line  (nice-to-have #8: bold, not italic)
    ax.text(TEXT_X, ry + ROW_DEL - 0.50, f'→  {impact}',
            ha='left', va='top', fontsize=8.0, color=ACCENT,
            fontfamily='DejaVu Sans', fontweight='bold', zorder=3)

    if i < len(interventions) - 1:
        ax.plot([sx2 + 0.35, sx2 + sw2 - 0.35],
                [ry + ROW_DEL - 0.10, ry + ROW_DEL - 0.10],
                color=LGRAY, linewidth=0.6, zorder=3)

# ── Arrow label: S2 -> S3  (nice-to-have #9: +2pt -> fontsize 9)
# ─────────────────────────────────────────────────────────────────────────────
x_arrow_mid = (S[1][0] + S[1][1] + S[2][0]) / 2
ax.text(x_arrow_mid, ARROW_Y - 0.42, 'each mechanism',
        ha='center', va='center', fontsize=9, color=MGRAY,
        fontfamily='DejaVu Sans', style='italic')
ax.text(x_arrow_mid, ARROW_Y + 0.42, 'one deliverable form',
        ha='center', va='center', fontsize=9, color=MGRAY,
        fontfamily='DejaVu Sans', style='italic')

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# must-fix #4: footer +1pt -> fontsize 9
# nice-to-have #10: two lines
# ─────────────────────────────────────────────────────────────────────────────
ax.plot([0.5, 17.5], [BOX_BTM + 0.22, BOX_BTM + 0.22],
        color=LGRAY, linewidth=0.8)
ax.text(9, BOX_BTM + 0.56,
        'Gemini grounded retrieval  ·  May 2026',
        ha='center', va='center', fontsize=9, color=LITE,
        fontfamily='DejaVu Sans')
ax.text(9, BOX_BTM + 0.88,
        'n=53 prompts  ·  Made In (non-toxic cookware) as primary case study',
        ha='center', va='center', fontsize=9, color=LITE,
        fontfamily='DejaVu Sans')

# ─────────────────────────────────────────────────────────────────────────────
# SAVE
# ─────────────────────────────────────────────────────────────────────────────
out = os.path.join('phase3', 'made_in', 'workflow_overview.png')
plt.savefig(out, dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
plt.close()
print(f'Saved: {out}')
