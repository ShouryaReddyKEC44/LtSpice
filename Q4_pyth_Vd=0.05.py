import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Load datasets
df1 = pd.read_csv("Q2_0.05.txt", sep="\t")  # Linear regime (VDS = 0.05V)
df2 = pd.read_csv("Q4_U=0_0.05.txt", sep="\t")   # Saturation regime (VDS = 1.1V)
df3 = pd.read_csv("Q4_Vsat.txt", sep="\t")


fig, ax1 = plt.subplots(1, figsize=(7, 5))

# ==============================================================================
# SUBPLOT 1: LINEAR SCALE (ID vs VG with Extrapolations)
# ==============================================================================
ax1.plot(df1['V1'], np.abs(df1['Id(M1)']), label='$V_{DS} = 0.05\\text{ V}$ No Change', color='tab:blue', linewidth=2)
ax1.plot(df2['V1'], np.abs(df2['Id(M1)']), label='$V_{DS} = 0.05\\text{ V}$ UA = UB = 0', color='tab:red', linewidth=2)
ax1.plot(df3['V1'], np.abs(df3['Id(M1)']), label='$V_{DS} = 0.05\\text{ V}$ Vsat*100', color='tab:green', linewidth=2)

ax1.set_xlabel('Gate Voltage $V_G$ (V)', fontsize=12)
ax1.set_ylabel('Drain Current $I_D$ (A)', fontsize=12)
ax1.set_title('Linear $I_D - V_G$', fontsize=13)
ax1.set_ylim(bottom=0)
ax1.legend(loc='best', fontsize=8, frameon=True)
ax1.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.show()
