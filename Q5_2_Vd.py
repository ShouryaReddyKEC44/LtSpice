import pandas as pd, numpy as np, matplotlib.pyplot as plt


df = pd.read_csv("Q5_2_Vd_pyt.txt", sep=r'\s+')
print(df.columns)

for v_gs, group in df.groupby('Toxe'):
    plt.plot(
        group['V2'],
        group['Id(M1)'],
        marker='o',
        linewidth=2,
        label=f'$T_{{oxe}}$ = {v_gs} m'
    )
plt.title('MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)',
fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (A)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', title_fontsize='11',
loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('Q5_2_Vd_pyt.png', dpi=300)
plt.show()
