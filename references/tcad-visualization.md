# TCAD visualization — V2.0

## Data and conditions
Record simulator/version, geometry, implant dose (cm^-2), energy (keV), tilt/twist and crystal orientation, active versus chemical doping, temperature, bias, avalanche model and parameter source, mesh and time-step settings. Specify cutline location, depth origin/direction, field magnitude versus component, and 2D current normalization or AreaFactor. Never infer absent units.

## Plots
- Doping: positive donor and acceptor concentrations on log axes; signed net doping on linear/symlog axes. Distinguish active and chemical profiles.
- IV/CV: label signed voltage or reverse-bias magnitude; document leakage-current absolute value if used and breakdown criterion.
- Field: linear depth and V/cm or kV/cm; compare same bias and coordinates. Retain native nodes when assessing mesh convergence.
- Transient: signed current versus time; preserve negative tails; state readout boundary conditions, excitation, and integration interval. Compare normalized shapes separately from absolute signals.
- Gain: baseline-subtracted signed integrated charge LGAD/PIN with matched conditions and full collection window. Peak current ratio is not charge gain.
- Avalanche: electron/hole coefficients (cm^-1), generation rate (cm^-3 s^-1), and spatial or spatiotemporal integration with appropriate geometry normalization.

## Okuto–Crowell and mesh convergence
A common fixed-temperature Okuto–Crowell form is alpha(E)=a E exp[-(b/E)^2]. Check actual Sentaurus parameters, temperature dependence, model exponent and driving force before evaluating; the displayed electric-field component need not be the model's driving force. For this form, d ln(alpha)/d ln(E)=1+2(b/E)^2. The electron-only local multiplication approximation is M=exp(integral alpha_n ds); it neglects hole feedback and is not a general LGAD gain formula. Compare both carrier ionization coefficients and actual generation rather than inferring gain from the maximum field alone.

Keep geometry, doping, physical model, bias and excitation fixed when changing mesh. Compare at least three resolutions if feasible; report local node spacing, peak field, effective ionization width, ionization integral, breakdown criterion, collected charge, pulse FWHM and time-step convergence. Verify mapped doping and 2D edge/hotspot regions. Coarse mesh can over- or underestimate gain; broadening is a hypothesis until supported by actual data. Piecewise constant bin sketches are explanatory, not a representation of a specific solver discretization. A negative transient tail is not automatically evidence of excess avalanche; check weighting field, displacement current, circuit and baseline.

## Geometry
Use GDS/KLayout or deterministic geometric code for true layouts. Show overall device, unit cell and junction detail with locator frames, common layer legend and units. Mark schematic geometry Not to scale. Preserve actual layer identities and project color mapping. Implant channeling illustrations should distinguish crystalline channels from ion-atom collisions and avoid depicting 7 degrees as universally optimal; consult implant model, orientation and process settings.

## Reproducibility
Keep raw exports, plotting scripts and conditions together. Do not silently interpolate, smooth, rebin or discard nodes. For comparison on a common grid, state interpolation and retain native-data plots. Inspect each exported figure at intended size.
