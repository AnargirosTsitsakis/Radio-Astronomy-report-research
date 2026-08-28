# Radio Astronomy & Astrophysics Reports

Projects and reports conducted by **Anargiros Tsitsakis** in the context of Radio Astronomy, Physics, Cosmology, and related fields.

## Overview

This repository contains a collection of technical reports, theoretical analyses, and observational plans developed during my active participation in the **ASTRO Project** by the **BEAM (Beyond Earth Aristotle Missions)** student team at the **Aristotle University of Thessaloniki (AUTh)**. The project focuses on the design, development, and scientific application of Europe's first fully automated student radio telescope.

## Contents

The repository currently includes the following LaTeX reports and their compiled PDF versions:

* **L-Band Corrugated Horn Antenna Design** *(Aug 2026)*
  Theoretical design and analytical calculation of an L-band feed system for a 5-meter radio telescope targeting the 1.42 GHz neutral hydrogen (H I) line. The report focuses on HE₁₁ hybrid mode conversion, wall impedance matching through λ/4 and λ/2 corrugations, and phase-error constraints to minimize ground-noise spillover.

* **The Milky Way Rotation Curve Measurement** *(Feb – May 2026)*
  A detailed observational plan to delineate the rotational dynamics of the Milky Way. The study investigates the feasibility of mapping the galaxy using the 21 cm neutral hydrogen line with a 0.8 m dish radio telescope located at the AUTh observatory. It explores constraints such as beam smearing and system temperature impact, and concludes by adopting the Tangent Point Method for the observation.

* **System Temperature Impact on Interstellar Masers** *(Jul 2026)*
  A technical feasibility study modeling the correlation between receiver thermal noise (across a 140–360 K baseline) and detection thresholds for water (H₂O) masers at 22.235 GHz using a 5-meter radio telescope. Demonstrates the degradation in observable maser targets from 41 to 24 sources as system temperature increases.

* **Cylindrical Feeds & Waveguide Electromagnetics** *(May 2026)*
  A theoretical exploration of feed horns and cylindrical waveguides in the context of radio broadcasting. The report analyzes essential antenna metrics (Gain, VSWR, HPBW), electromagnetic wave propagation and cutoff frequencies, and examines the benefits of dual-probe configurations and 90° phase-shifted circular polarization to counteract unpredictable polarization shifts, such as Faraday rotation, in the Earth's ionosphere.

## Technologies & Tools

* **Documentation:** LaTeX (TeXLive, Overleaf)
* **Analysis & Computation:** Python, Jupyter Notebook
* **Electromagnetic Simulation:** Ansys HFSS

## Compilation Instructions

To compile the LaTeX source code into a PDF, you can use any standard LaTeX distribution (such as TeXLive or MiKTeX) or an online editor like [Overleaf](https://www.overleaf.com).

If you are using a local terminal, you can compile a file (e.g., `report.tex`) by running:

```bash
pdflatex report.tex
```

Some reports use bibliography references or multiple compilation passes to resolve cross-references correctly. In that case, run:

```bash
pdflatex report.tex
pdflatex report.tex
```

The compiled PDF (`report.pdf`) will be generated in the same directory as the source file.

## Author

**Anargiros Tsitsakis**
Undergraduate Student, Department of Electrical and Computer Engineering (ECE), Aristotle University of Thessaloniki
[GitHub](https://github.com/AnargirosTsitsakis)
