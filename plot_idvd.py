import matplotlib.pyplot as plt

plt.plot([0, 1, 2], [0, 1, 4], marker='o')
plt.xlabel('Drain-to-Source Voltage (V)')
plt.ylabel('$I_D$ (mA)')
plt.grid(True)
plt.show()
