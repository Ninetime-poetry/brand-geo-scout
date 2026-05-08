import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

MAIN   = '#37474F'
ACCENT = '#C44536'
MGRAY  = '#78909C'
LITE   = '#AAAAAA'
WHITE  = '#FFFFFF'
IN_BG  = '#ECEFF1'

fig = plt.figure(figsize=(16, 5.2), facecolor='white')
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 16)
ax.set_ylim(0, 5.2)
ax.axis('off')
ax.set_facecolor('white')

CY = 2.72    # node vertical center
NH = 1.50    # node height

# (x_center, width, top_label, title_lines, tagline)
NODES = [
    (1.5,   2.0,  'INPUT',   ['Brand'],                     None),
    (4.75,  2.55, 'STAGE 1', ['Deep Audit'],                '"Run query variations"'),
    (8.0,   2.85, 'STAGE 2', ['Mechanism', 'Discovery'],    '"Find why brand fails"'),
    (11.25, 2.85, 'STAGE 3', ['Intervention', 'Design'],    '"Design fix per mechanism"'),
    (14.55, 2.1,  'OUTPUT',  ['3 Layered', 'Deliverables'], None),
]

for i, (xc, w, top_label, title_lines, tagline) in enumerate(NODES):
    x0 = xc - w / 2
    y0 = CY - NH / 2

    if i == 0:
        fc, ec, tc = IN_BG, MGRAY, MAIN
        lw = 1.0
        title_size = 14
    elif i == len(NODES) - 1:
        fc, ec, tc = ACCENT, ACCENT, WHITE
        lw = 1.3
        title_size = 13.5
    else:
        fc, ec, tc = MAIN, MAIN, WHITE
        lw = 1.3
        title_size = 14

    box = FancyBboxPatch(
        (x0, y0), w, NH,
        boxstyle='round,pad=0.13',
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2,
    )
    ax.add_patch(box)

    # Label above node (INPUT / STAGE N / OUTPUT)
    ax.text(xc, y0 + NH + 0.19, top_label,
            ha='center', va='bottom',
            fontsize=8.5, color=MGRAY, fontweight='bold',
            fontfamily='DejaVu Sans')

    # Node title
    title_str = '\n'.join(title_lines)
    ax.text(xc, CY, title_str,
            ha='center', va='center',
            fontsize=title_size, color=tc, fontweight='bold',
            fontfamily='DejaVu Sans', multialignment='center', zorder=3)

    # Tagline below node
    if tagline:
        ax.text(xc, y0 - 0.20, tagline,
                ha='center', va='top',
                fontsize=9.5, color='#666666', style='italic',
                fontfamily='DejaVu Sans', multialignment='center')

# Arrows between nodes
for i in range(len(NODES) - 1):
    x1 = NODES[i][0] + NODES[i][1] / 2 + 0.07
    x2 = NODES[i + 1][0] - NODES[i + 1][1] / 2 - 0.07
    ax.annotate(
        '',
        xy=(x2, CY), xytext=(x1, CY),
        arrowprops=dict(
            arrowstyle='->', color=MGRAY,
            lw=2.0, mutation_scale=18,
        ),
        zorder=4,
    )

# Footer
ax.text(15.8, 0.22,
        'Gemini grounded retrieval  ·  May 2026',
        ha='right', va='bottom',
        fontsize=8.5, color=LITE,
        fontfamily='DejaVu Sans')

plt.savefig(
    'phase3/made_in/pipeline_flow.png',
    dpi=100, bbox_inches='tight',
    facecolor='white', edgecolor='none',
)
print('Saved: phase3/made_in/pipeline_flow.png')
