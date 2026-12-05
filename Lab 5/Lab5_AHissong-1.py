
"""
Program Name: Ohio Unemployment Data Visualization
Author: Andrew Hissong
Purpose: Read Ohio unemployment data from a CSV file and
         create a time-series line plot using Matplotlib.
Starter Code: None. Based on Chapter 16 concepts.
Data Source: https://fred.stlouisfed.org/
Date: December 5, 2026
"""

import matplotlib.pyplot as plt
import csv
from datetime import datetime

# Create lists to store dates and unemployment rates.
dates = []
rates = []

# Open and read the CSV file.
with open('OHUR.csv', 'r') as file:
    reader = csv.reader(file)
    header_row = next(reader)

    # Analyze the column headers.
    for index, column_header in enumerate(header_row):
        if column_header == 'DATE':
            date_index = index
        elif column_header == 'OHUR':
            rate_index = index

    # Read and convert the data.
    for row in reader:
        try:
            current_date = datetime.strptime(
                row[date_index], '%Y-%m-%d'
            )
            unemployment_rate = float(row[rate_index])
        except (ValueError, IndexError):
            continue
        else:
            dates.append(current_date)
            rates.append(unemployment_rate)

# Create the unemployment line plot.
plt.style.use('seaborn-v0_8-darkgrid')
fig, ax = plt.subplots(figsize=(12, 7))

ax.plot(dates, rates, color='blue', linewidth=1.5)

# Format the plot.
ax.set_title(
    'Ohio Unemployment (by Month): 1976 - 2022',
    fontsize=20
)
ax.set_xlabel('Date', fontsize=14)
ax.set_ylabel('Unemp Rate', fontsize=14)
ax.tick_params(axis='both', labelsize=12)

fig.tight_layout()

# Save the completed plot.
plt.savefig('ohio_unemployment.png', dpi=300)
plt.close()
