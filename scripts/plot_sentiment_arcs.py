"""Plot the VADER and RoBERTa chapter scores for Jane Eyre on one axis."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID, BASE = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
SERIES = [("vader", "VADER", "#257de0"), ("roberta", "RoBERTa", "#f47230")]

with open(ROOT / "outputs" / "jane_eyre_sentiment.csv", newline="") as f:
    rows = list(csv.DictReader(f))
chapters = [int(r["chapter"]) for r in rows]

fig, ax = plt.subplots(figsize=(10, 4.4))
ax.axhline(0, color=BASE, linewidth=1, zorder=1)
for key, label, colour in SERIES:
    y = [float(r[key]) for r in rows]
    ax.plot(chapters, y, color=colour, linewidth=2, solid_capstyle="round",
            solid_joinstyle="round", zorder=3)
    ax.plot(chapters[-1], y[-1], "o", color=colour, markersize=8,
            markeredgecolor="white", markeredgewidth=2, zorder=4)
    ax.annotate(label, (chapters[-1], y[-1]), xytext=(10, 0),
                textcoords="offset points", va="center", color=INK, fontsize=11)

ax.annotate("Ch. 27: Jane leaves\nRochester", (27, -0.281), xytext=(29.2, -0.33),
            va="center", color=INK, fontsize=9.5,
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8, shrinkB=4))
ax.annotate("Ch. 2: the red room", (2, -0.327), xytext=(4.2, -0.36),
            va="center", color=INK, fontsize=9.5,
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8, shrinkB=4))

ax.set_xlim(0.5, 38.5)
ax.set_ylim(-0.42, 0.7)
ax.set_xticks([1, 5, 10, 15, 20, 25, 30, 35, 38])
ax.set_xlabel("Chapter", color=MUTED)
ax.set_ylabel("Mean paragraph sentiment (−1 to 1)", color=MUTED)
ax.set_title("Emotional arc of Jane Eyre, by chapter", loc="left", color=INK,
             fontsize=13, pad=12)
ax.grid(axis="y", color=GRID, linewidth=1)
ax.set_axisbelow(True)
ax.tick_params(colors=MUTED, length=0)
for side in ax.spines.values():
    side.set_visible(False)
fig.tight_layout()
fig.savefig(ROOT / "outputs" / "figures" / "jane_eyre_arcs.png", dpi=160, facecolor="white")
