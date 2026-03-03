import pandas as pd

df = pd.read_csv("lookup_table.csv")

# Clean column names (important)
df.columns = df.columns.str.strip()

with open("lookup_table.h", "w") as f:
    f.write("#ifndef LOOKUP_TABLE_H\n")
    f.write("#define LOOKUP_TABLE_H\n\n")

    f.write("typedef struct {\n")
    f.write("    float soc;\n")
    f.write("    float soh;\n")
    f.write("    float temp;\n")
    f.write("    float voltage;\n")
    f.write("    float current;\n")
    f.write("} LookupEntry;\n\n")

    f.write(f"const LookupEntry lookup_table[{len(df)}] = {{\n")

    for _, row in df.iterrows():
        f.write(f"    {{{row['SoC']}, "
                f"{row['SoH']}, "
                f"{row['Temp']}, "
                f"{row['Safe_V']}, "
                f"{row['Safe_I']}}},\n")

    f.write("};\n\n")
    f.write(f"const int lookup_table_size = {len(df)};\n\n")
    f.write("#endif\n")

print("C header file generated successfully!")