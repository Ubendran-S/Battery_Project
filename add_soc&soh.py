import pandas as pd
import numpy as np

# ==============================
# LOAD DATA
# ==============================

df = pd.read_csv("discharge.csv")
df = df.dropna()

# ==============================
# RENAME COLUMNS FOR SIMPLICITY
# ==============================

df = df.rename(columns={
    'Current_measured': 'Current',
    'Voltage_measured': 'Voltage',
    'Temperature_measured': 'Temperature'
})

# ==============================
# FILTER ONLY DISCHARGE DATA
# ==============================

df = df[df['type'] == 'discharge'].copy()

# ==============================
# CALCULATE SoH (Per Cycle)
# ==============================

initial_capacity = df['Capacity'].max()

df['SoH'] = df['Capacity'] / initial_capacity

# ==============================
# CALCULATE SoC (Per Cycle)
# ==============================

df['SoC'] = 0.0

for cycle in df['id_cycle'].unique():
    
    cycle_data = df[df['id_cycle'] == cycle].copy()
    
    # Time difference inside cycle
    cycle_data['delta_t'] = cycle_data['Time'].diff().fillna(0)
    cycle_data['delta_t_hours'] = cycle_data['delta_t'] / 3600
    
    # NASA discharge current is NEGATIVE → make it positive
    cycle_data['Ah_used'] = (-cycle_data['Current'] * cycle_data['delta_t_hours']).cumsum()
    
    cycle_capacity = cycle_data['Capacity'].iloc[0]
    
    cycle_data['SoC'] = 1 - (cycle_data['Ah_used'] / cycle_capacity)
    cycle_data['SoC'] = cycle_data['SoC'].clip(0, 1)
    
    df.loc[cycle_data.index, 'SoC'] = cycle_data['SoC']

# ==============================
# CLEAN EXTRA COLUMNS
# ==============================

df = df.drop(columns=['delta_t', 'delta_t_hours', 'Ah_used'], errors='ignore')

# ==============================
# SAVE UPDATED FILE
# ==============================

df.to_csv("discharge_updated.csv", index=False)

print("SoC and SoH calculated correctly and saved.")