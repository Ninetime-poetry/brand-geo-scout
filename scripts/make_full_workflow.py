import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
import textwrap

MAIN   = '#37474F'
ACCENT = '#C44536'
MID    = '#78909C'
DIM    = '#B0BEC5'
BG     = '#F7F8F9'
WHITE  = '#FFFFFF'

FIG_W, FIG_H = 18.0, 13.0
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, FIG_W)
ax.set_ylim(0, FIG_H)
ax.axis('off')
fig.patch.set_facecolor(BG)

def rbox(x, y, w, h, fc=WHITE, ec='none', lw=0.8, r=0.12, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=f'round,pad={r}',
                                facecolor=fc, edgecolor=ec,
                                linewidth=lw, zorder=z))

def txt(x, y, s, sz=9, c=MAIN, bold=False, italic=False,
        ha='left', va='top', z=4):
    ax.text(x, y, s, fontsize=sz, color=c,
            fontweight='bold' if bold else 'normal',
            fontstyle='italic' if italic else 'normal',
            ha=ha, va=va, fontfamily='DejaVu Sans', zorder=z,
            linespacing=1.4)

def harrow(x1, x2, y, lbl=''):
    ax.annotate('', xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle='->', color=DIM, lw=1.8,
                               mutation_scale=16), zorder=5)
    if lbl:
        txt((x1 + x2) / 2, y + 0.16, lbl, sz=7, c=MID,
            ha='center', va='bottom', z=6)

def num_circle(cx, cy, n):
    ax.add_patch(Circle((cx, cy), 0.22,
                        facecolor=MAIN, edgecolor='none', zorder=5))
    ax.text(cx, cy, str(n), fontsize=9, color=WHITE, fontweight='bold',
            ha='center', va='center', fontfamily='DejaVu Sans', zorder=6)

# ── column geometry ────────────────────────────────────────────────────────────
C1X, C1W = 0.35, 5.50
C2X, C2W = 6.85, 4.80
C3X, C3W = 12.65, 5.00

COL_TOP = 11.45
COL_BOT = 0.62

# column white boxes
for cx, cw in [(C1X, C1W), (C2X, C2W), (C3X, C3W)]:
    rbox(cx, COL_BOT, cw, COL_TOP - COL_BOT,
         fc=WHITE, ec='#C8CDD2', lw=0.9, r=0.20, z=1)

# ── inter-column arrows ────────────────────────────────────────────────────────
AY = COL_TOP - 0.38
harrow(C1X + C1W + 0.10, C2X - 0.10, AY, 'each mechanism')
harrow(C2X + C2W + 0.10, C3X - 0.10, AY, 'one deliverable form')

# ── page header ───────────────────────────────────────────────────────────────
txt(FIG_W / 2, 12.78,
    'Closed Loop GEO Agentic Workflow',
    sz=22, c=MAIN, bold=True, ha='center', va='top', z=6)
txt(FIG_W / 2, 12.16,
    'An agentic system that audits brand visibility, surfaces brand-level suppression mechanisms,\n'
    'and produces mechanism-specific intervention deliverables in a single closed loop.',
    sz=9.5, c=MID, ha='center', va='top', z=6)

# ── page footer ───────────────────────────────────────────────────────────────
ax.plot([0.35, FIG_W - 0.35], [0.54, 0.54], color=DIM, lw=0.5, zorder=2)
txt(FIG_W / 2, 0.44,
    'Gemini grounded retrieval  ·  n=53 prompts  ·  '
    'Made In (non-toxic cookware) as primary case study  ·  May 2026',
    sz=7.5, c=DIM, ha='center', va='top')

# ── stage badge + title + subtitle ────────────────────────────────────────────
def col_header(cx, cw, stage_tag, title, subtitle, wrap_n=52):
    px = cx + 0.28
    bw = 1.16
    rbox(px, COL_TOP - 0.52, bw, 0.28, fc=MAIN, r=0.07, z=4)
    txt(px + bw / 2, COL_TOP - 0.38, stage_tag,
        sz=7.5, c=WHITE, bold=True, ha='center', va='center', z=5)
    txt(px, COL_TOP - 0.84, title, sz=14, c=MAIN, bold=True, va='top', z=4)
    sub_y = COL_TOP - 1.45
    lines = textwrap.wrap(subtitle, wrap_n)
    txt(px, sub_y, '\n'.join(lines), sz=8.5, c=MID, va='top', z=4)
    return sub_y - len(lines) * 0.290

