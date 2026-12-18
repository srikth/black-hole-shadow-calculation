# Kerr Black Hole Shadow Simulation

## Overview
A computational astrophysics project investigating the shadow geometry of rotating Kerr black holes through numerical calculations based on general relativity.

The simulation explores how black hole angular momentum and observer inclination influence the apparent shape, size, and displacement of the black hole shadow.

## Objectives
- Calculate prograde and retrograde equatorial photon-orbit radii.
- Determine critical impact parameters.
- Simulate Kerr shadow boundaries.
- Investigate shadow deformation across different spin parameters.
- Analyze the influence of observer inclination.

## Methodology
The Kerr black hole shadow is calculated using photon-orbit parameters and their corresponding celestial coordinates.

The simulations use geometrized units:

G = c = M = 1

The celestial coordinates are calculated using:

α = -ξ / sin(θ₀)

β² = η + a² cos²(θ₀) - ξ² cot²(θ₀)

where ξ and η are conserved quantities associated with photon motion, and θ₀ is the observer inclination.

## Tools and Technologies
- Python
- NumPy
- Matplotlib
- General Relativity
- Kerr Spacetime Geometry
- Numerical Visualization

## Results
The simulations demonstrate:
- Spin-dependent shadow deformation.
- Changes in shadow asymmetry.
- Inclination-dependent shadow geometry.
- Differences between slowly rotating and near-extremal Kerr black holes.

## Execution

```bash
pip install numpy matplotlib
python kerr_shadow.py
```

## Future Work
- Relativistic ray tracing.
- Photon-ring analysis.
- Gravitational lensing.
- Comparison with black hole imaging observations.
