import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('mosfet_output.csv')

# ---- second figure: gd = dID/dVDS (mA/V = mS) ----
plt.figure(2, figsize=(10, 6))
for v_gs, group in df.groupby('V_GS (V)'):
    group = group.sort_values('V_DS (V)')
    v_ds = group['V_DS (V)'].to_numpy()
    i_d = group['I_D (mA)'].to_numpy()
    gd = np.gradient(i_d, v_ds)
    plt.plot(v_ds, gd, marker='s', linestyle='--', linewidth=2,
             label=f'$V_{{GS}}$ = {v_gs} V')

plt.title('MOSFET Differential Output Conductance ($g_d = dI_D/dV_{DS}$)',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper right')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('gd_vds.png', dpi=300)

# ---- ro = 1/gd in saturation at the highest VGS ----
SAT_START = 2.5      # V: start of the flat saturation region; adjust after viewing gd_vds.png
vg_max = df['V_GS (V)'].max()
g = df[df['V_GS (V)'] == vg_max].sort_values('V_DS (V)')
sat = g[g['V_DS (V)'] >= SAT_START]

gd_mean = np.gradient(g['I_D (mA)'].to_numpy(), g['V_DS (V)'].to_numpy())[(g['V_DS (V)'] >= SAT_START).to_numpy()].mean()
slope, _ = np.polyfit(sat['V_DS (V)'], sat['I_D (mA)'], 1)   # mA/V = mS, less noisy

print(f'Highest V_GS = {vg_max} V, saturation taken as V_DS >= {SAT_START} V')
print(f'gd (mean of np.gradient) = {gd_mean:.4f} mS')
print(f'gd (straight-line fit)   = {slope:.4f} mS')
if slope > 0:
    print(f'ro = 1/gd = {1/slope:.2f} kOhm')       # 1/mS = kOhm
else:
    print('Fitted gd <= 0 (noise); choose a different SAT_START')
plt.show()
