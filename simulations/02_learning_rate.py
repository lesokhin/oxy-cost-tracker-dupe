"""
Simulation 2: Learning Rate Range
Wright's Law cost curves for four Plant 2 capex scenarios.

Key question: under each learning rate, how many capacity doublings —
and roughly how many years — to reach the $200/t and $150/t thresholds?

Sources: factors/dac-capture-cost.md, factors/plant-2-capex.md
"""

import numpy as np
import matplotlib.pyplot as plt
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import figure, save, footnote, SCENARIO_COLORS, GREY

# ── Assumptions ───────────────────────────────────────────────────────────────
INITIAL_COST = 450   # $/tonne (STRATOS current estimate)
THRESHOLDS   = [(200, '$200/t — self-sustaining without large subsidies'),
                (150, '$150/t — self-financing on 45Q credit alone')]

# (learning_rate, label, Plant 2 implied capex)
# LR calculated from factor file formula: LR = 1 - (P2_cost_per_cap / STRATOS_cost_per_cap)
# STRATOS: $1,300M / 500,000 t/yr = $2,600/t annual capacity
SCENARIOS = [
    (0.000, 'No learning  — Plant 2 ≈ $1.3B',   '$1.3B'),
    (0.077, '7.7% LR     — Plant 2 ≈ $1.2B',   '$1.2B'),
    (0.154, '15% LR      — Plant 2 ≈ $1.1B  (base case)', '$1.1B'),
    (0.308, '30% LR      — Plant 2 ≈ $900M  (upside threshold)', '$900M'),
]

# Approximate year for each capacity doubling (rough deployment schedule)
# Doubling 0 = STRATOS nameplate (~2026); each subsequent doubling assumes
# 3-4 year construction cycle per plant.
DOUBLING_YEARS = {0: 2026, 1: 2030, 2: 2033, 3: 2036,
                  4: 2039, 5: 2042, 6: 2045, 7: 2048, 8: 2051}

# ── Calculations ──────────────────────────────────────────────────────────────
def cost_curve(lr, doublings):
    """DAC capture cost after n capacity doublings at learning rate lr."""
    return INITIAL_COST * (1 - lr) ** doublings

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    doublings = np.arange(0, 9)

    fig, ax = figure(
        'Learning Rate Range: DAC Capture Cost per Capacity Doubling',
        figsize=(12, 7)
    )

    for (lr, label, _), color in zip(SCENARIOS, SCENARIO_COLORS):
        costs = cost_curve(lr, doublings)
        ax.plot(doublings, costs, '-o', color=color,
                linewidth=2.5, markersize=7, label=label, zorder=3)

        # Mark where each curve crosses the thresholds
        for threshold, _ in THRESHOLDS:
            if lr > 0:
                n_cross = np.log(threshold / INITIAL_COST) / np.log(1 - lr)
                if 0 < n_cross < doublings[-1]:
                    ax.plot(n_cross, threshold, 'x', color=color,
                            markersize=10, markeredgewidth=2.5, zorder=4)

    # Threshold lines
    styles = ['--', ':']
    for (threshold, label), style in zip(THRESHOLDS, styles):
        ax.axhline(threshold, color=GREY, linestyle=style, linewidth=1.5, alpha=0.8)
        ax.text(8.15, threshold, label, va='center', fontsize=9,
                color=GREY, clip_on=False)

    # Approximate year labels along the x-axis
    for n, year in DOUBLING_YEARS.items():
        if n in doublings:
            ax.text(n, -45, str(year), ha='center', fontsize=8.5, color='#9E9E9E')
    ax.text(-0.5, -45, '≈ Year:', ha='right', fontsize=8.5, color='#9E9E9E')

    ax.set_xlabel('Capacity Doublings from STRATOS (0 = 500,000 t/yr)', fontsize=12)
    ax.set_ylabel('DAC Capture Cost ($/tonne)', fontsize=12)
    ax.set_xlim(-0.3, 9.5)
    ax.set_ylim(-60, 490)
    ax.set_xticks(doublings)
    ax.legend(fontsize=10, loc='upper right')

    ax.annotate('× = threshold crossing point', xy=(0.02, 0.05),
                xycoords='axes fraction', fontsize=9, color=GREY)

    footnote(fig,
        f'Starting cost: ${INITIAL_COST}/t (STRATOS estimate). '
        'Learning rate (LR) = cost reduction per doubling of cumulative capacity. '
        'LR for each scenario derived from Plant 2 capex vs. STRATOS $1.3B using '
        'formula in factors/plant-2-capex.md. Year labels assume 3–4 year '
        'construction cycle per plant.'
    )

    save(fig, '02_learning_rate.png')


if __name__ == '__main__':
    plot()
    plt.show()
