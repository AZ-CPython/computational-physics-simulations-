import numpy as np
import matplotlib.pyplot as plt
r0 = 1.0
L = 1.5
E = 1.2
dtau = 0.01
steps = 2500
tau = np.arange(steps) * dtau
l = np.zeros(steps)
v = np.zeros(steps)
l[0] = 10.0
r_init = np.sqrt(l[0]**2 + r0**2)
v_init = (1 - (r0**2 / r_init**2)) * (1 + (L**2 / r_init**2))
v[0] = -np.sqrt(max(0, E**2 - v_init))
def V_eff(pos):
    r = np.sqrt(pos**2 + r0**2)
    return (1 - (r0**2 / r**2)) *  (1 + (L**2 / r**2))
for i in range (steps - 1):
    dV_dl = (V_eff(l[i] + 1e-5) - V_eff(l[i] - 1e-5)) / (2e-5)
    a = -0.5 * dV_dl
    v[i + 1] = v[i] + a * dtau
    l[i + 1] = l[i] + v[i + 1] * dtau
plt.plot(tau, l, label="Traveler Path")
1 == 0
plt.axhline(0, color="red", linestyle = "--", label="Wormhole Throat(Universe Boundary)")
("Proper Time(tau)"
 "Proper Distance 1 (+ = Universe A, = Universe B)")
plt.legend()
plt.grid(True)
plt.savefig("04_wormhole_traversal.png", dpi=150)
plt.show()

    
