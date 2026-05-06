"""
Simulation 8: LOE Competitive Window
Models the revenue opportunity from licensing Nexus/ruthless-operations to other
Permian operators, and the NPV cost of delaying the productization decision.

Key question: given the LOE floor arrives Q3-Q4 2026 and productization takes
18-24 months, how much revenue is forfeited for each month of decision delay?

Sources: configurations/loe-7-autonomous-operator.md,
         factors/permian-loe.md
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save, footnote, GREEN, BLUE, GREY, ORANGE, RED, AMBER

# ── Assumptions ───────────────────────────────────────────────────────────────
LOE_FLOOR_YEAR      = 2026 + 9/12    # Q3 2026 (~September): floor publicly demonstrated
PRODUCTIZATION_MONTHS = 20           # mid-point of 18-24 month range

# Once the floor is demonstrated publicly, competitors notice and begin their own
# productization effort. Their product is ready competitor_lead_months later.
# Oxy's "exclusive window" = period from Oxy launch to competitor product arrival.
COMPETITOR_NOTICE_LAG_MONTHS = 9    # months after floor demo before competitor starts
COMPETITOR_LEAD_MONTHS       = 24   # months for competitor to build comparable product

# Client model: mid-sized Permian operator
CLIENT_BOE_DAY = 100_000            # BOE/day (representative mid-sized operator)

# Revenue scenarios (annual per client; from configurations/loe-7-autonomous-operator.md)
SCENARIOS = [
    # (clients, $/BOE, label, color)
    (5,  0.20, 'Conservative: 5 clients × $0.20/BOE SaaS',  BLUE),
    (10, 0.35, 'Base: 10 clients × $0.35/BOE SaaS',         GREEN),
    (20, 0.50, 'Aggressive: 20 clients × $0.50/BOE SaaS',   ORANGE),
]

DISCOUNT_RATE = 0.10

# Decision delay scenarios (months from today, May 2026)
DELAY_MONTHS = [0, 6, 12, 18, 24, 30]
DELAY_LABELS = ['Start now\n(May 2026)', '+6 mo\n(Nov 2026)',
                '+12 mo\n(May 2027)', '+18 mo\n(Nov 2027)',
                '+24 mo\n(May 2028)', '+30 mo\n(Nov 2028)']

REFERENCE_YEAR = 2026.0 + 5/12   # May 2026

# ── Calculations ──────────────────────────────────────────────────────────────
def launch_year(delay_months: float) -> float:
    """Year Oxy's product is ready = reference + decision delay + productization."""
    return REFERENCE_YEAR + (delay_months + PRODUCTIZATION_MONTHS) / 12

def competitor_ready_year() -> float:
    """Year first competitor product is deployable (independent of Oxy's launch)."""
    return LOE_FLOOR_YEAR + COMPETITOR_NOTICE_LAG_MONTHS / 12 + COMPETITOR_LEAD_MONTHS / 12

def window_years(delay_months: float) -> float:
    """Length of exclusive revenue window in years."""
    ly = launch_year(delay_months)
    cr = competitor_ready_year()
    return max(0.0, cr - ly)

def annual_revenue(clients: int, price_per_boe: float) -> float:
    """Annual revenue in $M from external Nexus licensing."""
    return clients * CLIENT_BOE_DAY * 365 * price_per_boe / 1e6

def npv_revenue(delay_months: float, clients: int, price_per_boe: float) -> float:
    """NPV of exclusive-window revenue, discounted to May 2026 at 10%."""
    wl = window_years(delay_months)
    if wl <= 0:
        return 0.0
    ar = annual_revenue(clients, price_per_boe)
    ly = launch_year(delay_months)
    years_to_launch = ly - REFERENCE_YEAR
    # PV of annuity at launch, discounted back to today
    pv_at_launch = ar * (1 - (1 + DISCOUNT_RATE) ** (-wl)) / DISCOUNT_RATE
    return pv_at_launch / (1 + DISCOUNT_RATE) ** years_to_launch

