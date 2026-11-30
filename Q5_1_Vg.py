
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("Q5_1_Vg_pyt.txt", sep=r"\s+")


def extract_vth(group):
    group = group.sort_values("V1").copy()

    vg = group["V1"].to_numpy()
    id_abs = np.abs(group["Id(M1)"].to_numpy())

    gm = np.gradient(id_abs, vg)

    idx = np.argmax(gm)
    gm_max = gm[idx]
    v_max = vg[idx]
    id_max_gm = id_abs[idx]

    vth = v_max - id_max_gm / gm_max

    ion = np.max(id_abs)
    ioff = id_abs[np.argmin(vg)]

    x_line = np.linspace(vth, v_max + 0.2, 100)
    y_line = gm_max * (x_line - vth)

    return vth, ion, ioff, x_line, y_line


fig, ax = plt.subplots(figsize=(10, 6))

for vth0, group in df.groupby("Vth0"):
    vth, ion, ioff, x_line, y_line = extract_vth(group)

    ax.plot(
        group["V1"],
        np.abs(group["Id(M1)"]),
        linewidth=2,
        label=(
            f"Vth0={vth0} V | "
            f"Vth={vth:.3f} V | "
            f"Ion={ion:.2e} A | "
            f"Ioff={ioff:.2e} A"
        )
    )

    ax.plot(
        x_line,
        y_line,
        linestyle="--",
        linewidth=1.5,
    )

    print(
        f"Vth0={vth0} V -> "
        f"Vth={vth:.4f} V | "
        f"Ion={ion:.2e} A | "
        f"Ioff={ioff:.2e} A"
    )

ax.set_xlabel("Gate Voltage $V_{GS}$ (V)", fontsize=12)
ax.set_ylabel("Drain Current $|I_D|$ (A)", fontsize=12)
ax.set_title(
    "MOSFET Transfer Characteristics with Linear Extrapolation",
    fontsize=13
)

ax.set_ylim(bottom=0)
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend(fontsize=8, loc="best")
plt.tight_layout()

plt.savefig("id_vg_extrapolation.png", dpi=300)
plt.show()
