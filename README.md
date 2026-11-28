# Computational Physics & Quantum Multiverse Simulations

A collection of numerical physics simulations implemented in Python using **NumPy** and **Matplotlib**, exploring classical dissipative dynamics and coupled quantum state evolution.

---

## Study 1: Coupled Many-Worlds State Evolution & Rabi Resonance
* **Date:** November 27, 2026
* **Source Code:** `03_coupled_universes.py`
* **Objective:** Investigate the mathematical conditions under which probability amplitude transfers between two coupled quantum branches ($\psi_A$ and $\psi_B$) governed by linear Schrödinger dynamics with an inter-branch coupling parameter ($\varepsilon$).
* **Governing Equations:**
  $$\frac{d\psi_A}{dt} = -i\omega_A\psi_A - i\varepsilon\psi_B, \qquad \frac{d\psi_B}{dt} = -i\omega_B\psi_B - i\varepsilon\psi_A$$
* **Key Findings:**
  1. **Probability Conservation Invariant:** Because total system probability remains conserved ($P_A(t) + P_B(t) = 1$), any crossover between branches occurs strictly along the $P = 0.5$ threshold.
  2. **Resonance & Detuning Suppression:** At resonance ($\omega_A = \omega_B = 1.0$), complete probability transfer ($P_B = 1.0$) occurs periodically. Introducing frequency detuning ($\Delta\omega = |\omega_A - \omega_B|$) suppresses peak transfer amplitude; once $\Delta\omega > 2\varepsilon$, $P_B$ remains below $0.5$ and branch crossover ceases entirely.

![Coupled Universes Resonance Plot](03_coupled_universes.png)

---

## Study 2: Projectile Trajectory Modeling Under Quadratic Aerodynamic Drag
* **Date:** November 27, 2026
* **Source Code:** `02_projectile_drag.py`
* **Objective:** Quantify range reduction and trajectory asymmetry introduced by velocity-squared air resistance compared to an analytical vacuum model.
* **Numerical Method:** First-order Euler time integration ($\Delta t = 0.01\text{ s}$) applied to coupled 2D equations of motion for a spherical projectile ($m = 0.145\text{ kg}$, $r = 0.037\text{ m}$, $C_d = 0.47$, $\rho = 1.225\text{ kg/m}^3$, $v_0 = 40\text{ m/s}$, $\theta = 45^\circ$).
* **Key Findings:**
  * Quadratic aerodynamic drag reduces horizontal range by ~42% relative to the vacuum solution and breaks parabolic symmetry, producing a steeper terminal descent angle.

![Projectile Air Drag Plot](02_projectile_drag.png)

---

## Tools & Environment
* **Language:** Python 3
* **Libraries:** NumPy, Matplotlib