# ── Plot ──────────────────────────────────────────────────────────────────────
def plot():
    comp_ready = competitor_ready_year()   # fixed competitor arrival

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('LOE Competitive Window: Cost of Delaying Nexus Productization',
                 fontsize=14, fontweight='bold', y=0.99)

    # ── Left panel: Gantt-style timeline ─────────────────────────────────────
    ax1.set_xlim(2026, 2032)
    ax1.set_ylim(-0.6, len(DELAY_MONTHS) - 0.4)
    ax1.set_xlabel('Year', fontsize=12)
    ax1.set_title('Revenue Window by Decision Delay Scenario', fontsize=12)
    ax1.grid(True, axis='x', color='#E0E0E0', linewidth=0.6, zorder=0)
    ax1.set_axisbelow(True)

    bar_h = 0.45

    for i, (delay, dlabel) in enumerate(zip(DELAY_MONTHS, DELAY_LABELS)):
        start_yr = REFERENCE_YEAR + delay / 12
        ly       = launch_year(delay)
        wl       = window_years(delay)

        # Productization period (gray)
        ax1.broken_barh([(start_yr, ly - start_yr)], (i - bar_h/2, bar_h),
                        facecolors=GREY, alpha=0.55, zorder=2)
        ax1.text((start_yr + ly) / 2, i, 'Productization',
                 ha='center', va='center', fontsize=7.5, color='white',
                 fontweight='bold')

        # Exclusive revenue window (green, or absent)
        if wl > 0.05:
            ax1.broken_barh([(ly, wl)], (i - bar_h/2, bar_h),
                            facecolors=GREEN, alpha=0.75, zorder=2)
            ax1.text(ly + wl / 2, i,
                     f'{wl*12:.0f} mo\nexclusive',
                     ha='center', va='center', fontsize=7.5,
                     color='white', fontweight='bold')
        else:
            ax1.text(ly + 0.05, i, 'Window closed',
                     ha='left', va='center', fontsize=8, color=RED,
                     fontweight='bold')

        # Scenario label on y-axis
        ax1.text(2025.98, i, dlabel, ha='right', va='center',
                 fontsize=8.5, color='#333333')

    # Competitor arrival line
    ax1.axvline(comp_ready, color=RED, linewidth=2, linestyle='--', zorder=4)
    ax1.text(comp_ready + 0.05, len(DELAY_MONTHS) - 0.2,
             f'Competitor ready\n({comp_ready:.1f})',
             fontsize=9, color=RED, va='top')

    # LOE floor demonstration line
    ax1.axvline(LOE_FLOOR_YEAR, color=AMBER, linewidth=1.5, linestyle=':', zorder=3)
    ax1.text(LOE_FLOOR_YEAR + 0.05, -0.5,
             'LOE floor\ndemonstrated\n(Q3 2026)',
             fontsize=8, color=AMBER, va='bottom')

    ax1.set_yticks([])
    ax1.set_xticks([2026, 2027, 2028, 2029, 2030, 2031, 2032])
    for spine in ax1.spines.values(): spine.set_color('#BDBDBD')

    legend_patches = [
        mpatches.Patch(color=GREY, alpha=0.6, label='Productization period (18-24 mo)'),
        mpatches.Patch(color=GREEN, alpha=0.75, label='Exclusive revenue window'),
        plt.Line2D([0], [0], color=RED, linewidth=2, linestyle='--',
                   label='Competitor product arrives'),
    ]
    ax1.legend(handles=legend_patches, fontsize=8.5, loc='lower right')

    # ── Right panel: NPV vs. delay ────────────────────────────────────────────
    delay_range = np.linspace(0, 36, 200)
    ax2.set_xlabel('Decision delay (months from May 2026)', fontsize=12)
    ax2.set_ylabel('NPV of exclusive-window revenue ($M)', fontsize=12)
    ax2.set_title('Revenue Foregone by Decision Delay', fontsize=12)
    ax2.grid(True, color='#E0E0E0', linewidth=0.6, zorder=0)
    ax2.set_axisbelow(True)

    for clients, price, label, color in SCENARIOS:
        npvs = [npv_revenue(d, clients, price) for d in delay_range]
        ax2.plot(delay_range, npvs, color=color, linewidth=2.5, label=label, zorder=3)

        # Mark the base case discrete delays
        for dm in DELAY_MONTHS:
            v = npv_revenue(dm, clients, price)
            ax2.scatter([dm], [v], s=50, color=color, zorder=4)

    # Mark cliff: where window_years → 0
    max_delay_for_window = (comp_ready - REFERENCE_YEAR) * 12 - PRODUCTIZATION_MONTHS
    if 0 < max_delay_for_window < 36:
        ax2.axvline(max_delay_for_window, color=RED, linewidth=1.5,
                    linestyle='--', alpha=0.7, zorder=5)
        ax2.text(max_delay_for_window + 0.5,
                 npv_revenue(0, 20, 0.50) * 0.08,
                 f'Window closes\n({max_delay_for_window:.0f} mo delay)',
                 fontsize=8.5, color=RED, va='bottom')

    # Base case revenue (no delay) annotation
    base_npv = npv_revenue(0, 10, 0.35)
    ax2.annotate(f'Start now (base):\n${base_npv:.0f}M NPV',
                 xy=(0, base_npv),
                 xytext=(4, base_npv * 0.88),
                 fontsize=8.5, color=GREEN,
                 arrowprops=dict(arrowstyle='->', color=GREEN, lw=1.2))

    ax2.legend(fontsize=9, loc='upper right')
    ax2.set_xlim(0, 36)
    ax2.set_ylim(bottom=0)
    ax2.set_xticks([0, 6, 12, 18, 24, 30, 36])
    ax2.xaxis.set_minor_locator(plt.MultipleLocator(3))
    for spine in ax2.spines.values(): spine.set_color('#BDBDBD')

    fig.tight_layout(rect=[0, 0.05, 1, 0.97])
    footnote(fig,
        f'Revenue = clients × {CLIENT_BOE_DAY:,} BOE/day × 365 × $/BOE licensing fee. '
        f'Productization lead time: {PRODUCTIZATION_MONTHS} months (mid-point of 18-24 month range). '
        f'Competitor ready: LOE floor demonstrated Q3 2026 + {COMPETITOR_NOTICE_LAG_MONTHS} mo notice + '
        f'{COMPETITOR_LEAD_MONTHS} mo competitor productization = {comp_ready:.1f}. '
        f'NPV discounted at {DISCOUNT_RATE*100:.0f}% to May 2026. '
        'Excludes gain-share model and non-Permian Basin operators; both would extend addressable market. '
        'Sources: configurations/loe-7-autonomous-operator.md, factors/permian-loe.md'
    )

    save(fig, '08_loe_competitive_window.png')


if __name__ == '__main__':
    plot()
    plt.show()
