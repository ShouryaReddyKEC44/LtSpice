import pandas as pd, numpy as np, matplotlib.pyplot as plt


df = pd.read_csv("Q3_pyt.txt", sep=r'\s+')
print(df.columns)

for v_gs, group in df.groupby('Vgs'):
    plt.plot(
        group['VD'], # x data
        group['Id(M1)'], # y data
        marker='o', # a dot at every measured point
        linewidth=2, # thicker line
        label=f'$V_{{GS}}$ = {v_gs} V' # legend entry; {{ }} escapes a brace
    )
#
# 4. Labels, title, legend, grid. Text between $ signs is typeset as maths.
#
plt.title('MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)',
fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', title_fontsize='11',
loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() # stop labels being clipped
plt.savefig('id_vds.png', dpi=300) # save BEFORE plt.show()
plt.show()

gmax = df[df['Vgs'] == df['Vgs'].max()]
print(gmax)
gmax_g = np.gradient(gmax['Id(M1)'], gmax['VD'])
print(gmax_g[-1], 1/gmax_g[-1])
