# analyze_data.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1️⃣ Load the data
data = pd.read_csv('../Data/energy_usage.csv')   # Make sure the path is correct
data['timestamp'] = pd.to_datetime(data['timestamp'])
data.set_index('timestamp', inplace=True)

# 2️⃣ Quick summary
print("Data summary:")
print(data.describe())

# 3️⃣ Plot electricity usage
plt.figure(figsize=(12,4))
plt.plot(data['electricity_usage'], label='Electricity (kWh)')
plt.title('Electricity Usage Over Time')
plt.xlabel('Timestamp')
plt.ylabel('kWh')
plt.legend()
plt.show()

# 4️⃣ Plot water and gas usage together
plt.figure(figsize=(12,4))
plt.plot(data['water_usage'], label='Water (Liters)', color='blue')
plt.plot(data['gas_usage'], label='Gas (m3)', color='green')
plt.title('Water & Gas Usage Over Time')
plt.xlabel('Timestamp')
plt.ylabel('Usage')
plt.legend()
plt.show()

# 5️⃣ Simple anomaly detection for electricity usage
threshold = data['electricity_usage'].mean() + 3*data['electricity_usage'].std()
anomalies = data[data['electricity_usage'] > threshold]

print("Anomalies in electricity usage:")
print(anomalies)

# 6️⃣ Optional: highlight anomalies on plot
plt.figure(figsize=(12,4))
plt.plot(data['electricity_usage'], label='Electricity Usage')
plt.scatter(anomalies.index, anomalies['electricity_usage'], color='red', label='Anomaly')
plt.title('Electricity Usage with Anomalies')
plt.xlabel('Timestamp')
plt.ylabel('kWh')
plt.legend()
plt.show()
