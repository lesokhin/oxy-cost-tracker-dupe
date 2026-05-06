"""
Simulation 7: CORSIA Supply-Demand Gap
Shows DAC supply capacity vs. CORSIA Phase 1 compliance demand over time,
and the scale mismatch that gives Oxy structural pricing power as the
near-monopoly DAC supplier in the compliance market.

Key question: given STRATOS is one of only two CORSIA-eligible DAC projects,
what fraction of compliance demand can it serve — and what does scarcity imply
for credit pricing?

Sources: factors/carbon-credit-pricing.md,
         configurations/carbon-200-compliance-market-pivot.md
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save, footnote, GREEN, BLUE, RED, GREY, ORANGE, AMBER

# ── Assumptions ───────────────────────────────────────────────────────────────
STRATOS_CAPACITY = 500_000    # t/yr nameplate
PLANT2_CAPACITY  = 500_000    # t/yr (FID pending; same as STRATOS)
PLANT2_YEAR      = 2030       # base case online year

# CORSIA Phase 1 total demand (2021–2035)
CORSIA_PHASE1_LOW  = 146e6   # tonnes (Fastmarkets / Sylvera estimates)
CORSIA_PHASE1_HIGH = 236e6   # tonnes

CORSIA_VOLUNTARY_END   = 2026  # pilot + first phases (2021–2026, low uptake)
CORSIA_MANDATORY_START = 2027  # Phase 3 mandatory (most international routes)
CORSIA_COMPLIANCE_DL   = 2028  # first mandatory compliance deadline
CORSIA_PHASE1_END      = 2035

# Current CORSIA-eligible DAC credits (Isometric + Verra, May 2026)
DAC_CREDITS_TODAY = 46_000

# ── Supply model ──────────────────────────────────────────────────────────────
# Phase 1 non-process facility issue limits 2026 ramp; Phase 2 complete
def stratos_supply(year: int) -> int:
    if year < 2026: return 0
    if year == 2026: return 100_000   # ramp + facility issue
    if year == 2027: return 300_000
    if year == 2028: return 450_000
    return 500_000                    # 2029+

def plant2_supply(year: int) -> int:
    if year < PLANT2_YEAR:        return 0
    if year == PLANT2_YEAR:       return 150_000   # ramp year
    if year == PLANT2_YEAR + 1:   return 400_000
    return 500_000                                  # full nameplate

def total_dac_supply(year: int) -> int:
    return stratos_supply(year) + plant2_supply(year)

# ── Demand model ──────────────────────────────────────────────────────────────
# Distribute demand across the phase:
# voluntary (2021–2026): ~2% of total; mandatory (2027–2035): ~98%
_VOL_YEARS  = list(range(2021, 2027))   # 6 years
_MAND_YEARS = list(range(2027, 2036))   # 9 years
_VOL_SHARE  = 0.02
_MAND_SHARE = 1 - _VOL_SHARE

def corsia_annual(year: int, total: float) -> float:
    """Annual CORSIA offset demand in tonnes for a given total Phase 1 demand."""
    if year in _VOL_YEARS:
        return total * _VOL_SHARE / len(_VOL_YEARS)
    if year in _MAND_YEARS:
        return total * _MAND_SHARE / len(_MAND_YEARS)
    return 0.0

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    years = list(range(2024, 2036))
    x = np.array(years)

    stratos_vals = np.array([stratos_supply(y) for y in years], dtype=float)
    plant2_vals  = np.array([plant2_supply(y) for y in years], dtype=float)
    demand_low   = np.array([corsia_annual(y, CORSIA_PHASE1_LOW) for y in years])
    demand_high  = np.array([corsia_annual(y, CORSIA_PHASE1_HIGH) for y in years])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('CORSIA Supply-Demand Gap: DAC Capacity vs. Compliance Demand',
                 fontsize=14, fontweight='bold', y=0.99)

    # ── Left panel: dual-axis timeline ───────────────────────────────────────
    ax1_r = ax1.twinx()

    # DAC supply on left axis (kt/yr, green)
    ax1.fill_between(years, stratos_vals / 1e3, alpha=0.65, color=GREEN,
                     label='STRATOS capacity')
    ax1.fill_between(years, stratos_vals / 1e3,
                     (stratos_vals + plant2_vals) / 1e3,
                     alpha=0.55, color=BLUE,
                     label='Plant 2 capacity (est. FID pending)')
    ax1.plot(years, (stratos_vals + plant2_vals) / 1e3,
             color=BLUE, linewidth=1.5, linestyle='--')

    # Current DAC credit stock
    ax1.scatter([2026], [DAC_CREDITS_TODAY / 1e3], s=120, color=ORANGE,
                zorder=6, label=f'DAC credits registered today: {DAC_CREDITS_TODAY:,} t')

    ax1.set_ylabel('DAC supply capacity (kt/yr)', fontsize=11, color=GREEN)
    ax1.tick_params(axis='y', labelcolor=GREEN)
    ax1.set_ylim(0, 1_200)
    ax1.set_xlim(2024, 2035.5)

    # CORSIA demand on right axis (Mt/yr, red)
    ax1_r.fill_between(years, demand_low / 1e6, demand_high / 1e6,
                       alpha=0.12, color=RED, label='CORSIA annual demand (range)')
    ax1_r.plot(years, demand_low / 1e6, color=RED, linewidth=2,
               linestyle='--', label='CORSIA demand (low)')
    ax1_r.plot(years, demand_high / 1e6, color=RED, linewidth=2,
               label='CORSIA demand (high)')
    ax1_r.set_ylabel('CORSIA annual demand (Mt/yr)', fontsize=11, color=RED)
    ax1_r.tick_params(axis='y', labelcolor=RED)
    ax1_r.set_ylim(0, 32)

    # Key date markers
    for xv, lbl, clr in [
        (2027, 'Mandatory\nphase', GREY),
        (2028, '2028\ndeadline', RED),
        (PLANT2_YEAR, 'Plant 2\n(base case)', BLUE),
    ]:
        ax1.axvline(xv, color=clr, linestyle=':', linewidth=1.2, alpha=0.6)
        ax1.text(xv + 0.08, 1_050, lbl, fontsize=8, color=clr, va='top')

    ax1.set_xlabel('Year', fontsize=12)
    ax1.set_title('Timeline: Supply Capacity vs. Demand', fontsize=12)
    ax1.set_xticks(years[::2])
    ax1.grid(True, color='#E0E0E0', linewidth=0.6, zorder=0)
    ax1.set_axisbelow(True)

    # Combined legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_r.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2,
               fontsize=8.5, loc='upper left')
    for spine in ax1.spines.values(): spine.set_color('#BDBDBD')
    for spine in ax1_r.spines.values(): spine.set_color('#BDBDBD')

    # ── Right panel: log-scale scale comparison ───────────────────────────────
    mand_demand_low  = CORSIA_PHASE1_LOW  * _MAND_SHARE / len(_MAND_YEARS)
    mand_demand_high = CORSIA_PHASE1_HIGH * _MAND_SHARE / len(_MAND_YEARS)

    # Five comparison categories
    labels = [
        'DAC credits\nregistered\n(May 2026)',
        'STRATOS\nannual\ncapacity\n(2028)',
        'STRATOS +\nPlant 2\n(2032)',
        'CORSIA\nannual demand\n(low, 2027–35)',
        'CORSIA\nannual demand\n(high, 2027–35)',
    ]
    values = [
        DAC_CREDITS_TODAY,
        450_000,
        1_000_000,
        mand_demand_low,
        mand_demand_high,
    ]
    bar_colors = [ORANGE, GREEN, BLUE, '#E57373', RED]

    xp = np.arange(len(labels))
    bars = ax2.bar(xp, values, color=bar_colors, alpha=0.85, zorder=2)

    for bar, val in zip(bars, values):
        if val >= 1e6:
            tag = f'{val/1e6:.1f}M t'
        elif val >= 1e3:
            tag = f'{val/1e3:.0f}K t'
        else:
            tag = f'{int(val):,} t'
        ax2.text(bar.get_x() + bar.get_width() / 2, val * 1.6,
                 tag, ha='center', va='bottom', fontsize=9, fontweight='bold')

    ax2.set_yscale('log')
    ax2.set_ylim(1e4, 5e7)
    ax2.set_xticks(xp)
    ax2.set_xticklabels(labels, fontsize=8.5)
    ax2.set_ylabel('Annual tonnes (log scale)', fontsize=11)
    ax2.set_title('Scale: Available DAC Supply vs. CORSIA Demand', fontsize=12)
    ax2.grid(True, axis='y', color='#E0E0E0', linewidth=0.6, zorder=0)
    ax2.set_axisbelow(True)

    # Annotate the key ratios
    stratos_pct_low  = 450_000 / mand_demand_low  * 100
    stratos_pct_high = 450_000 / mand_demand_high * 100
    both_pct_low     = 1_000_000 / mand_demand_low  * 100
    both_pct_high    = 1_000_000 / mand_demand_high * 100

    ax2.text(0.50, 0.04,
             f'STRATOS alone: {stratos_pct_high:.1f}–{stratos_pct_low:.1f}% of annual CORSIA demand\n'
             f'STRATOS + Plant 2: {both_pct_high:.1f}–{both_pct_low:.1f}% of annual CORSIA demand\n'
             f'STRATOS is one of only 2 CORSIA-eligible DAC projects (May 2026)',
             transform=ax2.transAxes, ha='center', va='bottom', fontsize=8.5,
             style='italic', color=GREY,
             bbox=dict(facecolor='#F5F5F5', alpha=0.85, edgecolor='none', pad=5))

    for spine in ax2.spines.values(): spine.set_color('#BDBDBD')
    ax2.tick_params(labelsize=10)

    fig.tight_layout(rect=[0, 0.05, 1, 0.97])
    footnote(fig,
        f'STRATOS: {STRATOS_CAPACITY:,} t/yr nameplate (Carbon Engineering liquid-solvent DAC). '
        f'Phase 1 facility issue limits 2026 ramp; Phase 2 construction complete Q1 2026. '
        f'CORSIA Phase 1 (2021–2035) total: {int(CORSIA_PHASE1_LOW/1e6)}–{int(CORSIA_PHASE1_HIGH/1e6)}M t; '
        f'~98% falls in mandatory phase (2027–2035); first compliance deadline Jan 2028. '
        f'DAC credits today: {DAC_CREDITS_TODAY:,} t CORSIA-eligible (Isometric + Verra, May 2026). '
        'Sources: Fastmarkets, Sylvera, carbon-credit-pricing.md'
    )

    save(fig, '07_corsia_supply_gap.png')


if __name__ == '__main__':
    plot()
    plt.show()
