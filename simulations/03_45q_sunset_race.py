"""
Simulation 3: 45Q Sunset Race
Plots DAC cost curves on a calendar year axis against the 45Q credit expiry window.

Key question: under each learning rate, does DAC cost reach $150/t before the
45Q 12-year credit clock expires (~2038)?

Sources: factors/dac-capture-cost.md, factors/45q-policy.md, factors/plant-2-capex.md
"""

import numpy as np
import matplotlib.pyplot as plt
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import figure, save, footnote, SCENARIO_COLORS, GREY

# ── Assumptions ───────────────────────────────────────────────────────────────
INITIAL_COST    = 450    # $/tonne (STRATOS, 2026)
START_YEAR      = 2026   # STRATOS commissioning / credit clock start
Q45_EXPIRY_YEAR = 2038   # 12 years from STRATOS commencement
THRESHOLDS      = [(200, '$200/t'), (150, '$150/t')]

# Approximate calendar year for each cumulative capacity doubling.
# Doubling 0 = STRATOS (500K t/yr). Assumes Plant 2 FID ~2027,
# online ~2030; subsequent plants every 3 years.
DOUBLING_SCHEDULE = [2026, 2030, 2033, 2036, 2039, 2042, 2045, 2048, 2051]

SCENARIOS = [
    (0.000, 'No learning (Plant 2 = STRATOS cost)'),
    (0.077, '7.7% LR  — Plant 2 ≈ $1.2B'),
    (0.154, '15% LR  — Plant 2 ≈ $1.1B  (base case)'),
    (0.308, '30% LR  — Plant 2 ≈ $900M'),
]

# ── Calculations ──────────────────────────────────────────────────────────────
def cost_at_year(lr, year):
    """DAC cost at a given calendar year via linear interpolation between doublings."""
    years = np.array(DOUBLING_SCHEDULE)
    doublings = np.arange(len(years))
    costs = INITIAL_COST * (1 - lr) ** doublings
    return float(np.interp(year, years, costs))

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    years = np.linspace(START_YEAR, 2052, 300)

    fig, ax = figure(
        '45Q Sunset Race: Does DAC Cost Reach $150/t Before Credit Expires?',
        figsize=(12, 7)
    )

    # Shade the policy window (2026 to 2038)
    ax.axvspan(START_YEAR, Q45_EXPIRY_YEAR, alpha=0.07, color='green',
               label='45Q credit window (~2026–2038)')

    # Plot cost curves
    for (lr, label), color in zip(SCENARIOS, SCENARIO_COLORS):
        costs = [cost_at_year(lr, y) for y in years]
        ax.plot(years, costs, color=color, linewidth=2.5, label=label, zorder=3)

        # Mark crossing year for each threshold
        for threshold, _ in THRESHOLDS:
            if lr > 0:
                for i in range(len(costs) - 1):
                    if costs[i] >= threshold >= costs[i + 1]:
                        cross_year = float(np.interp(
                            threshold, [costs[i + 1], costs[i]], [years[i + 1], years[i]]
                        ))
                        ax.plot(cross_year, threshold, 'o', color=color,
                                markersize=9, zorder=4, markeredgecolor='white',
                                markeredgewidth=1.5)
                        if cross_year < Q45_EXPIRY_YEAR + 1:
                            ax.annotate(f'{cross_year:.0f}',
                                        xy=(cross_year, threshold),
                                        xytext=(4, 6), textcoords='offset points',
                                        fontsize=8, color=color)
                        break

    # Threshold lines
    ax.axhline(200, color=GREY, linestyle='--', linewidth=1.4, alpha=0.8)
    ax.text(2053, 200, '$200/t', va='center', fontsize=9, color=GREY, clip_on=False)
    ax.axhline(150, color=GREY, linestyle=':', linewidth=1.4, alpha=0.8)
    ax.text(2053, 150, '$150/t', va='center', fontsize=9, color=GREY, clip_on=False)

    # 45Q expiry line
    ax.axvline(Q45_EXPIRY_YEAR, color=GREY, linestyle='-', linewidth=2, alpha=0.6)
    ax.text(Q45_EXPIRY_YEAR + 0.3, 430,
            f'45Q expiry\n≈ {Q45_EXPIRY_YEAR}', fontsize=9, color=GREY)

    ax.set_xlabel('Year', fontsize=12)
    ax.set_ylabel('DAC Capture Cost ($/tonne)', fontsize=12)
    ax.set_xlim(START_YEAR, 2053)
    ax.set_ylim(0, 480)
    ax.legend(fontsize=10, loc='upper right')

    ax.annotate('● = threshold crossing year',
                xy=(0.02, 0.05), xycoords='axes fraction', fontsize=9, color=GREY)

    footnote(fig,
        f'Starting cost: ${INITIAL_COST}/t (STRATOS, {START_YEAR}). '
        f'45Q credit clock begins at STRATOS commencement; 12-year window expires ≈{Q45_EXPIRY_YEAR}. '
        'Cost at each year interpolated from discrete capacity doublings using deployment schedule '
        'in DOUBLING_SCHEDULE. Crossings inside the green shaded window = policy-independent before expiry.'
    )

    save(fig, '03_45q_sunset_race.png')


if __name__ == '__main__':
    plot()
    plt.show()
