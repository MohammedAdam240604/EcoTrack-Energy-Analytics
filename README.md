# EcoTrack-Energy-Analytics

**EcoTrack** is a home energy consumption analytics project that tracks and visualizes electricity, water, and gas usage over time. The project combines **Python data analysis** with a **Power BI interactive dashboard** to detect trends, anomalies, and optimize energy efficiency.

---

## **Project Overview**

This project simulates and analyzes home energy consumption data. Key features include:

- Generation of synthetic energy consumption data (electricity, water, gas) using Python
- Summary statistics and anomaly detection for unusual electricity usage
- Interactive Power BI dashboard with:
  - Line charts for electricity, water, and gas usage trends
  - Cards / Multi-row cards showing total usage
  - Scatter chart highlighting anomalies
  - Slicers for date range filtering
- Professional single-page dashboard layout for clear visualization

---

## **Tools & Technologies**

- **Python 3.x** – Data generation and analysis  
- **Pandas, NumPy, Matplotlib** – For data manipulation and plotting  
- **Power BI Desktop** – Interactive dashboard and visualization  
- **Git & GitHub** – Version control and project hosting  

---

## **Project Structure**

EcoTrack-Energy-Analytics/
│
├─ Data/
│ └─ energy_usage.csv # Generated energy consumption data
├─ Python/
│ ├─ generate_data.py # Script to generate synthetic energy data
│ └─ analyze_data.py # Script for analysis and anomaly detection
├─ PowerBI/
│ └─ EcoTrack.pbix # Power BI dashboard file
├─ Screenshots/
│ ├─ electricity_chart.png # Line chart electricity usage
│ ├─ water_gas_chart.png # Line chart water & gas usage
│ ├─ cards_totals.png # Total usage cards
│ └─ anomalies_scatter.png # Anomalies scatter chart
└─ README.md

yaml
Copy code

---

## **How to Run**

### **1. Run Python Scripts**
1. Open the project in **VS Code** or any Python IDE.  
2. Install dependencies if not already installed:
   ```bash
   pip install pandas numpy matplotlib
Run the scripts:

bash
Copy code
python Python/generate_data.py
python Python/analyze_data.py
This generates the energy_usage.csv file and plots for analysis.

2. Open Power BI Dashboard
Open Power BI Desktop.

Load PowerBI/EcoTrack.pbix.

Interact with the dashboard:

View trends over time

Filter by date using slicers

Inspect anomalies highlighted in scatter chart

Screenshots
Electricity Usage Over Time

Water & Gas Usage

Total Usage (Cards)

Electricity Anomalies

Key Findings
Average electricity usage: ~2 kWh/hour

Identified anomalies in electricity usage at specific timestamps (e.g., 2025-10-09 17:00)

Trends in water and gas usage are generally stable

Interactive slicers allow dynamic filtering by date

Future Enhancements
Add forecasting for electricity, water, and gas usage using Python ML models

Real-time dashboard updates with live IoT energy sensors

Enhanced anomaly detection with machine learning

Add more interactive visuals and tooltips in Power BI# EcoTrack-Energy-Analytics
EcoTrack-Energy-Analytics is a home energy monitoring project that analyzes electricity, water, and gas usage using Python and visualizes trends, totals, and anomalies in an interactive Power BI dashboard, helping users understand consumption patterns and optimize efficiency.
