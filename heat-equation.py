import yaml, numpy as np, matplotlib.pyplot as plt, os

# ----- Konfiguration einlesen -------------------------------------------------
with open('config.yaml') as f:
    cfg = yaml.safe_load(f)

N       = cfg['grid_size']
dx = dy = cfg['dx']
alpha   = cfg['alpha']
dt      = cfg['dt_factor'] * dx**2 / (4 * alpha)   # FTCS‑Stabilitätsgrenze
steps   = cfg['time_steps']
r       = cfg['circle_radius']
T0      = cfg['initial_temp']
output  = cfg.get('output_file', 'heat_solution.png')   # Dateiname, optional

# ----- Anfangsbedingungen ------------------------------------------------------
u = np.zeros((N, N))
cx, cy = N // 2, N // 2
y, x = np.ogrid[:N, :N]
mask = (x - cx)**2 + (y - cy)**2 <= r**2
u[mask] = T0

# ----- Zeitschrittintegration (explizites FTCS) -------------------------------
for _ in range(steps):
    u_new = u.copy()
    u_new[1:-1, 1:-1] = u[1:-1, 1:-1] + alpha * dt / dx**2 * (
        u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]
    )
    u = u_new          # Rand bleibt 0 → homogene Dirichlet‑BC

# ----- Plot erzeugen und als PNG speichern ------------------------------------
plt.figure(figsize=(6, 5))
plt.imshow(u, origin='lower', cmap='hot', extent=[0, N*dx, 0, N*dy])
plt.title(f'2D heat diffusion (t={steps*dt:.2f})')
plt.colorbar(label='Temperature')
plt.xlabel('x')
plt.ylabel('y')

# Ergebnis‑Verzeichnis anlegen (falls nötig) und Bild schreiben
os.makedirs(os.path.dirname(output) or '.', exist_ok=True)
plt.savefig(output, dpi=300, bbox_inches='tight')
print(f'Plot saved as {output}')
# optional: plt.show()   # nur aktivieren, wenn das Bild zusätzlich angezeigt werden soll