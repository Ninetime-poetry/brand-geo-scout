import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import matplotlib.path as mpath
from matplotlib.patches import PathPatch

MAIN   = '#37474F'
ACCENT = '#C44536'
LIGHT  = '#ECEFF1'
MID    = '#78909C'
DIM    = '#B0BEC5'
BG     = '#F8F9FA'
WHITE  = '#FFFFFF'

FIG_W, FIG_H = 16.0, 5.0
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
ax.set_xlim(0, FIG_W)
ax.set_ylim(0, FIG_H)
ax.axis('off')
fig.patch.set_facecolor(BG)

BOX_H = 1.55
BOX_Y = 1.85

# (cx, width, facecolor, tag_above, line1, line2_or_None, tagline_below)
nodes = [
    (1.50, 2.00, LIGHT,  '',         'BRAND',               'INPUT',                ''),
    (4.75, 2.30, MAIN,   'STAGE 1',  'Deep Audit',          None,                   '53 queries · 11 clusters'),
    (8.00, 2.30, MAIN,   'STAGE 2',  'Mechanism',           'Discovery',            '2 verified mechanisms'),
    (11.25,2.30, MAIN,   'STAGE 3',  'Intervention',        'Design',               '2 deliverable forms'),
    (14.60,1.90, ACCENT, '',         'Mechanism-Specific',  'Deliverables',         ''),
]

for i, (cx, bw, color, tag, l1, l2, tl) in enumerate(nodes):
    x0 = cx - bw / 2
    tc = WHITE if color in [MAIN, ACCENT] else MAIN

    box = FancyBboxPatch((x0, BOX_Y), bw, BOX_H,
                          boxstyle='round,pad=0.12',
                          facecolor=color, edgecolor='none', zorder=2)
    ax.add_patch(box)

    if tag:
        ax.text(cx, BOX_Y + BOX_H + 0.15, tag,
                ha='center', va='bottom', fontsize=8, color=DIM,
                fontweight='bold', fontfamily='DejaVu Sans', zorder=3)

    if l2:
        ax.text(cx, BOX_Y + BOX_H * 0.57, l1,
                ha='center', va='bottom', fontsize=10.5,
                color=tc, fontweight='bold', fontfamily='DejaVu Sans', zorder=3)
        ax.text(cx, BOX_Y + BOX_H * 0.36, l2,
                ha='center', va='top', fontsize=10.5,
                color=tc, fontweight='bold', fontfamily='DejaVu Sans', zorder=3)
    else:
        ax.text(cx, BOX_Y + BOX_H * 0.50, l1,
                ha='center', va='center', fontsize=10.5,
                color=tc, fontweight='bold', fontfamily='DejaVu Sans', zorder=3)

    if tl:
        ax.text(cx, BOX_Y - 0.18, tl,
                ha='center', va='top', fontsize=7.5,
                color=DIM, fontstyle='italic', fontfamily='DejaVu Sans', zorder=3)

# forward arrows
AY = BOX_Y + BOX_H / 2
for i in range(len(nodes) - 1):
    cx1, bw1 = nodes[i][0], nodes[i][1]
    cx2, bw2 = nodes[i + 1][0], nodes[i + 1][1]
    x1 = cx1 + bw1 / 2 + 0.06
    x2 = cx2 - bw2 / 2 - 0.06
    ax.annotate('', xy=(x2, AY), xytext=(x1, AY),
                arrowprops=dict(arrowstyle='->', color=DIM, lw=1.4,
                               mutation_scale=16), zorder=2)

# closed loop arc (dashed, below nodes)
y_loop = BOX_Y - 0.72
x_out  = nodes[-1][0]
x_in   = nodes[0][0]

verts = [(x_out, BOX_Y), (x_out, y_loop), (x_in, y_loop), (x_in, BOX_Y)]
codes = [mpath.Path.MOVETO, mpath.Path.LINETO,
         mpath.Path.LINETO,  mpath.Path.LINETO]
ax.add_patch(PathPatch(mpath.Path(verts, codes),
                        facecolor='none', edgecolor=DIM,
                        linewidth=1.1, linestyle='--', zorder=1))

ax.annotate('', xy=(x_in, BOX_Y + 0.02), xytext=(x_in, y_loop + 0.18),
            arrowprops=dict(arrowstyle='->', color=DIM, lw=1.1,
                           mutation_scale=13), zorder=2)

ax.text((x_out + x_in) / 2, y_loop - 0.11,
        'iterate: new brand  ·  expanded query set  ·  additional clusters',
        ha='center', va='top', fontsize=7.5, color=DIM,
        fontstyle='italic', fontfamily='DejaVu Sans')

# title
ax.text(FIG_W / 2, 4.88,
        'Brand GEO Suppression Diagnostic  ·  Closed-Loop Workflow',
        ha='center', va='top', fontsize=13, color=MAIN,
        fontweight='bold', fontfamily='DejaVu Sans')

plt.savefig('visuals/workflow_overview_simple.png', dpi=100,
            bbox_inches='tight', facecolor=BG)
plt.close()
print('Saved: visuals/workflow_overview_simple.png')
