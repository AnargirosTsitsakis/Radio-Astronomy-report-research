# L-band corrugated horn for a 5 m student radio telescope

A 12-slot aluminium corrugated feed horn for the 5 m, prime-focus (f/D = 0.4) radio telescope of Project ASTRO, BEAM student team, Aristotle University of Thessaloniki. It covers 1.35–1.75 GHz: the 1.420 GHz neutral hydrogen line and the four OH lines at 1.612, 1.665, 1.667 and 1.720 GHz.

**Status: simulation only.** The horn has not been built or measured. This is the electromagnetic design, not a set of manufacturing drawings.

<img src="figures/horn_cutaway.png" width="420" alt="CAD model of the horn with one quarter removed, showing the 12 slots">

## Why this horn

The dish sees its feed out to 64°. Power that misses the dish lands on warm ground and adds noise. At 1.42 GHz the simulations give:

| | Open circular waveguide, 80 mm radius | This horn |
|---|---|---|
| Power that misses the dish | 18.9 % | **9.8 %** |
| Aperture efficiency | 69.4 % | 69.6 % |

Aperture efficiency is the same, so the gain is in noise. With an assumed receiver temperature of 50–80 K and ground at 150–300 K, A_eff/T_sys improves by 14–32 %. That range depends on the assumptions; no receiver exists yet. The waveguide is simulated with an ideal TE11 excitation.

## Design

![Cross-section with dimensions in mm](figures/horn_section.png)

| | |
|---|---|
| Input / aperture radius | 93.13 / 104.0 mm |
| Slots | 12 (5 in the mode converter), pitch 20 mm, width 16 mm, tooth 4 mm |
| Slot depths, input to aperture | 87.77, 81.37, 74.94, 68.47, 61.97, 60.44, 60.16, 59.87, 59.59, 59.32, 59.04, 58.76 mm |
| Length / largest diameter | 280 / 382 mm |
| Mass | about 15.3 kg |

The starting point is the procedure of Granet and James [1]. The aperture radius was then selected by simulation for the wide 64° dish angle, and the seven body slots were made 5 mm deeper. In an earlier 20-slot version, that change removed sharp reflection peaks at the bottom of the band: worst S11 over 1.35–1.45 GHz went from −5.2 to −23.1 dB. The same comparison has not been run for the 12-slot horn.

## Results

![S11 of the final horn, and the effect of body-slot depth](figures/s11.png)

![Radiation patterns at three frequencies](figures/patterns.png)

| GHz | S11 (dB) | Level at 64°, E / 45° / H (dB) | Power on the dish | Aperture efficiency | Cross-pol. within 64° (dB) |
|---|---|---|---|---|---|
| 1.350 | −20.8 | −9.8 / −11.7 / −13.9 | 88.8 % | 69.8 % | −22.4 |
| 1.420 | −23.6 | −10.6 / −12.6 / −14.7 | 90.2 % | 69.6 % | −21.5 |
| 1.537 | −34.7 | −11.3 / −13.6 / −15.9 | 92.2 % | 69.5 % | −21.9 |
| 1.612 | −36.8 | −11.8 / −14.1 / −16.4 | 93.4 % | 69.2 % | −22.4 |
| 1.665 | −37.3 | −12.4 / −14.6 / −16.9 | 94.3 % | 68.9 % | −22.6 |
| 1.720 | −37.2 | −13.2 / −15.3 / −17.3 | 95.3 % | 68.5 % | −23.0 |
| 1.750 | −38.8 | −13.9 / −15.7 / −17.4 | 95.8 % | 68.2 % | −23.0 |

Efficiencies leave out blockage, struts, surface errors and ohmic loss.

## Does it survive ordinary workshop errors?

| Error, one at a time | Band simulated (GHz) | Worst S11 (dB) |
|---|---|---|
| Slot depth ±0.5 mm | 1.35–1.45 | −21.0 |
| Tooth thickness ±0.5 mm | 1.35–1.45 | −21.7 |
| Rings offset sideways, alternating ±1.0 mm | 1.35–1.75 | −21.4 |
| 0.2 mm open gap at all 24 joints | 1.35–1.75 | −21.8 |

None of these worsens S11 by more than the spread between equivalent models (about 1 dB). Open gaps do change the beam: the E-plane narrows from 63° to 52° at 1.537 GHz, so the rings should be clamped tightly.

![S11 with errors, and beamwidth against gap size](figures/tolerances.png)

## How it was simulated

Ansys HFSS 2027 R1, quarter model with symmetry planes, one ideal TE11 port mode, 1 MHz discrete sweep. Against finer-mesh, full 360° and separately set-up models, the results agree to about 0.6 dB in S11, 0.35 dB in the level at 64° and 1 dB in cross-polarisation.

## Limits

- One solver, no measurement.
- Errors were applied one at a time, and ring offset in one direction only.
- The TE21 mode can propagate in the input waveguide above 1.565 GHz and TM01 above 1.232 GHz. The single-mode port does not model what a real transition or misaligned rings could excite.
- Cross-polarisation is about −22 dB and the E- and H-plane patterns differ by about 4 dB at the dish edge.

## Files

- `cad/horn.step`: full horn, millimetres
- `scripts/build_horn_hfss.py`: builds the geometry inside HFSS (Tools > Run Script)
- `scripts/feed_metrics.py`: recomputes the tables above from `data/`, except the error table and mass
- `scripts/make_figures.py`: redraws the three charts
- `data/`: S11 and complex far fields exported from HFSS

```bash
cd scripts
pip install -r requirements.txt
python feed_metrics.py
python make_figures.py
```

## Author and acknowledgement

Anargyros Tsitsakis, School of Electrical and Computer Engineering, Aristotle University of Thessaloniki.

Claude (Anthropic) was used to write simulation-automation and analysis code, when the simulation process was long and needed of small changes in the model, run simulations designed and instructed by the author ,save the files for future simulation plots and draft this page.

## Reference

[1] C. Granet and G. L. James, "Design of corrugated horns: a primer," *IEEE Antennas and Propagation Magazine*, vol. 47, no. 2, pp. 76–84, April 2005, doi:10.1109/MAP.2005.1487785. A corrected Table 2 was published in vol. 47, no. 4, p. 98, 2005.
