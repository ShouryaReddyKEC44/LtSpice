import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Load datasets
df = pd.read_csv("Q6_Vg.txt", sep="\t")
df2 = pd.read_csv("q5_vd_0.4.csv")

plt.plot(df["V1"], df["Id(M1)"], label=r"Ltspice Curve")
plt.plot(df2["Vg"], df2["Id"], label=r"TCAD Curve")
plt.xlabel("Gate Voltage $V_{GS}$ (V)")
plt.ylabel("Drain Current $I_D$ (A)")
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.title("Output Characteristics ($I_D - V_{GS}$)")
plt.tight_layout()
plt.show()