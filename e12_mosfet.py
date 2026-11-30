import numpy as np
import matplotlib.pyplot as plt

# ---------------- Given data (CGS units, cm) ----------------
q = 1.602e-19; kT = 0.02585; ni = 1.5e10        # C, V at 300 K, cm^-3
e0 = 8.854e-14; eox = 3.9 * e0; esi = 11.7 * e0  # F/cm
tox = 10e-7; NA = 1e16; QF = 1e12 * q            # cm, cm^-3, C/cm^2
W = 4e-4; L = 0.18e-4                            # cm
mu = 400.0                                       # cm^2/Vs
phi_m = 4.1; chi = 4.05; Eg = 1.12               # eV

# ---------------- Derived parameters ----------------
Cox = eox / tox
phiF = kT * np.log(NA / ni)
phi_ms = phi_m - (chi + Eg / 2 + phiF)
Qdep = np.sqrt(2 * esi * q * NA * 2 * phiF)
VT = phi_ms - QF / Cox + 2 * phiF + Qdep / Cox
KP = mu * Cox

print(f'Cox    = {Cox:.4e} F/cm^2')
print(f'phiF   = {phiF:.4f} V')
print(f'phi_ms = {phi_ms:.4f} V')
print(f'VT     = {VT:.4f} V')
print(f'KP     = {KP:.4e} A/V^2,  W/L = {W / L:.2f}')

vds = np.linspace(0, 4, 400)
vgs_list = [1, 2, 3]

# ---------------- (a) SPICE Level 1 ----------------
LAMBDA = 0.02                                    # 1/V
print(f'Level 1 parameters: VTO = {VT:.4f} V, KP = {KP:.4e}, LAMBDA = {LAMBDA}')

def level1(vg, vd):
    vgt = vg - VT
    triode = KP * (W / L) * (vgt * vd - vd**2 / 2)
    sat = 0.5 * KP * (W / L) * vgt**2
    return np.where(vd < vgt, triode, sat) * (1 + LAMBDA * vd)

# ---------------- (b) SPICE Level 3 (simplified) ----------------
THETA = 0.1        # 1/V     mobility degradation
VMAX = 1e7         # cm/s    carrier saturation velocity
ETA = 1e-3         # -       static feedback (DIBL)
KAPPA = 0.05       # -       saturation-field / channel-length-modulation factor
print(f'Level 3 parameters: THETA = {THETA}, VMAX = {VMAX:g} cm/s, ETA = {ETA}, KAPPA = {KAPPA}')

def level3(vg, vd):
    sigma = ETA * 8.15e-22 / ((Cox * 1e4) * (L * 1e-2)**3)   # SI units
    vth = VT - sigma * vd
    vgt = np.clip(vg - vth, 0, None)
    mu_eff = mu / (1 + THETA * vgt)
    vc = VMAX * L / mu_eff
    vdsat = (vgt + vc) - np.sqrt(vgt**2 + vc**2)
    vde = np.minimum(vd, vdsat)
    beta = mu_eff * Cox * W / L
    ids = beta * (vgt - vde / 2) * vde / (1 + vde / vc)
    dL = np.minimum(KAPPA * 1e-4 * np.sqrt(np.clip(vd - vdsat, 0, None)), 0.5 * L)
    return ids * np.where(vd > vdsat, L / (L - dL), 1.0)

for fn, name, fig_no, fname in [(level1, 'SPICE Level 1', 1, 'mosfet_level1.png'),
                                (level3, 'SPICE Level 3', 2, 'mosfet_level3.png')]:
    plt.figure(fig_no, figsize=(10, 6))
    for vg in vgs_list:
        plt.plot(vds, fn(vg, vds) * 1e3, linewidth=2, label=f'$V_{{GS}}$ = {vg} V')
    plt.title(f'n-MOSFET Output Characteristics ({name}), W/L = 4 µm / 0.18 µm',
              fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
    plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
    plt.legend(title='Gate-Source Voltage', loc='upper left')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(fname, dpi=350)
plt.show()
