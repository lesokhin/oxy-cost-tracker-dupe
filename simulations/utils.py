"""Shared utilities for Oxy cost model simulations."""

import os
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

# ── Palette ───────────────────────────────────────────────────────────────────
GREEN  = '#2E7D32'
AMBER  = '#F9A825'
ORANGE = '#EF6C00'
RED    = '#C62828'
BLUE   = '#1565C0'
GREY   = '#546E7A'

SCENARIO_COLORS = [BLUE, GREEN, ORANGE, RED]

# ── Figure setup ──────────────────────────────────────────────────────────────
def figure(title, figsize=(11, 7)):
    fig, ax = plt.subplots(figsize=figsize)
    fig.suptitle(title, fontsize=14, fontweight='bold', y=0.99)
    ax.grid(True, color='#E0E0E0', linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=11)
    for spine in ax.spines.values():
        spine.set_color('#BDBDBD')
    return fig, ax

def hline(ax, y, label, style='--', **kw):
    opts = dict(color=GREY, linestyle=style, linewidth=1.4, alpha=0.85)
    opts.update(kw)
    ax.axhline(y, **opts)
    xlim = ax.get_xlim()
    ax.text(xlim[1], y, f'  {label}', va='center', fontsize=9, color=GREY,
            clip_on=False)

def vline(ax, x, label, style='--', **kw):
    opts = dict(color=GREY, linestyle=style, linewidth=1.4, alpha=0.85)
    opts.update(kw)
    ax.axvline(x, **opts)
    ylim = ax.get_ylim()
    ax.text(x, ylim[1] * 1.01, label, ha='center', fontsize=9, color=GREY,
            clip_on=False)

def footnote(fig, text):
    fig.text(0.12, 0.005, text, fontsize=8, color='#9E9E9E',
             wrap=True, ha='left')

# ── Save ──────────────────────────────────────────────────────────────────────
def save(fig, name):
    out = os.path.join(os.path.dirname(__file__), 'output')
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, name)
    fig.savefig(path, dpi=150, bbox_inches='tight')
    print(f"Saved: {path}")
    plt.close(fig)
