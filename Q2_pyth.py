import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Load datasets
df1 = pd.read_csv("Q2_0.05.txt", sep="\t")  # Linear regime (VDS = 0.05V)
df2 = pd.read_csv("Q2_1.1.txt", sep="\t")   # Saturation regime (VDS = 1.1V)

# Helper function to extract Vth via Linear Extrapolation (Id vs Vg)
def extract_vth(df):
    id_abs = np.abs(df['Id(M1)'])
    gm = np.gradient(id_abs, df['V1'])
    gm_idx = np.argmax(gm)
    gm_max = gm[gm_idx]
    
    v_max = df['V1'].iloc[gm_idx]
    id_at_gm_max = id_abs.iloc[gm_idx]
    
    # x-intercept equation: Vth = V_max - (I_max / gm_max)
    vth = v_max - (id_at_gm_max / gm_max)

    ion = id_abs.max()        # Maximum ON current
    ioff = id_abs.iloc[0]     # OFF current at Vg = 0 V
    
    # Generate extrapolation tangent line points
    x_line = np.linspace(vth, v_max + 0.2, 100)
    y_line = gm_max * (x_line - vth)
    
    return ion, ioff, vth, x_line, y_line

# 2. Extract Vth and tangent lines for both curves
ion1, ioff1, vth1, x_line1, y_line1 = extract_vth(df1)
ion2, ioff2, vth2, x_line2, y_line2 = extract_vth(df2)

# Print formatted values to terminal
print(f"VDS = 0.05V -> Vth: {vth1:.4f} V | Ion: {ion1:.2e} A | Ioff: {ioff1:.2e} A")
print(f"VDS = 1.10V -> Vth: {vth2:.4f} V | Ion: {ion2:.2e} A | Ioff: {ioff2:.2e} A")

# 3. Create 2 subplots side-by-side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# ==============================================================================
# SUBPLOT 1: LINEAR SCALE (ID vs VG with Extrapolations)
# ==============================================================================
ax1.plot(df1['V1'], np.abs(df1['Id(M1)']), label='$V_{DS} = 0.05\\text{ V}$', color='tab:blue', linewidth=2)
ax1.plot(x_line1, y_line1, 
         label=f'$V_{{th}}={vth1:.2f}\\text{{V}}, I_{{on}}={ion1:.2e}\\text{{A}}, I_{{off}}={ioff1:.2e}\\text{{A}}$', 
         color='navy', linestyle='--', linewidth=1.5)

ax1.plot(df2['V1'], np.abs(df2['Id(M1)']), label='$V_{DS} = 1.1\\text{ V}$', color='tab:red', linewidth=2)
ax1.plot(x_line2, y_line2, 
         label=f'$V_{{th}}={vth2:.2f}\\text{{V}}, I_{{on}}={ion2:.2e}\\text{{A}}, I_{{off}}={ioff2:.2e}\\text{{A}}$', 
         color='darkred', linestyle='--', linewidth=1.5)

ax1.set_xlabel('Gate Voltage $V_G$ (V)', fontsize=12)
ax1.set_ylabel('Drain Current $I_D$ (A)', fontsize=12)
ax1.set_title('Linear $I_D - V_G$ & $V_{th}$ Extrapolation', fontsize=13)
ax1.set_ylim(bottom=0)
ax1.legend(loc='best', fontsize=8, frameon=True)
ax1.grid(True, linestyle=':', alpha=0.6)

# ==============================================================================
# SUBPLOT 2: SEMILOG SCALE (Log |ID| vs VG)
# ==============================================================================
ax2.plot(df1['V1'], np.abs(df1['Id(M1)']), label='$V_{DS} = 0.05\\text{ V}$', color='tab:blue', linewidth=2)
ax2.plot(df2['V1'], np.abs(df2['Id(M1)']), label='$V_{DS} = 1.1\\text{ V}$', color='tab:red', linewidth=2)

ax2.set_yscale('log')
ax2.set_xlabel('Gate Voltage $V_G$ (V)', fontsize=12)
ax2.set_ylabel('Drain Current $|I_D|$ (A)', fontsize=12)
ax2.set_title('Semilog $I_D - V_G$ Transfer Characteristic', fontsize=13)
ax2.legend(loc='best', fontsize=10, frameon=True)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.show()