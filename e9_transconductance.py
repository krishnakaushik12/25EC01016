import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

dft = pd.read_csv('mosfet_transfer.csv')   # columns: V_DS (V), V_GS (V), I_D (mA)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

for v_ds, g in dft.groupby('V_DS (V)'):
    g = g.sort_values('V_GS (V)')
    vgs = g['V_GS (V)'].to_numpy()
    i_d = g['I_D (mA)'].to_numpy()
    gm = np.gradient(i_d, vgs)

    ax[0].plot(vgs, i_d, linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')
    line, = ax[1].plot(vgs, gm, linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')

    k = np.argmax(gm)                       # peak gm
    ax[1].plot(vgs[k], gm[k], marker='*', markersize=14, color=line.get_color(),
               markeredgecolor='k')
    ax[1].annotate(f'{vgs[k]:.2f} V', (vgs[k], gm[k]),
                   textcoords='offset points', xytext=(-10, 8), fontsize=9)
    print(f'V_DS = {v_ds} V: peak gm = {gm[k]:.4f} mS at V_GS = {vgs[k]:.3f} V')

ax[0].set_title('Transfer characteristics', fontweight='bold')
ax[0].set_xlabel('$V_{GS}$ (V)'); ax[0].set_ylabel('$I_D$ (mA)')
ax[1].set_title('Transconductance $g_m = dI_D/dV_{GS}$', fontweight='bold')
ax[1].set_xlabel('$V_{GS}$ (V)'); ax[1].set_ylabel('$g_m$ (mS)')

for a in ax:
    a.grid(True, linestyle='--', alpha=0.6)
    a.legend(fontsize=9)

plt.tight_layout()
plt.savefig('gm_transfer.png', dpi=300)
plt.show()
