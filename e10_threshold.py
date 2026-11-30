import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

dft = pd.read_csv('mosfet_transfer.csv')

# linear extrapolation is done on the lowest-VDS curve (linear region)
v_ds = dft['V_DS (V)'].min()
g = dft[dft['V_DS (V)'] == v_ds].sort_values('V_GS (V)')
vgs = g['V_GS (V)'].to_numpy()
i_d = g['I_D (mA)'].to_numpy()

gm = np.gradient(i_d, vgs)
k = np.argmax(gm)                           # point of maximum slope
lo, hi = max(k - 3, 0), min(k + 4, len(vgs))
slope, intercept = np.polyfit(vgs[lo:hi], i_d[lo:hi], 1)   # ID = slope*VGS + intercept

vg_axis = -intercept / slope                # VGS at which the fitted line hits ID = 0
v_t = vg_axis - v_ds / 2                    # correction for the small drain bias

x = np.linspace(vg_axis, vgs.max(), 50)
plt.figure(1, figsize=(10, 6))
plt.plot(vgs, i_d, marker='o', linewidth=2, label=f'$I_D$ data ($V_{{DS}}$ = {v_ds} V)')
plt.plot(x, slope * x + intercept, 'r--', linewidth=2, label='Linear extrapolation')
plt.plot(vg_axis, 0, 'ks', markersize=9, label=f'$V_T$ = {v_t:.3f} V')
plt.title('Threshold Voltage by Linear Extrapolation',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Gate-to-Source Voltage, $V_{GS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.ylim(bottom=min(0, i_d.min()) - 0.05)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('vt_extraction.png', dpi=300)

print(f'V_DS = {v_ds} V, fit window V_GS = {vgs[lo]:.2f} to {vgs[hi-1]:.2f} V')
print(f'slope = {slope:.4f} mA/V, intercept = {intercept:.4f} mA')
print(f'V_GS-axis intercept = {vg_axis:.3f} V')
print(f'V_T = {v_t:.3f} V')
plt.show()
