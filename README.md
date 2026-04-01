# Time-Series Stock Market Predictor 📈

An automated financial data pipeline and machine learning project built in Python. This tool processes, filters, and visualizes large-scale stock market datasets across multiple equities, applying statistical modeling to forecast future price trends.

## Features
* **Data Pipeline:** Imports and merges multiple stock datasets from Excel using `Pandas`.
* **Exploratory Data Analysis (EDA):** Visualizes historical open prices, highs, and lows using `Matplotlib`.
* **Custom Filtering:** Allows users to extract and visualize highest and lowest stock values for specific months and years.
* **Time-Series Forecasting:** Implements an **ARIMA** (AutoRegressive Integrated Moving Average) model to forecast future stock prices for up to 730 days.
* **Statistical Preprocessing:** Includes automated Augmented Dickey-Fuller (ADF) tests for stationarity checks, time-based interpolation for missing values, and internal differencing logic.

## Tech Stack
* **Language:** Python
* **Libraries:** `pandas`, `numpy`, `matplotlib`, `statsmodels`

## How It Works
1. **Data Loading:** The script reads historical stock data from a master Excel file (`StockData.xlsx`) containing multiple sheets for different equities.
2. **Visualization:** It plots the historical 'Open' prices over time for comparison.
3. **Forecasting:** For each stock, the script cleans the data, checks for stationarity, and fits an ARIMA(2, 1, 2) model to project the next two years of market activity. 
4. **Output:** The model outputs an interactive graph overlaying the actual historical prices with the red dashed forecasted trendline.

## Setup and Installation
1. Clone this repository to your local machine.
2. Ensure you have Python installed, along with the required libraries:
   `pip install pandas numpy matplotlib statsmodels openpyxl`
3. Update the `file_path` variable in the script to point to the location of your `StockData.xlsx` file.
4. Run the script.
