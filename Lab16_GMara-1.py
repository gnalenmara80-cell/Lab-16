"""
Program Name: Ohio Unemployment Plot
Author: Gnalen Mara
Purpose: Reads OHUR.csv, converts dates and unemployment rates, and creates a
         time-series line plot using matplotlib.
Date: 05/07/2026
"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt


def read_unemployment_data(filename):
    dates = []   # MUST be inside the function
    rates = []   # MUST be inside the function

    # Read and process the CSV file
    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)

            for index, row in enumerate(reader):
                if index == 0:
                    continue  # skip header

                # Parse each data row
                try:
                   
                    date = datetime.strptime(row[0], "%Y-%m-%d")
                    rate = float(row[1])

                    dates.append(date)
                    rates.append(rate)

                except:
                    continue

    except FileNotFoundError:
        print("Error: CSV file not found.")

    return dates, rates


# Create the plot
def create_plot(dates, rates, output_file):
    plt.figure(figsize=(10, 5))
    plt.plot(dates, rates, color="blue", linewidth=1)

    plt.title("Ohio Unemployment (by Month): 1976 - 2022")
    plt.xlabel("Date")
    plt.ylabel("Unemployment Rate (%)")

    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()


def main():
    csv_file = "OHUR.csv"
    output_image = "ohio_unemployment.png"

    dates, rates = read_unemployment_data(csv_file)

    # Debug check (optional)
    print("Dates loaded:", len(dates))
    print("Rates loaded:", len(rates))

    # Generate the plot image
    create_plot(dates, rates, output_image)


if __name__ == "__main__":
    main()
