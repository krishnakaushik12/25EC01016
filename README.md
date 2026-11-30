# 25EC01016 - EC2L104 Lab

## E1: check_setup.py output
```
Python : 3.12.3
numpy : 2.5.4
pandas : 3.1.1
matplotlib: 3.11.2
```

## E2: git log --oneline --graph
```
* ca3dc49 E2: label the pandas version line in check_setup
* fdc0b4c E2: label the NumPy version line in check_setup
* fdae01b E2: label the Python version line in check_setup
* 1c71fe8 E2: add .gitignore with log and out patterns
* 9b402c0 E1: add environment check script and its terminal output
```

## E3: Branching
branch_check adds a roll-number print line and is merged into main.

## E4: Conflict resolution
I kept the branch_a version, `Drain-to-Source Voltage (V)`. It is the fully spelled-out label, so it is unambiguous for any reader of the plot, and the extra branch_b annotation added no information.

## E5: GitHub round trip
Commit hash that travelled clone -> GitHub -> original folder: `19cce4fb1db5dc5a5e15d1baa6db5b857d4fb922`

## E6: ID-VDS data summary
```
Index(['V_GS (V)', 'V_DS (V)', 'I_D (mA)'], dtype='str')
(44, 3)
       V_GS (V)   V_DS (V)   I_D (mA)
count  44.00000  44.000000  44.000000
mean    3.50000   2.500000   7.841591
std     1.13096   1.599418   7.904722
min     2.00000   0.000000   0.000000
25%     2.75000   1.000000   0.557500
50%     3.50000   2.500000   4.605000
75%     4.25000   4.000000  12.255000
max     5.00000   5.000000  24.150000
```

## E8: output resistance at highest VGS
```
Highest V_GS = 5.0 V, saturation taken as V_DS >= 2.5 V
gd (mean of np.gradient) = 1.3217 mS
gd (straight-line fit)   = 0.9509 mS
ro = 1/gd = 1.05 kOhm
```

## E9: peak transconductance
```
V_DS = 0.1 V: peak gm = 0.3800 mS at V_GS = 5.000 V
V_DS = 1.0 V: peak gm = 3.8000 mS at V_GS = 3.500 V
V_DS = 3.0 V: peak gm = 11.4000 mS at V_GS = 5.000 V
V_DS = 5.0 V: peak gm = 12.7200 mS at V_GS = 5.000 V
```

## E10: threshold voltage
```
V_DS = 0.1 V, fit window V_GS = 3.50 to 5.00 V
slope = 0.3800 mA/V, intercept = -0.5500 mA
V_GS-axis intercept = 1.447 V
V_T = 1.397 V
```

## E12: parameter calculations and model parameters
```
Cox    = 3.4531e-07 F/cm^2
phiF   = 0.3466 V
phi_ms = -0.8566 V
VT     = -0.4884 V
KP     = 1.3812e-04 A/V^2,  W/L = 22.22
Level 1 parameters: VTO = -0.4884 V, KP = 1.3812e-04, LAMBDA = 0.02
Level 3 parameters: THETA = 0.1, VMAX = 1e+07 cm/s, ETA = 0.001, KAPPA = 0.05
```

## How to run
Requires Python 3 with numpy, pandas, matplotlib and openpyxl. Run from the repository root
(add `MPLBACKEND=Agg` in front of `python3` to skip the plot windows):
- `python3 check_setup.py` : version check and test plot (E1-E3, E5)
- `python3 e6_read.py` : reads mosfet_output.csv, prints columns, shape and describe
- `python3 e7_output_char.py` : ID-VDS family, saves id_vds.png (300 dpi)
- `python3 e8_conductance.py` : gd plot (gd_vds.png) and ro in kOhm
- `python3 e9_transconductance.py` : reads mosfet_transfer.csv, ID and gm plot with peak gm, saves gm_transfer.png
- `python3 e10_threshold.py` : VT by linear extrapolation, saves vt_extraction.png
- `python3 e11_diode.py` : reads diode_iv.csv, saves diode_iv.png (350 dpi)
- `python3 e12_mosfet.py` : SPICE Level 1 and Level 3 plots, saves mosfet_level1.png and mosfet_level3.png (350 dpi)
