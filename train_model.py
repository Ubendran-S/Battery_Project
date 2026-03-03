import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

df = pd.read_csv("discharge.csv")

# 🔥 CLEAN COLUMN NAMES
df.columns = df.columns.str.strip()

print("Columns after cleaning:")
print(df.columns)
# Load data
df = pd.read_csv("discharge_updated.csv")

X = df[['ambient_temperature','SoC','SoH']]
y = df[['Voltage_charge','Current_charge']]

model = RandomForestRegressor(n_estimators=50, max_depth=6)
model.fit(X, y)

# Save model
joblib.dump(model, "battery_model.pkl")

print("Model saved successfully.")