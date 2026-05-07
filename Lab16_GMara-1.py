"""
Program Name: Ohio Unemployment Plot
Author: Gnalen Mara
Purpose: Reads OHUR.csv and creates a simple line plot.
Date: 05/07/2026  
"""
import csv
from datetime import datetime
import matplotlib.pyplot as plt

# Initialize lists to store dates and unemployment rates
dates = []
rates = []

try:
    with open('OHUR.csv', 'r') as file:
        reader = csv.reader(file)
        for index, row in enumerate(reader):
            if index == 0:  # Skip header row
                continue

            try:
                # Parse date and convert rate to float
                date = datetime.strptime(row[0], "%Y-%m")
                rate = float(row[1])
                dates.append(date)
                rates.append(rate)
            except:
                continue

except FileNotFoundError:
    print("Error: The file 'OHUR.csv' was not found.")

plt.figure(figsize=(10, 5))
plt.plot(dates, rates)
plt.title('Ohio Unemployment Rate Over Time')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')

plt.tight_layout
plt.savefig('Ohio_Unemployment_Plot.png')  # Save plot to file
plt.close()
       