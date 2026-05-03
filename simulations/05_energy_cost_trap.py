"""
Simulation 5: Energy Cost Trap
Heatmap of DAC energy cost per tonne across solar LCOE × energy intensity combinations.

Key question: for which combinations of solar price and energy intensity does the
energy cost floor alone prevent DAC from reaching the $200/t and $150/t targets?

Sources: factors/solar-lcoe.md, factors/dac-capture-cost.md
"""

import numpy as np
import matplotlib.pyplot as plt
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import figure, save, footnote, GREY

# ── Assumptions ───────────────────────────────────────────────────────────────
# Non-energy DAC costs (capital amortization, reagents, labor, overhead)
# Estimated from: total cost - energy cost.
# At $60/MWh and 2,650 kWh/t: energy = $159/t; residual non-energy ≈ $291/t.
NON_ENERGY_COST = 291   # $/tonne (residual cost, held fixed for this simulation)

# Current values
CURRENT_LCOE      = 60    # $/MWh (Lazard / LBNL 2025)
CURRENT_INTENSITY = 2650  # kWh/tonne (STRATOS)
HOLOCENE_TARGET   = 1800  # kWh/tonne (Holocene acquisition target)

DAC_COST_TARGETS = [150, 200]  # $/tonne (must be ascending for contour)

# ── Calculations ──────────────────────────────────────────────────────────────
def energy_cost(lcoe, intensity):
    """Energy cost component of DAC per tonne ($/tonne)."""
    return lcoe * intensity / 1000   # lcoe: $/MWh; intensity: kWh/t → divide by 1000

def total_dac_cost(lcoe, intensity):
    """Estimated total DAC cost: energy + non-energy residual."""
    return energy_cost(lcoe, intensity) + NON_ENERGY_COST

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    lcoe_vals      = np.linspace(20, 80, 61)
    intensity_vals = np.linspace(1200, 3200, 81)

    energy_grid = np.array(
        [[energy_cost(l, i) for l in lcoe_vals] for i in intensity_vals]
    )
    total_grid = np.array(
        [[total_dac_cost(l, i) for l in lcoe_vals] for i in intensity_vals]
    )

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('Energy Cost Trap: DAC Economics vs. Solar LCOE × Energy Intensity',
                 fontsize=14, fontweight='bold', y=0.99)

    for ax, grid, title, cbar_label, vmax in [
        (axes[0], energy_grid, 'Energy Cost Component ($/tonne)',
         'Energy cost ($/tonne)', 250),
        (axes[1], total_grid,  'Total Estimated DAC Cost ($/tonne)',
         'Total DAC cost ($/tonne)', 500),
    ]:
        im = ax.imshow(
            grid, origin='lower', aspect='auto',
            extent=[lcoe_vals[0], lcoe_vals[-1], intensity_vals[0], intensity_vals[-1]],
            cmap='RdYlGn_r', vmin=0, vmax=vmax
        )
        ax.grid(False)

        cbar = fig.colorbar(im, ax=ax, pad=0.02, fraction=0.04)
        cbar.set_label(cbar_label, fontsize=10)
        cbar.ax.tick_params(labelsize=9)

        # DAC cost target contours (on total cost panel only)
        if 'Total' in title:
            contours = ax.contour(
                lcoe_vals, intensity_vals, grid,
                levels=DAC_COST_TARGETS,
                colors=['#1565C0', '#4CAF50'],
                linewidths=2, linestyles=['--', ':']
            )
            ax.clabel(contours, fmt={150: '$150/t target', 200: '$200/t target'},
                      fontsize=9, inline=True, inline_spacing=5)

        # Current operating point
        ax.plot(CURRENT_LCOE, CURRENT_INTENSITY, 'k*', markersize=14, zorder=5,
                label=f'Current: ${CURRENT_LCOE}/MWh, {CURRENT_INTENSITY} kWh/t')

        # Holocene energy intensity target
        ax.axhline(HOLOCENE_TARGET, color='#1565C0', linestyle='--',
                   linewidth=1.4, alpha=0.8)
        ax.text(22, HOLOCENE_TARGET + 30, f'Holocene target\n{HOLOCENE_TARGET} kWh/t',
                fontsize=8.5, color='#1565C0')

        # Solar threshold
        ax.axvline(30, color=GREY, linestyle='--', linewidth=1.4, alpha=0.8)
        ax.text(30.5, 1250, '$30/MWh\nthreshold', fontsize=8.5, color=GREY)

        ax.set_title(title, fontsize=12, pad=8)
        ax.set_xlabel('Solar LCOE ($/MWh, unsubsidized)', fontsize=11)
        ax.set_ylabel('DAC Energy Intensity (kWh/tonne)', fontsize=11)
        ax.tick_params(labelsize=10)
        ax.legend(fontsize=9, loc='upper right')

    fig.tight_layout(rect=[0, 0.04, 1, 0.97])
    fig.text(0.12, 0.005,
        f'Energy cost = LCOE × intensity / 1,000. '
        f'Non-energy residual: ${NON_ENERGY_COST}/t (held fixed; '
        'actual will also fall with learning curve). '
        f'Current: ${CURRENT_LCOE}/MWh, {CURRENT_INTENSITY} kWh/t → '
        f'energy cost = ${energy_cost(CURRENT_LCOE, CURRENT_INTENSITY):.0f}/t.',
        fontsize=8, color='#9E9E9E')

    save(fig, '05_energy_cost_trap.png')


if __name__ == '__main__':
    plot()
    plt.show()