# ════════════════════════════════════════════════════════════════════════════════
# STAGE 1
# ════════════════════════════════════════════════════════════════════════════════
body1 = col_header(C1X, C1W, 'STAGE 1', 'Deep Audit',
    '53 grounded Gemini queries grouped into 11 query dimensions', wrap_n=50)

txt(C1X + 0.28, body1 - 0.28,
    'Made In visibility rate by query cluster',
    sz=8.5, c=MAIN, bold=True, va='top', z=4)

CLUSTERS = [
    ('trust framing',     75, False),
    ('material specific', 60, False),
    ('generic category',  60, False),
    ('use case: cooking', 60, False),
    ('other attribute',   25, False),
    ('PFAS label',        14, False),
    ('teflon framing',     0, True),
    ('use case: family',   0, True),
    ('use case: diet',     0, True),
    ('value framing',      0, True),
    ('discovery',          0, True),
]

CHART_TOP = body1 - 0.72
CHART_BOT = COL_BOT + 0.40
N         = len(CLUSTERS)
slot      = (CHART_TOP - CHART_BOT) / N
BAR_H     = slot * 0.64
LBL_X     = C1X + 1.98
BAR_L     = LBL_X + 0.14
BAR_R     = C1X + C1W - 0.30
BAR_MAXW  = BAR_R - BAR_L

# dashed separator between present and absent clusters
SEP_Y = CHART_TOP - 6 * slot
ax.plot([C1X + 0.18, C1X + C1W - 0.18], [SEP_Y, SEP_Y],
        color='#CBD0D5', lw=0.8, ls='--', zorder=3)

cy = CHART_TOP
for name, pct, absent in CLUSTERS:
    bot = cy - BAR_H
    ctr = cy - BAR_H / 2
    lc  = ACCENT if absent else MAIN
    txt(LBL_X, ctr, name, sz=7.8, c=lc, ha='right', va='center', z=4)
    rbox(BAR_L, bot, BAR_MAXW, BAR_H, fc='#E8EAEC', r=0.04, z=2)
    if pct > 0:
        rbox(BAR_L, bot, (pct / 100) * BAR_MAXW, BAR_H, fc=MAIN, r=0.04, z=3)
        txt(BAR_L + (pct / 100) * BAR_MAXW + 0.08, ctr,
            f'{pct}%', sz=7.8, c=MAIN, va='center', z=4)
    else:
        txt(BAR_L + 0.08, ctr, '0%  absent',
            sz=7.8, c=ACCENT, bold=True, va='center', z=4)
    cy -= slot

# ════════════════════════════════════════════════════════════════════════════════
# STAGE 2
# ════════════════════════════════════════════════════════════════════════════════
body2 = col_header(C2X, C2W, 'STAGE 2', 'Mechanism Discovery',
    'Two structurally distinct suppression mechanisms emerged from the audit data. Not predefined.',
    wrap_n=46)

def mcard(cx, cw, y_top, num, title, evidences, note_text, note_wrap=46):
    PAD     = 0.22
    iw      = cw - 2 * PAD
    xi      = cx + PAD
    note_ls = textwrap.wrap(note_text, note_wrap)
    ev_h    = len(evidences) * 0.285
    note_h  = len(note_ls) * 0.267
    card_h  = 0.26 + 0.38 + ev_h + 0.12 + 0.16 + note_h + 0.24
    y_bot   = y_top - card_h
    rbox(xi, y_bot, iw, card_h, fc='#F3F5F6', ec='#CBD0D5', lw=0.8, r=0.13, z=2)
    num_circle(xi + 0.26, y_top - 0.29, num)
    txt(xi + 0.58, y_top - 0.19, title, sz=9.5, c=MAIN, bold=True, va='top', z=4)
    ey = y_top - 0.56
    for ev in evidences:
        txt(xi + 0.16, ey, ev, sz=8.5, c=ACCENT, bold=True, va='top', z=4)
        ey -= 0.285
    ax.plot([xi + 0.12, xi + iw - 0.12], [ey - 0.06, ey - 0.06],
            color=DIM, lw=0.55, zorder=3)
    ey -= 0.24
    txt(xi + 0.14, ey, '\n'.join(note_ls), sz=7.8, c=MID, va='top', z=4)
    return y_bot - 0.22

