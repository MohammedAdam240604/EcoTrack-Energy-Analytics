import pandas as pd
import numpy as np

# Simulate hourly data for 30 days
date_rng = pd.date_range(start='2025-10-01', end='2025-10-30 23:00', freq='h')
data = pd.DataFrame(date_rng, columns=['timestamp'])

np.random.seed(42)
data['electricity_usage'] = np.random.normal(2, 0.5, len(date_rng))
data['water_usage'] = np.random.normal(50, 10, len(date_rng))
data['gas_usage'] = np.random.normal(1, 0.2, len(date_rng))

# Clip numeric columns only
numeric_cols = ['electricity_usage', 'water_usage', 'gas_usage']
data[numeric_cols] = data[numeric_cols].clip(lower=0)

# Save to CSV
data.to_csv('../Data/energy_usage.csv', index=False)
print("Data generated successfully!")
