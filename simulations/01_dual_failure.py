"""
Simulation 1: Dual Failure
Tests combined Oxy P&L across all WTI × 45Q combinations.

Key question: where does upstream FCF fail to cover LCV losses simultaneously?

Sources: factors/permian-loe.md, factors/oil-price.md, factors/45q-policy.md,
         factors/dac-capture-cost.md, factors/carbon-credit-pricing.md
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import figure, save, footnote, GREY

# ── Assumptions ───────────────────────────────────────────────────────────────
STRATOS_COST         = 450      # $/tonne operating cost
STRATOS_CAPACITY     = 500_000  # tonnes/year at nameplate
CARBON_CREDIT_PRICE  = 300      # $/tonne (current market estimate, held fixed)
EOR_CREDIT           = 85       # $/tonne (OBBBA 45Q-EOR rate, fixed)
EOR_SLOPE            = 70 / 60  # $/tonne CO2 per $/bbl WTI (calibrated: $70/t at $60/bbl)
FCF_SCALE_M_PER_BBL  = 230      # $M FCF per $/bbl above breakeven
FCF_BREAKEVEN        = 52       # $/bbl all-in (sustaining capex + dividend + interest)

CURRENT_WTI = 70    # Q1 2026 average
CURRENT_Q45 = 180   # current statutory rate

# ── Calculations ──────────────────────────────────────────────────────────────
def lcv_revenue_per_tonne(wti, q45):
    """Best of sequestration or EOR pivot revenue per tonne."""
    sequestration = q45 + CARBON_CREDIT_PRICE
    eor_pivot     = EOR_CREDIT + EOR_SLOPE * wti
    return max(sequestration, eor_pivot)

def upstream_fcf(wti):
    """Annual upstream FCF in $B after sustaining capex and dividend."""
    return (wti - FCF_BREAKEVEN) * FCF_SCALE_M_PER_BBL / 1e3

def combined_pl(wti, q45):
    """Total annual P&L in $B: upstream FCF + LCV net."""
    lcv_net = (lcv_revenue_per_tonne(wti, q45) - STRATOS_COST) * STRATOS_CAPACITY / 1e9
    return upstream_fcf(wti) + lcv_net

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    wti = np.linspace(30, 90, 61)
    q45 = np.linspace(0, 180, 37)
    grid = np.array([[combined_pl(w, q) for w in wti] for q in q45])

    fig, ax = figure(
        'Dual Failure: Combined Annual P&L ($B) — WTI × 45Q Credit',
        figsize=(12, 8)
    )

    norm = mcolors.TwoSlopeNorm(vmin=-6, vcenter=0, vmax=6)
    im = ax.imshow(
        grid, origin='lower', aspect='auto',
        extent=[wti[0], wti[-1], q45[0], q45[-1]],
        cmap='RdYlGn', norm=norm
    )
    ax.grid(False)

    cbar = fig.colorbar(im, ax=ax, pad=0.02, fraction=0.035)
    cbar.set_label('Combined Annual P&L ($B)', fontsize=11)
    cbar.ax.tick_params(labelsize=10)

    # Zero-P&L breakeven contour
    ax.contour(wti, q45, grid, levels=[0],
               colors=[GREY], linewidths=2.5, linestyles='-')
    ax.text(33, 90, 'Breakeven\ncontour', fontsize=9, color=GREY,
            ha='left', style='italic')

    # 45Q threshold reference lines
    ax.axhline(130, color='white', linestyle='--', linewidth=1.2, alpha=0.7)
    ax.text(32, 133, '45Q = $130 (corporate offtake dependency threshold)',
            fontsize=8.5, color='white')
    ax.axhline(85, color='white', linestyle=':', linewidth=1.2, alpha=0.7)
    ax.text(32, 88, '45Q = $85 (structural loss threshold)',
            fontsize=8.5, color='white')

    # WTI threshold reference lines
    ax.axvline(50, color='white', linestyle='--', linewidth=1.2, alpha=0.7)
    ax.text(51, 170, '$50\nFCF stress', fontsize=8.5, color='white', ha='left')
    ax.axvline(40, color='white', linestyle=':', linewidth=1.2, alpha=0.7)
    ax.text(41, 170, '$40\nbreakeven', fontsize=8.5, color='white', ha='left')

    # Current position
    ax.plot(CURRENT_WTI, CURRENT_Q45, 'w*', markersize=18, zorder=5,
            label=f'Current position (WTI ${CURRENT_WTI}, 45Q ${CURRENT_Q45}/t)')
    ax.legend(fontsize=10, loc='lower right',
              facecolor='#1a1a1a', labelcolor='white', framealpha=0.7)

    ax.set_xlabel('WTI Price ($/bbl)', fontsize=12)
    ax.set_ylabel('45Q Credit — Geologic Storage ($/tonne)', fontsize=12)

    footnote(fig,
        f'Assumptions: STRATOS cost ${STRATOS_COST}/t, capacity {STRATOS_CAPACITY:,} t/yr, '
        f'carbon credit ${CARBON_CREDIT_PRICE}/t (fixed), EOR credit ${EOR_CREDIT}/t (OBBBA), '
        f'FCF breakeven ${FCF_BREAKEVEN}/bbl all-in. '
        'Green = positive combined P&L; red = loss. '
        'LCV revenue takes best of sequestration or EOR pivot.'
    )

    save(fig, '01_dual_failure.png')


if __name__ == '__main__':
    plot()
    plt.show()