y2 = body2 - 0.30
y2 = mcard(C2X, C2W, y2, 1,
    'Mixed-portfolio entity-level exclusion',
    ['"PFAS label: 14%"', '"Teflon framing: 0%"', 'vs Trust framing: 75%'],
    'Made In sells four PFAS-free lines and one PTFE-based line (ProCoat). '
    'Mixed portfolio triggers LLM eligibility exclusion on chemical-label '
    'queries and propagates as caveats in third-party editorial sources.')

mcard(C2X, C2W, y2, 2,
    'Source pool segmentation by user identity',
    ['"Cooking use case: 60%"', 'vs Family use case: 0%'],
    'Different query identities (cooking-performance vs family/dietary) pull '
    'from completely different editorial source pools. Made In has presence '
    'in one pool, none in the other.')

# ════════════════════════════════════════════════════════════════════════════════
# STAGE 3
# ════════════════════════════════════════════════════════════════════════════════
body3 = col_header(C3X, C3W, 'STAGE 3', 'Intervention Design',
    'Each mechanism receives a structurally different deliverable form. '
    'Not the same content piece in two flavors.',
    wrap_n=48)

def dcard(cx, cw, y_top, num, title, desc, footer, wrap_n=46):
    PAD      = 0.22
    iw       = cw - 2 * PAD
    xi       = cx + PAD
    desc_ls  = textwrap.wrap(desc, wrap_n)
    foot_ls  = textwrap.wrap(footer, wrap_n)
    desc_h   = len(desc_ls) * 0.260
    foot_h   = len(foot_ls) * 0.260
    card_h   = 0.26 + 0.38 + desc_h + 0.10 + 0.16 + foot_h + 0.24
    y_bot    = y_top - card_h
    rbox(xi, y_bot, iw, card_h, fc='#F3F5F6', ec='#CBD0D5', lw=0.8, r=0.13, z=2)
    num_circle(xi + 0.26, y_top - 0.29, num)
    txt(xi + 0.58, y_top - 0.19, title, sz=9.5, c=MAIN, bold=True, va='top', z=4)
    dy = y_top - 0.56
    txt(xi + 0.14, dy, '\n'.join(desc_ls), sz=8, c=MID, va='top', z=4)
    fy = dy - desc_h - 0.10
    ax.plot([xi + 0.12, xi + iw - 0.12], [fy - 0.04, fy - 0.04],
            color=DIM, lw=0.55, zorder=3)
    fy -= 0.22
    txt(xi + 0.14, fy, '\n'.join(foot_ls), sz=8, c=ACCENT, bold=True, va='top', z=4)
    return y_bot - 0.22

y3 = body3 - 0.30
y3 = dcard(C3X, C3W, y3, 1,
    'Sub-entity architecture',
    'Define “Made In PFAS-Free Lines” as a named, bounded, '
    'LLM-retrievable entity that explicitly excludes the PTFE-based ProCoat '
    'line. Includes canonical citable text (3 lengths), website implementation '
    'spec, and third-party use protocol.',
    '→ Targets: PFAS label + teflon framing clusters + '
    '13-query source-cited anomaly')

dcard(C3X, C3W, y3, 2,
    'Source-targeting brief',
    'Map the 13 specific health-advocacy and parenting domains that own the '
    'absent query pools. Three pitch strategies by source type, plus one fully '
    'written ready-to-submit brand entry adaptable to other sources.',
    '→ Targets: use case family + use case diet + '
    'value framing + discovery clusters')

plt.savefig('visuals/workflow_overview_full.png', dpi=100,
            bbox_inches='tight', facecolor=BG)
plt.close()
print('Saved: visuals/workflow_overview_full.png')
