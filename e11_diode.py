import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('diode_iv.csv')
print(df.columns)

T_UNIT = 'K'          # change to 'C' if the data is in degrees Celsius

# Auto-detect the layout. Adjust these three names if the guess is wrong.
cols = list(df.columns)
t_col = next((c for c in cols if c.strip().lower().startswith('t')), None)
v_col = next((c for c in cols if c.strip().lower().startswith('v')), cols[0])
i_col = next((c for c in cols if c.strip().lower().startswith('i')), None)

plt.figure(1, figsize=(10, 6))
if t_col is not None:                       # long format: one row per (T, V)
    for t, g in df.groupby(t_col):
        g = g.sort_values(v_col)
        g = g[g[i_col] > 0]
        plt.semilogy(g[v_col], g[i_col], marker='o', markersize=3, linewidth=2,
                     label=f'T = {t} {T_UNIT}')
else:                                       # wide format: V column + one column per temperature
    for c in cols:
        if c == v_col:
            continue
        g = df[[v_col, c]].sort_values(v_col)
        g = g[g[c] > 0]
        plt.semilogy(g[v_col], g[c], marker='o', markersize=3, linewidth=2,
                     label=f'{c}')

plt.title('Diode I-V Characteristics at Different Temperatures',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Diode Voltage, $V$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Diode Current, $I$ (A)', fontsize=12, labelpad=10)
plt.legend(title='Ambient temperature', loc='upper left')
plt.grid(True, which='both', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('diode_iv.png', dpi=350)
plt.show()
