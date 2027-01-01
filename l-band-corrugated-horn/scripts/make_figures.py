"""Draws the figures in ../figures from ../data.  Run: python make_figures.py   Needs: numpy, matplotlib"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from feed_metrics import DATA, cut_db, hpbw, load

OUT = DATA.parent / "figures"
BLUE, ORANGE, AQUA, INK, MUTED = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e6e6e6", "grid.linewidth": 0.6, "axes.axisbelow": True, "lines.linewidth": 2,
                     "legend.frameon": False, "axes.titlelocation": "left", "axes.titlesize": 11, "axes.edgecolor": MUTED})


def s11(name):
    return np.loadtxt(DATA / name, delimiter=",", skiprows=1).T


def save(fig, name):
    fig.savefig(OUT / name, dpi=160)
    plt.close(fig)


fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained", sharey=True)
a.axvspan(1.35, 1.75, color="#f3f3f3", lw=0)
a.plot(*s11("s11_final_N12.csv"), color=BLUE)
for f, t in ((1.4204, "HI"), (1.612, "OH"), (1.666, "OH"), (1.720, "OH")):
    a.axvline(f, color=MUTED, lw=0.8, ls=":")
    a.text(f, -2, t, ha="center", va="top", color=MUTED, fontsize=9, bbox=dict(fc="w", ec="none", pad=1))
a.set(xlim=(1.25, 1.75), ylim=(-50, 0), xlabel="Frequency (GHz)", ylabel="|S11| (dB)", title="Final horn, 12 slots (shaded: design band)")
for n, c, t in (("minus5mm", ORANGE, "5 mm shallower"), ("nominal", AQUA, "starting depth"), ("plus5mm", BLUE, "5 mm deeper")):
    b.plot(*s11("s11_N20_body_slots_%s.csv" % n), color=c, label=t)
b.set(xlim=(1.35, 1.45), xlabel="Frequency (GHz)", title="Earlier 20-slot version: body-slot depth")
b.legend(loc="lower center", ncol=3, fontsize=8.5, columnspacing=1)
save(fig, "s11.png")

horn = load("pattern_final_N12.csv")
fig, ax = plt.subplots(1, 3, figsize=(10, 3.9), sharey=True, layout="constrained")
for q, f in zip(ax, (1.42, 1.537, 1.72)):
    ph, co, cx = horn[f]
    for p, c, t in ((0, BLUE, "E-plane"), (45, AQUA, "45° plane"), (90, ORANGE, "H-plane")):
        q.plot(cut_db(ph, co, co[0, 0], p), color=c, label=t)
    q.plot(cut_db(ph, cx, co[0, 0], 45), color=INK, lw=1.3, ls="--", label="cross-pol., 45° plane")
    q.axvline(64, color=MUTED, lw=0.8, ls=":")
    q.text(67, -1, "dish edge, 64°", color=MUTED, fontsize=8.5, va="top")
    q.set(xlim=(0, 180), ylim=(-50, 1), xticks=(0, 45, 90, 135, 180), xlabel="θ (deg)", title="%.3f GHz" % f)
ax[0].set_ylabel("Normalised pattern (dB)")
fig.legend(*ax[0].get_legend_handles_labels(), ncol=4, loc="outside upper center")
save(fig, "patterns.png")

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained", width_ratios=(1.5, 1))
for n, c, t in (("s11_final_N12", BLUE, "nominal"), ("s11_open_gaps_0p2mm", ORANGE, "0.2 mm open gaps"), ("s11_ring_offset_1mm", AQUA, "±1 mm ring offset")):
    a.plot(*s11(n + ".csv"), color=c, label=t, lw=1.6)
a.set(xlim=(1.35, 1.75), ylim=(-60, 0), xlabel="Frequency (GHz)", ylabel="|S11| (dB)", title="S11 stays below −20 dB")
a.legend(loc="upper right")
w = []
for g in ("0p0", "0p1", "0p2"):
    ph, co, _ = load("pattern_gap_%smm_1p537.csv" % g)[1.537]
    w.append([hpbw(cut_db(ph, co, co[0, 0], p)) for p in (0, 90)])
for i, (c, t) in enumerate(((BLUE, "E-plane"), (ORANGE, "H-plane"))):
    y = [v[i] for v in w]
    b.plot((0, 0.1, 0.2), y, "o-", color=c, ms=8, label=t)
    for x, v in zip((0, 0.1, 0.2), y):
        b.annotate("%.0f°" % v, (x, v), (0, 9 if i == 0 else -17), textcoords="offset points", ha="center", color=INK)
b.set(xlim=(-0.02, 0.22), ylim=(40, 70), xticks=(0, 0.1, 0.2), xlabel="Open gap at every ring joint (mm)", ylabel="Half-power beamwidth (deg)", title="Open gaps narrow the E-plane, 1.537 GHz")
b.legend(loc="lower left")
save(fig, "tolerances.png")
