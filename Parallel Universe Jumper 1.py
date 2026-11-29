import numpy as np
import matplotlib.pyplot as plt
import hashlib
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%&*?"
def catalog_planet(temp_c, soil_ph, precip_cm, gravity_g, id_length=12):
    raw_data = f"{temp_c:.2f} | {soil_ph:.2f} | {precip_cm:.1f} | {gravity_g:.3f}"
    digest = hashlib.sha256(raw_data.encode()).hexdigest()

    planet_id = ""
    for i in range(id_length):
        chunk = int(digest[i*2 : i*2 + 2], 16)
        planet_id += ALPHABET[chunk % len(ALPHABET)]

    omega_target = 1.0 + 0.4 * (gravity_g - 1.0) + 0.01 * (temp_c - 15.0)
    return {
        "id": planet_id,
        "temp": temp_c,
        "ph": soil_ph,
        "precip": precip_cm,
        "gravity": gravity_g,
        "omega": omega_target
    }

def evaluate_jump(planet, catalog_size=10000, tuner_precision=0.98, eps=0.25):
    keyspace = len(ALPHABET) ** len(planet["id"])
    p_address = np.exp(-(catalog_size * (catalog_size - 1)) / (2.0 * keyspace))
    omega_tuner = planet["omega"] * tuner_precision
    delta_omega = abs(omega_tuner - planet["omega"])
    p_resonance = (eps**2) / (eps**2 + (delta_omega / 2.0)**2)
    temp_penalty = ((planet["temp"] - 15.0) / 25.0) ** 2
    grav_penalty = ((planet["gravity"] - 1.0) / 0.4) ** 2
    ph_penalty = ((planet["ph"] - 6.8) / 2.0) ** 2
    p_landing = np.exp(-(temp_penalty + grav_penalty + ph_penalty))

    p_total = p_address * p_resonance * p_landing
    return p_address, p_resonance, p_landing, p_total


target = catalog_planet(temp_c=18.5, soil_ph=6.7, precip_cm=95.0, gravity_g=1.02, id_length=12)
pa, pr, pl, pt = evaluate_jump(target, tuner_precision=0.98)

print(f"Sticky-Note Planet ID: {target['id']}")
print(f"Address Lock: {pa*100:.4f}% | Resonance Lock: {pr*100:.1f}% | Safe Landing: {pl*100:.1f}%")
print(f"TOTAL JUMP & SURVIVAL LIKELIHOOD: {pt*100:.1f}%")


np.random.seed(42)
temps = np.random.normal(15.0, 22.0, 1000)
phs = np.random.normal(6.8, 1.5, 1000)
precips = np.random.uniform(10.0, 250.0, 1000)
gravs = np.random.normal(1.0, 0.35, 1000)

totals = []
for i in range(1000):
    # Cataloger safety filter: only issue Sticky-Note IDs for habitable worlds!
    if 10.0 <= temps[i] <= 25.0 and 0.85 <= gravs[i] <= 1.15 and 6.0 <= phs[i] <= 7.5:
        p = catalog_planet(temps[i], phs[i], precips[i], gravs[i], id_length=12)
        _, _, _, p_tot = evaluate_jump(p, tuner_precision=0.98)
        totals.append(p_tot * 100)

print(f"Habitable planets approved for Sticky Notes: {len(totals)} out of 1000")
print(f"Average Jump & Survival Likelihood (Filtered): {np.mean(totals):.1f}%")

plt.figure(figsize=(8, 5))
plt.hist(totals, bins=30, color="teal", edgecolor="black", alpha=0.8)
plt.xlabel("Total Jump & Landing Likelihood (%)")
plt.ylabel("Number of Parallel Planets")
plt.title("Multiverse Jump & Survival Distribution (1,000 Cataloged Worlds)")
plt.grid(True, alpha=0.3)
plt.savefig("07_multiverse_address_tuner.png", dpi=150)
plt.show()
