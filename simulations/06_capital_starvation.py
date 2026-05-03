"""
Simulation 6: Capital Starvation
Shows discretionary free cash flow available for LCV at each WTI price level,
against three LCV capex options.

Key question: at what oil price does Oxy lose the ability to fund Plant 2
and subsequent LCV growth from operations?

Sources: factors/oil-price.md, factors/permian-loe.md
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save, footnote, GREEN, AMBER, ORANGE, RED, GREY

# ── Assumptions ───────────────────────────────────────────────────────────────
# Calibrated to Oxy guidance: ~$52/bbl all-in FCF breakeven (sustaining capex
# + interest + dividend). FCF scale: ~$230M per $/bbl above breakeven.
FCF_BREAKEVEN    = 52    # $/bbl
FCF_SCALE        = 230   # $M per $/bbl above breakeven
DIVIDEND         = 830   # $M/yr (approximate 2025–2026 run rate)

# LCV capex options (annual, in $M)
LCV_OPTIONS = [
    (100,  'Minimum: STRATOS ops only',         GREY),
    (400,  'Base: STRATOS + Plant 2 early work', AMBER),
    (800,  'Aggressive: Plant 2 full buildout',  ORANGE),
    (1500, 'Growth: Plant 2 + Plant 3 start',   RED),
]

WTI_SCENARIOS = [35, 40, 45, 50, 55, 60, 65, 70, 75, 85]

# ── Calculations ──────────────────────────────────────────────────────────────
def discretionary_fcf(wti):
    """Annual discretionary FCF in $M (after sustaining capex and dividend)."""
    return (wti - FCF_BREAKEVEN) * FCF_SCALE - DIVIDEND

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    fcf_vals = [discretionary_fcf(w) for w in WTI_SCENARIOS]
    x = np.arange(len(WTI_SCENARIOS))
    bar_width = 0.55

    fig, ax = plt.subplots(figsize=(13, 7))
    fig.suptitle('Capital Starvation: Discretionary FCF vs. LCV Capex Options',
                 fontsize=14, fontweight='bold', y=0.99)
    ax.set_axisbelow(True)
    ax.grid(True, axis='y', color='#E0E0E0', linewidth=0.7, zorder=0)
    ax.tick_params(labelsize=11)

    # Bars — color by positive / negative
    bar_colors = [GREEN if v >= 0 else RED for v in fcf_vals]
    bars = ax.bar(x, fcf_vals, width=bar_width, color=bar_colors,
                  alpha=0.85, zorder=2)

    # Value labels on bars
    for bar, val in zip(bars, fcf_vals):
        va = 'bottom' if val >= 0 else 'top'
        offset = 30 if val >= 0 else -30
        ax.text(bar.get_x() + bar.get_width() / 2,
                val + offset, f'${val/1000:.1f}B',
                ha='center', va=va, fontsize=9, fontweight='bold')

    # LCV capex option lines
    line_styles = ['-', '--', ':', '-.']
    handles = []
    for (capex, label, color), style in zip(LCV_OPTIONS, line_styles):
        line = ax.axhline(capex, color=color, linestyle=style, linewidth=2,
                          alpha=0.9, zorder=3)
        ax.text(len(WTI_SCENARIOS) - 0.25, capex + 35,
                f'{label}\n${capex}M/yr', ha='right', fontsize=8.5,
                color=color, clip_on=False)
        handles.append(mpatches.Patch(color=color, label=f'${capex}M — {label}'))

    # Zero line
    ax.axhline(0, color='black', linewidth=1.2)

    ax.set_xticks(x)
    ax.set_xticklabels([f'${w}' for w in WTI_SCENARIOS], fontsize=11)
    ax.set_xlabel('WTI Oil Price ($/bbl)', fontsize=12)
    ax.set_ylabel('Discretionary FCF ($M/yr)', fontsize=12)

    ax.legend(handles=handles, title='LCV capex options', fontsize=9,
              title_fontsize=9, loc='upper left')

    # Annotate current oil price range
    # Q1 2026 avg ~$72, current supply shock ~$100
    ax.axvspan(WTI_SCENARIOS.index(65) - 0.45, WTI_SCENARIOS.index(75) + 0.45,
               alpha=0.07, color='green', zorder=1)
    ax.text(WTI_SCENARIOS.index(70) - 0.05, min(fcf_vals) * 0.7,
            'Q1 2026\nrange', ha='center', fontsize=8.5, color='#2E7D32')

    for spine in ax.spines.values():
        spine.set_color('#BDBDBD')

    footnote(fig,
        f'Discretionary FCF = (WTI − ${FCF_BREAKEVEN}/bbl) × ${FCF_SCALE}M/$ − '
        f'${DIVIDEND}M dividend. FCF breakeven calibrated to Oxy guidance: ~${FCF_BREAKEVEN}/bbl '
        'all-in (sustaining capex ~$4B + interest ~$600M + dividend). '
        'Does not include debt capacity, asset sales, or DOE grants as LCV funding sources.'
    )

    save(fig, '06_capital_starvation.png')


if __name__ == '__main__':
    plot()
    plt.show()
