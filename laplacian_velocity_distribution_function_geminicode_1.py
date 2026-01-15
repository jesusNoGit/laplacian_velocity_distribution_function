import numpy as np
import matplotlib.pyplot as plt

# 1. Setup Grid (Non-uniform example)
v_linear = np.linspace(-3, 3, 100)
# This creates a slight non-uniformity for the demo
v_coords = np.sign(v_linear) * (np.abs(v_linear)**1.1) 

vx, vy = np.meshgrid(v_coords, v_coords)
f = np.exp(-(vx**2 + vy**2))

# 2. Calculate Laplacian
# Passing the coordinate array handles the non-uniform spacing automatically
grad_x, grad_y = np.gradient(f, v_coords, v_coords)
d2f_dvx2 = np.gradient(grad_x, v_coords, axis=1)
d2f_dvy2 = np.gradient(grad_y, v_coords, axis=0)
laplacian = d2f_dvx2 + d2f_dvy2

# 3. Visualization
fig = plt.figure(num='PIC Simulation Analysis', figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the surface
surf = ax.plot_surface(vx, vy, laplacian, cmap='RdBu_r', edgecolor='none', alpha=0.9)

# Adding the Formula to the Title using LaTeX
ax.set_title(r'Non-Uniform PIC Grid: $\nabla^2 f = \frac{\partial^2 f}{\partial v_x^2} + \frac{\partial^2 f}{\partial v_y^2}$', 
             fontsize=16, pad=20)

# Adding the Finite Difference formula as a "legend" or text box
formula_text = (r'$\mathrm{Laplacian\ Approximation:}$' + '\n' +
                r'$\nabla^2 f \approx \sum \frac{f_{i+1} - 2f_i + f_{i-1}}{\Delta v^2}$')

# Place text box on the plot (loc 2 is top left)
fig.text(0.15, 0.8, formula_text, fontsize=12, bbox=dict(facecolor='white', alpha=0.7))

ax.set_xlabel('$V_x$')
ax.set_ylabel('$V_y$')
ax.set_zlabel('$\nabla^2 f$')
fig.colorbar(surf, shrink=0.5, aspect=10, label='Value')

plt.show()

#print("grrrrrrrr")
#made with gemini