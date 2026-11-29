import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier

# 1. PHYSICS ENGINE: Morris-Thorne Wormhole Geodesic Test
def V_eff(pos, L, r0=1.0):
    r = np.sqrt(pos**2 + r0**2)
    return (1.0 - (r0**2 / r**2)) * (1.0 + (L**2 / r**2))
dtau = 0.01
steps = 5000
def test_crossing(E, L, r0=1.0, dtau=0.02, steps=1500):
    pos = 10.0
    v_init = V_eff(pos, L, r0)
    if E**2 <= v_init:
        return 0

    vel = -np.sqrt(E**2 - v_init)

    for _ in range(steps):
        dV_dl = (V_eff(pos + 1e-5, L, r0) - V_eff(pos - 1e-5, L, r0)) / (2e-5)
        vel = vel - 0.5 * dV_dl * dtau
        pos = pos + vel * dtau
        if pos < 0:
            return 1

    return 0

# 2. SEED THE AI: Run 20 Random Scout Universes
np.random.seed(42)
X_tested = []
y_tested = []

for _ in range(20):
    E_rand = np.random.uniform(0.5, 3.0)
    L_rand = np.random.uniform(0.0, 3.0)
    X_tested.append([E_rand, L_rand])
    y_tested.append(test_crossing(E_rand, L_rand))

# 3. BUILD FAST 40x40 CANDIDATE UNIVERSE GRID (1,600 Universes)
E_grid = np.linspace(0.5, 3.0, 40)
L_grid = np.linspace(0.0, 3.0, 40)
LL, EE = np.meshgrid(L_grid, E_grid)
candidates = np.column_stack([EE.ravel(), LL.ravel()])

# 4. ACTIVE LEARNING CURIOSITY LOOP (5 Rounds x 10 Most Uncertain Points)
for round_num in range(5):
    ai_model = RandomForestClassifier(n_estimators=25, random_state=42)
    ai_model.fit(X_tested, y_tested)

    probs = ai_model.predict_proba(candidates)[:, 1]
    uncertainty = 1.0 - np.abs(probs - 0.5) * 2.0

    uncertain_indices = np.argsort(uncertainty)[-10:]
    for idx in uncertain_indices:
        E_next, L_next = candidates[idx]
        X_tested.append([E_next, L_next])
        y_tested.append(test_crossing(E_next, L_next))

    print(f"Round {round_num + 1}/5 complete...")

# 5. CALCULATE PERCENTAGES & FINAL MAP
ai_model.fit(X_tested, y_tested)
final_probs = ai_model.predict_proba(candidates)[:, 1].reshape(40, 40)

X_tested = np.array(X_tested)
y_tested = np.array(y_tested)

crossed_pct = np.mean(y_tested) * 100
blocked_pct = 100 - crossed_pct
grid_crossed_pct = np.mean(final_probs > 0.5) * 100

print(f"Tested Universes (70 total): {crossed_pct:.1f}% Crossed | {blocked_pct:.1f}% Blocked")
print(f"Estimated Across All 1,600 Universes: {grid_crossed_pct:.1f}% Crossed | {100 - grid_crossed_pct:.1f}% Blocked")

# 6. PLOT THE AI'S DISCOVERED PHASE BOUNDARY
plt.figure(figsize=(8, 6))
plt.imshow(final_probs, origin="lower", aspect="auto",
           extent=[0.0, 3.0, 0.5, 3.0], cmap="coolwarm", alpha=0.85)
plt.colorbar(label="AI Predicted Crossing Probability")

plt.scatter(X_tested[:20, 1], X_tested[:20, 0], color="black", s=25, label="Initial 20 Random Scouts")
plt.scatter(X_tested[20:, 1], X_tested[20:, 0], color="yellow", edgecolors="black", s=30, label="50 AI Curiosity Queries")

plt.xlabel("Angular Momentum (L)")
plt.ylabel("Traveler Energy (E)")
plt.title(f"AI Wormhole Explorer ({grid_crossed_pct:.1f}% Traversable)")
plt.legend(loc="lower right")
plt.grid(True, alpha=0.3)
plt.savefig("05_ai_wormhole_explorer.png", dpi=150)
plt.show()

