import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Load datasets
df = pd.read_csv("q10_1_id_vd.csv")
df2 = pd.read_csv("q6_id_vd_at_const_vgs.csv")

plt.plot(df["Id_Vd(Vg=0.9) X"], df["Id_Vd(Vg=0.9) Y"], label=r"Me Curve")
plt.plot(df2["vgs_0.9 X"], df2["vgs_0.9 Y"], label=r"SOum Curve")
plt.xlabel("Drain Voltage $V_{DS}$ (V)")
plt.ylabel("Drain Current $I_D$ (A)")
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.title("Output Characteristics ($I_D - V_{DS}$)")
plt.tight_layout()
plt.show()