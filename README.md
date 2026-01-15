# 3D Laplacian Visualization for PIC Simulations

This project provides a specialized tool for analyzing the **curvature** of velocity distribution functions ($f(v)$) within Particle-In-Cell simulations. 

## 🧪 Physics Context
In plasma physics, the Laplacian of the distribution function, $\nabla_v^2 f$, is a critical term for understanding:
* **Diffusion Processes:** It is the core of the diffusion term in the Fokker-Planck equation.
* **Collisional Relaxation:** It identifies regions where the distribution is deviating from a Maxwellian equilibrium.
* **Numerical Noise:** In PIC codes, high-frequency "spikes" in the Laplacian can indicate regions where the particle count per cell is too low.

## 🧮 Mathematical Implementation
The tool calculates the numerical Laplacian using a second-order finite difference scheme on both uniform and non-uniform velocity grids:

$$\nabla^2 f = \frac{\partial^2 f}{\partial v_x^2} + \frac{\partial^2 f}{\partial v_y^2} + \frac{\partial^2 f}{\partial v_z^2}$$

For non-uniform grids, the code utilizes `numpy.gradient` which accounts for the varying distance ($\Delta v$) between grid points, preventing artificial diffusion errors.



## 🚀 Features
- **Non-Uniform Grid Support:** Accurately handles grids that are refined near $v=0$.
- **LaTeX Annotations:** Plot titles and labels are rendered in publication-quality math font.
- **Interactive 3D View:** Built-in support for camera rotation to inspect "holes" in the distribution curvature.
- **Color Mapping:** Uses the `RdBu_r` (Red-Blue) divergent colormap to clearly distinguish between convex and concave regions of the distribution.

## 🛠️ Usage
1. Ensure you have the dependencies: `pip install numpy matplotlib`
2. Run the analyzer: `python laplacian_viz.py`
