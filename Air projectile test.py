import numpy as np
import matplotlib.pyplot as plt
g = 9.81
m = 0.145
r = 0.037
rho = 1.225
Cd = 0.47
A = np.pi * r**2
c = 0.5 * rho * Cd * A
v0 = 40.0
theta = np.radians(45)
t_flight = 2 * v0 * np.sin(theta) / g
t = np.linspace(0, t_flight, 500)
x_ideal = v0 * np.cos(theta) * t
y_ideal = v0 * np.sin(theta) * t - 0.5 * g * t**2
dt = 0.01
x_drag = [0.0]
y_drag = [0.0]
vx = v0 * np.cos(theta)
vy = v0 * np.sin(theta)
while y_drag[-1] >= 0:
    v = np.sqrt(vx**2 + vy**2)
    ax = -(c / m) * v * vx
    ay = -g -(c / m) * v * vy
    vx += ax * dt
    vy += ay * dt
    x_drag.append(x_drag[-1] + vx * dt)
    y_drag.append(y_drag[-1] + vy * dt)
plt.plot(x_ideal, y_ideal, "--", label="IdealVaccume")
plt.plot(x_drag, y_drag, label="With Quadratic Air Drag")
("Horizontal Distance (m)", "Height (m)")
plt.ylim(bottom=0)
plt.legend()
plt.grid(True)
plt.savefig("02_projectile_drag.png", dpi=150)
plt.show()