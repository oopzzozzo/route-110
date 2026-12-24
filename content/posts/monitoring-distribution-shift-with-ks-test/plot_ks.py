"""
Plot before/after distributions next to their CDFs, marking either the
one-sided Kolmogorov-Smirnov statistic D (largest vertical CDF gap in one
direction) or the Wasserstein distance (area between the CDFs).

The curves are illustrative, not real data. They approximate the hand-drawn
ones in the `distribution-shift` post.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

OUT = Path(__file__).parent
plt.rcParams["font.size"] = 15

BLUE, RED, GREEN, ORANGE = "#2d70b3", "#c74440", "#388c46", "#c8690a"
DASH = (0, (4, 2))  # "before" is dashed on top, so overlaps show both lines
INK, GRID = "#333333", "#e3e3e3"


def bell(x, height, mean, sd):
    return height * np.exp(-((x - mean) ** 2) / (2 * sd**2))


def shipping_fee(x, free, cvs, high):
    """Free shipping at 0, convenience-store pickup at 40, bulky goods ~100."""
    return bell(x, free, 0, 2) + bell(x, cvs, 40, 2) + bell(x, high, 100, 10)


def new_axes(x, xlabel):
    fig, ax = plt.subplots(figsize=(5.2, 4.4), layout="constrained")
    ax.set_xlim(x[0] - 0.02 * (x[-1] - x[0]), x[-1])
    ax.set_xlabel(xlabel)
    ax.grid(color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / name, dpi=160)
    plt.close(fig)


def plot_pair(name, x, before, after, color, xlabel, direction,
              metric="ks"):
    """direction: +1 if the shift of interest moves values down (CDF rises),
    -1 if it moves values up (CDF falls)."""
    fig, ax = new_axes(x, xlabel)
    ax.plot(x, before, color=BLUE, lw=2, ls=DASH, zorder=2.5, label="before")
    ax.plot(x, after, color=color, lw=2, label="after")
    ax.set_ylim(bottom=0)
    ax.legend(frameon=False, loc="upper right")
    save(fig, f"{name}-distribution.png")

    cdf_before = np.cumsum(before) / before.sum()
    cdf_after = np.cumsum(after) / after.sum()
    gap = direction * (cdf_after - cdf_before)
    # The gap is often a plateau; mark its middle.
    i = int(np.median(np.flatnonzero(gap >= gap.max() * 0.999)))
    d = gap[i]

    fig, ax = new_axes(x, xlabel)
    ax.plot(x, cdf_before, color=BLUE, lw=2, ls=DASH, zorder=2.5)
    ax.plot(x, cdf_after, color=color, lw=2)
    ax.set_ylim(0, 1.04)
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    if metric == "ks":
        value = d
        ax.vlines(x[i], *sorted((cdf_before[i], cdf_after[i])), color=INK, lw=3, zorder=3)
        ax.annotate(
            f"D ≈ {d:.3f}",
            xy=(x[i], min(cdf_before[i], cdf_after[i])),
            xytext=(x[i] + 0.08 * (x[-1] - x[0]), (cdf_before[i] + cdf_after[i]) / 2 - 0.2),
            color=INK,
            arrowprops=dict(arrowstyle="->", color=INK, lw=1.2),
        )
    else:
        # The area is a thin sliver at full scale, so zoom in on the top.
        value = np.abs(cdf_after - cdf_before).sum() * (x[1] - x[0])
        zoom = ax.inset_axes([0.44, 0.38, 0.54, 0.4])
        zoom.fill_between(x, cdf_before, cdf_after, color=color, alpha=0.3, lw=0)
        zoom.plot(x, cdf_before, color=BLUE, lw=2, ls=DASH, zorder=2.5)
        zoom.plot(x, cdf_after, color=color, lw=2)
        zoom.set_xlim(25, 100)
        zoom.set_ylim(0.96, 1.003)
        zoom.set_xticks([])
        zoom.set_yticks([0.96, 0.98, 1])
        zoom.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        zoom.tick_params(labelsize=11)
        zoom.text(0.6, 0.35, f"area ≈ {value:.2f}%", color=INK,
                  transform=zoom.transAxes, ha="center")
        ax.indicate_inset_zoom(zoom, edgecolor=INK)
    save(fig, f"{name}-cdf.png")
    print(f"{name}: {metric}={value:.4f}")


fee = np.linspace(0, 150, 15001)
normal_fee = shipping_fee(fee, 140, 40, 4)
fee_label = "fee (TWD)"
plot_pair("fee-undercharge", fee, normal_fee, shipping_fee(fee, 160, 30, 4),
          RED, fee_label, direction=1)
plot_pair("fee-undercharge-promo", fee, normal_fee, shipping_fee(fee, 160, 30, 5),
          RED, fee_label, direction=1)

bandwidth = np.linspace(0, 100, 10001)
usual = bell(bandwidth, 89, 19.5, 4.7)
machine_label = "bandwidth (%)"
plot_pair("bandwidth-many", bandwidth, usual, bell(bandwidth, 79, 21, 5.1),
          GREEN, machine_label, direction=-1)
plot_pair("bandwidth-few", bandwidth, usual,
          bell(bandwidth, 88, 19.5, 4.7) + bell(bandwidth, 2, 95, 2),
          ORANGE, machine_label, direction=-1,
          metric="wasserstein")
