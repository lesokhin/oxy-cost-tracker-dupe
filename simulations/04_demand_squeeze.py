"""
Simulation 4: Demand Squeeze
Heatmap of LCV net revenue per tonne across carbon credit price × 45Q combinations.

Key question: at what combination of credit price collapse and 45Q cut does
STRATOS become structurally loss-making?

Sources: factors/carbon-credit-pricing.md, factors/45q-policy.md,
         factors/dac-capture-cost.md
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import figure, save, footnote, GREY

# ── Assumptions ───────────────────────────────────────────────────────────────
STRATOS_COST = 450  # $/tonne operating cost (sequestration mode)

# Current values
CURRENT_CREDIT_PRICE = 300  # $/tonne (analyst estimate mid-range)
CURRENT_Q45          = 180  # $/tonne (OBBBA statutory rate)

# ── Calculations ──────────────────────────────────────────────────────────────
def net_per_tonne(q45, credit_price):
    """Net LCV economics per tonne in sequestration mode."""
    return q45 + credit_price - STRATOS_COST

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    q45_vals    = np.linspace(0, 180, 37)
    credit_vals = np.linspace(50, 500, 91)

    grid = np.array([[net_per_tonne(q, c) for c in credit_vals] for q in q45_vals])

    fig, ax = figure(
        'Demand Squeeze: LCV Net Economics ($/tonne) — Carbon Credit Price × 45Q',
        figsize=(12, 8)
    )

    norm = mcolors.TwoSlopeNorm(
        vmin=grid.min(), vcenter=0, vmax=grid.max()
    )
    im = ax.imshow(
        grid, origin='lower', aspect='auto',
        extent=[credit_vals[0], credit_vals[-1], q45_vals[0], q45_vals[-1]],
        cmap='RdYlGn', norm=norm
    )
    ax.grid(False)

    cbar = fig.colorbar(im, ax=ax, pad=0.02, fraction=0.035)
    cbar.set_label('Net LCV Revenue − STRATOS Cost ($/tonne)', fontsize=11)
    cbar.ax.tick_params(labelsize=10)

    # Breakeven contour (net = 0)
    ax.contour(credit_vals, q45_vals, grid, levels=[0],
               colors=[GREY], linewidths=2.5, linestyles='-')
    ax.text(55, 95, 'Breakeven\n(net = $0/t)', fontsize=9, color=GREY, style='italic')

    # 45Q threshold lines
    ax.axhline(130, color='white', linestyle='--', linewidth=1.3, alpha=0.8)
    ax.text(55, 133, '45Q = $130 (corporate offtake dependency)', fontsize=8.5, color='white')
    ax.axhline(85, color='white', linestyle=':', linewidth=1.3, alpha=0.8)
    ax.text(55, 88, '45Q = $85 (structural loss threshold)', fontsize=8.5, color='white')

    # Carbon credit threshold line
    ax.axvline(200, color='white', linestyle='--', linewidth=1.3, alpha=0.8)
    ax.text(202, 5, '$200/t\nVCM floor', fontsize=8.5, color='white')

    # Current position
    ax.plot(CURRENT_CREDIT_PRICE, CURRENT_Q45, 'w*', markersize=18, zorder=5,
            label=f'Current (~${CURRENT_CREDIT_PRICE}/t credit, 45Q ${CURRENT_Q45}/t)')
    ax.legend(fontsize=10, loc='lower right',
              facecolor='#1a1a1a', labelcolor='white', framealpha=0.7)

    ax.set_xlabel('Carbon Credit Market Price ($/tonne, DAC-quality)', fontsize=12)
    ax.set_ylabel('45Q Credit — Geologic Storage ($/tonne)', fontsize=12)

    footnote(fig,
        f'Net = 45Q + carbon credit price − ${STRATOS_COST}/t STRATOS operating cost. '
        'Sequestration mode only (excludes EOR revenue backstop). '
        'Green = profitable; red = loss-making. '
        'Breakeven line shows minimum revenue combination to cover STRATOS costs.'
    )

    save(fig, '04_demand_squeeze.png')


if __name__ == '__main__':
    plot()
    plt.show()
