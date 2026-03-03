import joblib
import numpy as np
import pandas as pd

# Load trained model
model = joblib.load("battery_model.pkl")

soc_range = np.arange(0, 101, 5)
soh_range = np.arange(80, 101, 5)
temp_range = np.arange(20, 50, 5)

lookup_table = []

for soc in soc_range:
    for soh in soh_range:
        for temp in temp_range:
            prediction = model.predict([[soc, soh, temp]])
            voltage, current = prediction[0]
            
            lookup_table.append([soc, soh, temp, voltage, current])

lookup_df = pd.DataFrame(
    lookup_table,
    columns=["SoC","SoH","Temp","Safe_V","Safe_I"]
)

lookup_df.to_csv("lookup_table.csv", index=False)

print("Lookup table generated.")