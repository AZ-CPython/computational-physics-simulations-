import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(0,4 * np.pi, 500)
y = np.sin(x) * np.exp(-0.15 * x)
plt.plot(x,y)
plt.title("Damped Wave Test")
plt.grid(True)
plt.show()