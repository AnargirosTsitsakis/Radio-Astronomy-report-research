"""Feed metrics on a 5 m, f/D = 0.4 prime-focus dish, from the far-field files in ../data.

Run:  python feed_metrics.py        Needs: numpy
Blockage, struts, surface errors and ohmic loss are not included.
"""
import csv
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"
C0 = 299792458.0
THETA_C = 2 * np.arctan(1 / (4 * 0.4))          # dish half-angle, 64.0 deg
TH = np.radians(np.arange(181.0))


def integrate(y, x):
    return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2) if not np.iscomplexobj(y) \
        else complex(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)


def load(name):
    """{freq: (phis, co[phi, theta], cross[phi, theta])}, Ludwig-3 complex fields."""
    rows = {}
    with open(DATA / name) as fh:
        for r in csv.DictReader(fh):
            rows.setdefault(float(r["freq_GHz"]), []).append([float(v) for v in list(r.values())[1:]])
    out = {}
    for f, a in rows.items():
        a = np.array(a)
        phis = np.unique(a[:, 0])
        co = np.zeros((len(phis), 181), complex)
        cx = co.copy()
        i, j = np.searchsorted(phis, a[:, 0]), a[:, 1].astype(int)
        co[i, j], cx[i, j] = a[:, 2] + 1j * a[:, 3], a[:, 4] + 1j * a[:, 5]
        out[f] = (phis, co, cx)
    return out


def efficiencies(co, cx, f_ghz):
    """Spillover and aperture efficiency (feed axial position optimised)."""
    dphi = 2 * np.pi / len(co)
    power = (abs(co) ** 2 + abs(cx) ** 2).sum(0) * dphi * np.sin(TH)
    total = integrate(power, TH)
    fine = np.linspace(0, THETA_C, 2001)
    spill = integrate(np.interp(fine, TH, power), fine) / total
    mean_co, k = co.sum(0) * dphi, 2 * np.pi * f_ghz * 1e9 / C0
    best = 0.0
    for dz in np.arange(-0.4, 0.4001, 0.002):
        g = mean_co * np.exp(1j * k * dz * np.cos(TH))
        g = np.interp(fine, TH, g.real) + 1j * np.interp(fine, TH, g.imag)
        best = max(best, abs(integrate(g * np.tan(fine / 2), fine)) ** 2)
    return spill, best / (np.tan(THETA_C / 2) ** 2 * np.pi * total)


def cut_db(phis, field, ref, phi):
    i = int(np.where(phis == phi)[0][0])
    return 20 * np.log10(np.maximum(abs(field[i]) / abs(ref), 1e-9))


def hpbw(db):
    return 2 * float(np.interp(3.0103, -db[:80], np.arange(80)))


def cos2_check():
    """Feed with power pattern cos^2(theta): numerical against closed form."""
    co = np.tile(np.where(np.arange(181) < 90, np.cos(TH), 0), (24, 1)).astype(complex)
    t = THETA_C / 2
    return efficiencies(co, 0 * co, 1.537)[1], 24 * (np.sin(t) ** 2 + np.log(np.cos(t))) ** 2 / np.tan(t) ** 2


if __name__ == "__main__":
    print("cos^2 check, numerical / closed form: %.4f / %.4f" % cos2_check())
    with open(DATA / "s11_final_N12.csv") as fh:
        s11 = {round(float(r["freq_GHz"]), 3): float(r["S11_dB"]) for r in csv.DictReader(fh)}
    print("GHz    S11    taper E/45/H at 64 deg   spill  aperture  X-pol")
    horn = load("pattern_final_N12.csv")
    for f, (ph, co, cx) in sorted(horn.items()):
        ref = co[0, 0]
        t = [cut_db(ph, co, ref, p)[64] for p in (0, 45, 90)]
        sp, ap = efficiencies(co, cx, f)
        x = 20 * np.log10(abs(cx[:, :65]).max() / abs(ref))
        print("%.3f  %.1f  %.1f / %.1f / %.1f   %.1f %%  %.1f %%  %.1f" % (f, s11[round(f, 3)], *t, 100 * sp, 100 * ap, x))
    _, co, cx = horn[1.42]
    sh, ah = efficiencies(co, cx, 1.42)
    _, co, cx = load("pattern_open_waveguide_1p42.csv")[1.42]
    sw, aw = efficiencies(co, cx, 1.42)
    print("\n1.42 GHz, open waveguide: spill %.1f %%, aperture %.1f %%" % (100 * sw, 100 * aw))
    print("A_eff/T_sys of horn vs waveguide, assumed T_sys = T_rx + 8 K + (1 - spill) T_ground:")
    for trx in (50, 80):
        for tg in (150, 300):
            r = (ah / (trx + 8 + (1 - sh) * tg)) / (aw / (trx + 8 + (1 - sw) * tg))
            print("  T_rx %d K, T_ground %d K: %+.0f %%" % (trx, tg, 100 * (r - 1)))
    print("\nE-plane / H-plane HPBW at 1.537 GHz against open gaps at every ring joint:")
    for g in ("0p0", "0p1", "0p2"):
        ph, co, _ = load("pattern_gap_%smm_1p537.csv" % g)[1.537]
        print("  %s mm: %.0f / %.0f deg" % (g.replace("p", "."), *(hpbw(cut_db(ph, co, co[0, 0], p)) for p in (0, 90))))
