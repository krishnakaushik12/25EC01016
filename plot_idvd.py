import matplotlib.pyplot as plt

plt.plot([0, 1, 2], [0, 1, 4], marker='o')
plt.xlabel('$V_{DS}$ (V)')
plt.ylabel('$I_D$ (mA)')
plt.grid(True)
plt.show()
