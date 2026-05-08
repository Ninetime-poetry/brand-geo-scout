import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

MAIN   = '#37474F'
ACCENT = '#C44536'
BG_BAR = '#EBEBEB'

DATA = [
    ('trust framing',     75),
    ('material specific', 60),
    ('generic category',  60),
    ('use case cooking',  60),
    ('other attribute',   25),
    ('PFAS label',        14),
    ('teflon framing',     0),
    ('use case family',    0),
    ('use case diet',      0),
    ('value framing',      0),
    ('discovery',          0),
]

names  = [d[0] for d in DATA]
values = [d[1] for d in DATA]
colors = [ACCENT if v == 0 else MAIN for v in values]

fig = plt.figure(figsize=(14, 10), facecolor='white')
fig.patch.set_facecolor('white')

# Title
fig.text(
    0.5, 0.950,
    'Made In visibility split sharply across query categories',
    ha='center', va='top',
    fontsize=21, fontweight='bold', color='#1A1A1A',
    fontfamily='DejaVu Sans',
)

# Subtitle
fig.text(
    0.5, 0.903,
    '53 grounded Gemini queries across 11 categories.  '
    'Five returned the brand at 0%.  Four returned it at 60% to 75%.',
    ha='center', va='top',
    fontsize=13, color='#444444',
    fontfamily='DejaVu Sans',
)

# Footer
fig.text(
    0.97, 0.022,
    'Gemini grounded retrieval  ·  May 2026',
    ha='right', va='bottom',
    fontsize=9, color='#AAAAAA',
    fontfamily='DejaVu Sans',
)

# Axes: [left, bottom, width, height]
ax = fig.add_axes([0.22, 0.065, 0.63, 0.805])
ax.set_facecolor('white')

n = len(DATA)
y = np.arange(n)
H = 0.52

# Background track (full 100%)
ax.barh(y, [100] * n, height=H, color=BG_BAR, zorder=1)

# Data bars (skip 0-value rows so background track shows through cleanly)
for i, v in enumerate(values):
    if v > 0:
        ax.barh(i, v, height=H, color=colors[i], zorder=2)

ax.invert_yaxis()
ax.set_xlim(0, 120)
ax.set_ylim(n - 0.5, -0.5)

# Y-axis labels
ax.set_yticks(y)
ax.set_yticklabels(names, fontsize=13.5, color='#333333',
                   fontfamily='DejaVu Sans')
ax.yaxis.set_tick_params(length=0, pad=14)

# X-axis: no ticks, thin bottom spine only
ax.set_xticks([])
for spine in ['top', 'right', 'left']:
    ax.spines[spine].set_visible(False)
ax.spines['bottom'].set_color('#CCCCCC')
ax.spines['bottom'].set_linewidth(0.9)

# Bar-end labels
for i, v in enumerate(values):
    if v == 0:
        ax.text(
            2.8, i, '0%  (absent)',
            ha='left', va='center',
            fontsize=12, color=ACCENT, fontweight='bold',
            fontfamily='DejaVu Sans',
        )
    else:
        ax.text(
            v + 2.5, i, f'{v}%',
            ha='left', va='center',
            fontsize=13, color='#1A1A1A',
            fontfamily='DejaVu Sans',
        )

# Subtle separator line between present / absent groups (after PFAS label, index 5)
ax.axhline(5.5, color='#C8C8C8', linewidth=0.9, zorder=3)

# Small group annotations to the right of the separator
ax.text(
    101, 2.5,
    'present',
    ha='left', va='center',
    fontsize=9.5, color='#888888',
    fontfamily='DejaVu Sans',
)
ax.text(
    101, 8.5,
    'absent',
    ha='left', va='center',
    fontsize=9.5, color=ACCENT, alpha=0.75,
    fontfamily='DejaVu Sans',
)

plt.savefig(
    'phase3/made_in/cluster_split_chart.png',
    dpi=100, bbox_inches='tight',
    facecolor='white', edgecolor='none',
)
print('Saved: phase3/made_in/cluster_split_chart.png')
