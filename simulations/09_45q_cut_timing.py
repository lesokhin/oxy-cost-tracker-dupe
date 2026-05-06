"""
Simulation 9: 45Q Cut Timing Risk
Models two dimensions of a 45Q credit cut:
  (1) Value at risk — how much cumulative credit value is destroyed,
      depending on WHEN and HOW DEEPLY the credit is cut.
  (2) Self-healing timeline — how long before the learning curve reduces
      capture costs enough for the model to be viable without the full credit.

Key question: which (cut year, cut severity) combinations are survivable, and
how does the learning rate change that answer?

Sources: factors/45q-policy.md, factors/dac-capture-cost.md,
         factors/plant-2-capex.md
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save, footnote, GREEN, GREY, RED, BLUE, ORANGE

# ── Assumptions ───────────────────────────────────────────────────────────────
Q45_CURRENT     = 180    # $/tonne (OBBBA statutory rate, DAC + geologic storage)
Q45_EXPIRY_YEAR = 2038   # 12-year credit clock from ~2026 commissioning
CARBON_CREDIT   = 300    # $/tonne (held fixed; current bilateral market mid-estimate)
INITIAL_COST    = 450    # $/tonne (STRATOS current estimate)
DISCOUNT_RATE   = 0.10

# Cut severity scenarios ($36 = lowest legislative proposal, $85 = structural loss
# threshold, $130 = corporate offtake dependency threshold, $0 = complete elimination)
CUT_LEVELS = [130, 85, 36, 0]
CUT_LABELS = ['$130/t\n(offtake\ndependency)', '$85/t\n(structural\nloss)', '$36/t\n(legislative\nlow)', '$0/t\n(eliminated)']

# Years for cut timing analysis
CUT_YEARS = list(range(2026, 2038))

# Capacity build-out schedule (tonnes/year at each year)
# Incorporates STRATOS ramp + Plant 2 (base case: online 2030)
CAPACITY = {
    2026: 150_000, 2027: 350_000, 2028: 500_000, 2029: 500_000,
    2030: 750_000, 2031: 750_000, 2032: 1_000_000,
    **{y: 1_000_000 for y in range(2033, 2039)},
}

# Wright's Law doubling schedule
DOUBLING_YEARS = {0: 2026, 1: 2030, 2: 2033, 3: 2036, 4: 2039, 5: 2042}

# Learning rate scenarios for self-healing panel
LR_SCENARIOS = [
    (0.154, '15% LR (base case)', ORANGE),
    (0.308, '30% LR (upside)',    GREEN),
]

# ── Calculations ──────────────────────────────────────────────────────────────
def value_at_risk(cut_year: int, q_new: float) -> float:
    """
    Discounted 45Q credit value destroyed from cut_year through Q45_EXPIRY_YEAR.
    Discount rate applied from cut_year (i.e., PV at date of cut).
    Returns $M.
    """
    credit_lost = Q45_CURRENT - q_new
    pv = 0.0
    for t in range(cut_year, Q45_EXPIRY_YEAR + 1):
        cap = CAPACITY.get(t, 1_000_000)
        yr  = t - cut_year
        pv += credit_lost * cap / (1 + DISCOUNT_RATE) ** yr
    return pv / 1e6   # $M

def doublings_at_year(year: float) -> float:
    """Fractional capacity doublings at a given calendar year (linear interpolation).
    DOUBLING_YEARS maps doubling_number -> calendar_year; sort by year for lookup."""
    sched = sorted(DOUBLING_YEARS.items())   # sorted by key = doubling number
    for i in range(len(sched) - 1):
        n0, y0 = sched[i]       # n0 = doubling number, y0 = calendar year
        n1, y1 = sched[i + 1]
        if y0 <= year < y1:
            return n0 + (year - y0) / (y1 - y0) * (n1 - n0)
    return sched[-1][0]   # return last doubling number if beyond schedule

def cost_at_year(year: float, lr: float) -> float:
    """DAC capture cost after Wright's Law learning to a given year."""
    n = doublings_at_year(year)
    return INITIAL_COST * (1 - lr) ** n

