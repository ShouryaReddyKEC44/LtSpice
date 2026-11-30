
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("Q5_1_Vg_pyt.txt", sep=r"\s+")


# 2. Extract Vth, Ion, Ioff, and tangent for each Vth0 group
def extract_vth(group):
    group = group.sort_values("V1").copy()

    vg = group["V1"].to_numpy()
    id_abs = np.abs(group["Id(M1)"].to_numpy())

    # Transconductance gm = dId/dVg
    gm = np.gradient(id_abs, vg)

    # Maximum gm point
    idx = np.argmax(gm)
    gm_max = gm[idx]
    v_max = vg[idx]
    id_max_gm = id_abs[idx]

    # Threshold voltage from tangent extrapolation
    vth = v_max - id_max_gm / gm_max

    # ON and OFF currents
    ion = np.max(id_abs)
    ioff = id_abs[np.argmin(vg)]

    # Tangent line
    x_line = np.linspace(vth, v_max + 0.2, 100)
    y_line = gm_max * (x_line - vth)

    return vth, ion, ioff, x_line, y_line


# 3. Plot each Vth0 group with its own extrapolation
fig, ax = plt.subplots(figsize=(10, 6))

for vth0, group in df.groupby("Vth0"):
    vth, ion, ioff, x_line, y_line = extract_vth(group)

    # Original transfer curve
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

    # Linear extrapolation for this group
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

# 4. Formatting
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
