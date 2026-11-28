import numpy as np
import matplotlib.pyplot as plt
dt = 0.01
steps = 2000
t = np.arange(steps) * dt
wA = 50.0
wB = 1.0
eps = 0.0
eps = 0.25
psi_A = np.zeros(steps, dtype=complex)
psi_B = np.zeros(steps, dtype=complex)
psi_A[0] = 1.0 + 0j
psi_B[0] = 0.0 + 0j
for i in range (steps - 1):
    dpsi_A = 1j * wA * psi_A[i] - 1j * eps * psi_B[i]
    dpsi_B = 1j * wB * psi_B[i] - 1j * eps * psi_A[i]
    psi_A[i + 1] = psi_A[i] = dpsi_A * dt
    psi_B[i + 1] = psi_B[i] = dpsi_B * dt
P_A = np.abs(psi_A)**2
P_B = np.abs(psi_B)**2
plt.plot(t, P_A, label ="UniverseA")
plt.plot(t, P_B, label ="UniverseB")
plt.legend()
plt.grid(True)
plt.savefig("03_coupled_universe.png", dpi=150)
plt.show()