def gap_years(cut_year: int, q_new: float, lr: float) -> float:
    """
    Number of years from cut_year until the learning curve makes
    capture_cost ≤ q_new + CARBON_CREDIT (model self-heals).
    Returns 0 if already viable at time of cut; cap at 15 if beyond window.
    """
    target = q_new + CARBON_CREDIT
    cost_at_cut = cost_at_year(cut_year, lr)
    if cost_at_cut <= target:
        return 0.0   # viable the moment the cut happens

    # Additional doublings needed beyond doublings_at_year(cut_year)
    n_at_cut = doublings_at_year(cut_year)
    # cost_at_cut × (1-lr)^extra ≤ target  →  extra ≥ log(target/cost_at_cut) / log(1-lr)
    extra_n = np.log(target / cost_at_cut) / np.log(1 - lr)
    n_rescue = n_at_cut + extra_n

    # Convert n_rescue back to a calendar year
    sched = sorted(DOUBLING_YEARS.items())
    for i in range(len(sched) - 1):
        y0, n0 = sched[i]
        y1, n1 = sched[i + 1]
        if n0 <= n_rescue < n1:
            rescue_year = y0 + (n_rescue - n0) / (n1 - n0) * (y1 - y0)
            return max(0.0, rescue_year - cut_year)
    return 15.0   # cap: beyond modeled schedule

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    cut_year_arr = np.array(CUT_YEARS)
    n_cuts = len(CUT_LEVELS)
    n_years = len(CUT_YEARS)

    # Compute heatmap matrices
    var_grid = np.zeros((n_cuts, n_years))   # value at risk ($M)
    for i, ql in enumerate(CUT_LEVELS):
        for j, cy in enumerate(CUT_YEARS):
            var_grid[i, j] = value_at_risk(cy, ql)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('45Q Cut Timing Risk: Value at Risk and Learning Curve Rescue',
                 fontsize=14, fontweight='bold', y=0.99)

    # ── Left panel: value-at-risk heatmap ────────────────────────────────────
    im1 = ax1.imshow(
        var_grid, aspect='auto', cmap='YlOrRd',
        extent=[CUT_YEARS[0] - 0.5, CUT_YEARS[-1] + 0.5, -0.5, n_cuts - 0.5],
        origin='lower', vmin=0, vmax=var_grid.max()
    )
    ax1.grid(False)
    cbar1 = fig.colorbar(im1, ax=ax1, pad=0.02, fraction=0.04)
    cbar1.set_label('45Q value destroyed ($M, discounted at 10%)', fontsize=10)

    # Cell annotations
    for i in range(n_cuts):
        for j, cy in enumerate(CUT_YEARS):
            v = var_grid[i, j]
            color = 'white' if v > var_grid.max() * 0.6 else '#333333'
            ax1.text(cy, i, f'${v:.0f}M', ha='center', va='center',
                     fontsize=7.5, color=color, fontweight='bold')

    ax1.set_xticks(CUT_YEARS)
    ax1.set_xticklabels([str(y) for y in CUT_YEARS], fontsize=8.5, rotation=45)
    ax1.set_yticks(range(n_cuts))
    ax1.set_yticklabels(CUT_LABELS, fontsize=9)
    ax1.set_xlabel('Year 45Q is cut', fontsize=12)
    ax1.set_ylabel('45Q credit level after cut', fontsize=12)
    ax1.set_title('Value at Risk: Discounted 45Q Credit Value Destroyed', fontsize=11)
    for spine in ax1.spines.values(): spine.set_color('#BDBDBD')

    # ── Right panel: self-healing gap years ───────────────────────────────────
    cut_year_smooth = np.linspace(2026, 2037, 200)
    ax2.set_title('Learning Curve Self-Healing: Years Until Viable After Cut',
                  fontsize=11)
    ax2.set_xlabel('Year 45Q is cut', fontsize=12)
    ax2.set_ylabel('Gap period (years until model viable again)', fontsize=12)
    ax2.grid(True, color='#E0E0E0', linewidth=0.6, zorder=0)
    ax2.set_axisbelow(True)

    line_styles = ['-', '--']
    for (lr, lr_label, lr_color), ls in zip(LR_SCENARIOS, line_styles):
        for ql, ql_label, ql_ls in zip(
            CUT_LEVELS,
            ['$130/t', '$85/t', '$36/t', '$0/t'],
            ['-', '--', ':', '-.'],
        ):
            gaps = [gap_years(int(round(cy)), ql, lr) for cy in cut_year_smooth]
            combined_style = ql_ls
            alpha = 0.9 if lr == 0.308 else 0.65
            lw = 2.0 if lr == 0.308 else 1.5
            ax2.plot(cut_year_smooth, gaps,
                     color=lr_color, linestyle=combined_style,
                     linewidth=lw, alpha=alpha,
                     label=f'{lr_label}, cut to {ql_label}')

    # Zero-gap line (immediately viable)
    ax2.axhline(0, color=GREY, linewidth=0.8, linestyle='-')
    ax2.text(2037.1, 0.2, 'Viable\nat cut', fontsize=8, color=GREY, clip_on=False)

    # Key years
    ax2.axvline(2027, color=GREY, linestyle=':', linewidth=1.2, alpha=0.5)
    ax2.text(2027.05, ax2.get_ylim()[1] if ax2.get_ylim()[1] > 0 else 8,
             '45Q\nlegislative\nrisk peak', fontsize=7.5, color=GREY, clip_on=False)

    ax2.set_xlim(2026, 2037)
    ax2.set_ylim(bottom=-0.2)
    ax2.legend(fontsize=7.5, loc='upper right', ncol=2)
    for spine in ax2.spines.values(): spine.set_color('#BDBDBD')

    fig.tight_layout(rect=[0, 0.05, 1, 0.97])
    footnote(fig,
        f'Value at risk = sum of (cut reduction × annual capacity) discounted at {DISCOUNT_RATE*100:.0f}%/yr from cut year to {Q45_EXPIRY_YEAR}. '
        f'Self-healing: capture cost must fall to (q_new + ${CARBON_CREDIT}/t carbon credit) via Wright\'s Law. '
        f'Capacity: STRATOS 500K t/yr + Plant 2 (2030) to 1M t/yr combined. '
        f'Carbon credit held constant at ${CARBON_CREDIT}/t (see Sim 4 for correlated-decline scenario). '
        f'Sources: factors/45q-policy.md, factors/dac-capture-cost.md, factors/plant-2-capex.md'
    )

    save(fig, '09_45q_cut_timing.png')


if __name__ == '__main__':
    plot()
    plt.show()
