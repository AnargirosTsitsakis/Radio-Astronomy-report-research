# -*- coding: utf-8 -*-
# Builds ONLY the metal horn (N = 12) in a new HFSS project. No port, no boundaries, no air box, no setup.
# Run in HFSS: Tools > Run Script (Automation tab > Run Script).
import math

# ---------------- dimensions (mm, GHz) ----------------
C0    = 299.792458
F_C   = 1.5370                      # centre frequency = sqrt(1.35*1.75)
F_O   = 1.02 * F_C                  # output frequency
A_I   = 3.0 * (C0 / F_C) / (2.0 * math.pi)   # input radius, 93.13
A_O   = 104.0                       # aperture radius
N     = 12                          # slots
N_MC  = 5                           # mode-converter slots
P, W  = 20.0, 16.0                  # pitch, slot width (tooth = 4)
SIGMA = 0.45                        # first slot depth = SIGMA * lambda_c
DEEPER = 5.0                        # added to body slots 6-12 (0 = Granet & James depths)
L_WG  = 40.0                        # smooth waveguide length
WG_WALL, PLATE = 8.0, 8.0           # waveguide wall, back plate
R_BACK, R_MID, R_FRONT = 190.99, 165.9624, 169.3224   # outer radius at z = 0, 120, 240
SWEEP_DEG = 360                     # 90 = quarter model, 360 = full horn

def kappa(x):
    return math.exp(1.0 / (2.114 * x ** 1.134))

def slots():
    """Granet & James, Table 2a. Returns a list of (a_j, d_j)."""
    lc, lo = C0 / F_C, C0 / F_O
    kc, ko = 2 * math.pi / lc, 2 * math.pi / lo
    out = []
    for j in range(1, N + 1):
        a = A_I + (A_O - A_I) * (j - 1.0) / (N - 1.0)
        if j <= N_MC + 1:
            d = (SIGMA - (j - 1.0) / N_MC * (SIGMA - 0.25 * kappa(kc * a))) * lc
        else:
            d = lc / 4 * kappa(kc * a) - (j - N_MC - 1.0) / (N - N_MC - 1.0) * (
                lc / 4 * kappa(kc * A_O) - lo / 4 * kappa(ko * A_O))
        if j > N_MC:
            d += DEEPER
        out.append((a, d))
    return out

def profile():
    """Closed half-section, points (r, z)."""
    pts = [(A_I, -L_WG), (A_I, 0.0)]
    for i, (a, d) in enumerate(slots()):
        z = i * P
        if i > 0:
            pts.append((a, z))
        pts += [(a + d, z), (a + d, z + W), (a, z + W), (a, z + P)]
    r_wg = A_I + WG_WALL
    return pts + [(R_FRONT, N * P), (R_MID, 120.0), (R_BACK, 0.0), (R_BACK, -PLATE), (r_wg, -PLATE), (r_wg, -L_WG)]

def main():
    import ScriptEnv
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
    oProject = oDesktop.NewProject()
    oDesign = oProject.InsertDesign("HFSS", "Horn_N12", "DrivenModal", "")
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])
    pts = profile()
    pp = ["NAME:PolylinePoints"]
    for r, z in pts:
        pp.append(["NAME:PLPoint", "X:=", "%.4fmm" % r, "Y:=", "0mm", "Z:=", "%.4fmm" % z])
    sp = ["NAME:PolylineSegments"]
    for i in range(len(pts)):
        sp.append(["NAME:PLSegment", "SegmentType:=", "Line", "StartIndex:=", i, "NoOfPoints:=", 2])
    oEditor.CreatePolyline(
        ["NAME:PolylineParameters", "IsPolylineCovered:=", True, "IsPolylineClosed:=", True, pp, sp,
         ["NAME:PolylineXSection", "XSectionType:=", "None", "XSectionOrient:=", "Auto", "XSectionWidth:=", "0mm",
          "XSectionTopWidth:=", "0mm", "XSectionHeight:=", "0mm", "XSectionNumSegments:=", "0", "XSectionBendType:=", "Corner"]],
        ["NAME:Attributes", "Name:=", "Horn", "Flags:=", "", "Color:=", "(143 175 143)", "Transparency:=", 0.0,
         "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"aluminum\"", "SurfaceMaterialValue:=", "\"\"",
         "SolveInside:=", False, "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False])
    oEditor.SweepAroundAxis(
        ["NAME:Selections", "Selections:=", "Horn", "NewPartsModelFlag:=", "Model"],
        ["NAME:AxisSweepParameters", "DraftAngle:=", "0deg", "DraftType:=", "Round", "CheckFaceFaceIntersection:=", False,
         "SweepAxis:=", "Z", "SweepAngle:=", "%ddeg" % SWEEP_DEG, "NumOfSegments:=", "0"])
    oEditor.FitAll()

if __name__ != "build_horn_geometry_only":   # runs in HFSS, not when imported for a check
    main()
