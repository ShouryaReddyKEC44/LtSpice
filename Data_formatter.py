import re
import pandas as pd

input_file = "Q5_14_Vd.txt"
output_file = "Q5_14_Vd_pyt.txt"

rows = []
current_ndep = None

with open(input_file, "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        match = re.search(
            r"Rdsw=([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)",
            line
        )

        if match:
            current_ndep = float(match.group(1))
            continue

        if line.startswith("V2"):
            continue

        values = line.split()

        if len(values) == 2 and current_ndep is not None:
            try:
                v1 = float(values[0])
                id_value = float(values[1])

                rows.append([current_ndep, v1, id_value])
            except ValueError:
                continue

df = pd.DataFrame(rows, columns=["Rdsw", "V2", "Id(M1)"])

df.to_csv(
    output_file,
    sep="\t",
    index=False,
    float_format="%.10g"
)