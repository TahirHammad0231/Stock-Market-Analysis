import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

# File path
file_path = r"C:\Users\Zamzam Laptops\Downloads\ICT project data\StockData.xlsx"
df_sheets = pd.read_excel(file_path, sheet_name=None)

# Plot the stock prices over time for each sheet (stock)
for sheet_name, df in df_sheets.items():
    if 'Date' in df.columns and 'Open' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        plt.plot(df['Date'], df['Open'], label=f'{sheet_name}')
    else:
        print(f"Sheet '{sheet_name}' is missing required columns ('Date', 'Open'). Skipping.")

plt.title("Stock Prices Over Time for Multiple Sheets")
plt.xlabel('Date')
plt.ylabel('Open Price')
plt.legend()
plt.grid(True)
plt.show()

# Results dictionary for highest and lowest values
results = {}
for sheet_name, df in df_sheets.items():
    if 'High' in df.columns and 'Low' in df.columns:
        highest_value = df['High'].max()
        lowest_value = df['Low'].min()
        results[sheet_name] = {
            'Highest Value (High)': highest_value,
            'Lowest Value (Low)': lowest_value,
        }
    else:
        print(f"Sheet '{sheet_name}' is missing 'High' or 'Low' columns. Skipping.")

# Display highest and lowest values
for sheet_name, values in results.items():
    print(f"Sheet: {sheet_name}")
    print(f"  Highest Value in 'High': {values['Highest Value (High)']}")
    print(f"  Lowest Value in 'Low': {values['Lowest Value (Low)']}")

# Prepare data for bar chart
sheet_names = list(results.keys())
high_values = [values['Highest Value (High)'] for values in results.values()]
low_values = [values['Lowest Value (Low)'] for values in results.values()]

# Bar chart for high and low values
bar_width = 0.35
indices = np.arange(len(sheet_names))

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(indices, high_values, width=bar_width, color='green', label='High')
ax.bar(indices + bar_width, low_values, width=bar_width, color='red', label='Low')

ax.set_title('Highest and Lowest Values Across Sheets', fontsize=16)
ax.set_xlabel('Sheets', fontsize=12)
ax.set_ylabel('Values', fontsize=12)
ax.set_xticks(indices + bar_width / 2)
ax.set_xticklabels(sheet_names, rotation=45, ha='right')
ax.legend()
plt.tight_layout()
plt.show()

# User input for specific month and year
while True:
    try:
        input_year = int(input("Enter desired year for analysis: "))
        input_month = int(input("Enter desired month (1-12) for analysis: "))
        if input_month < 1 or input_month > 12:
            raise ValueError("Month must be between 1 and 12.")
        break
    except ValueError as ve:
        print(ve)
        continue

# Extract highest and lowest values for specific month and year
results = {}
for sheet_name, df in df_sheets.items():
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        filtered_df = df[(df['Date'].dt.year == input_year) & (df['Date'].dt.month == input_month)]

        if not filtered_df.empty:
            highest_value = filtered_df['High'].max()
            lowest_value = filtered_df['Low'].min()
            results[sheet_name] = {
                'Highest Value (High)': highest_value,
                'Lowest Value (Low)': lowest_value,
            }
        else:
            print(f"No data for {input_month}/{input_year} in sheet '{sheet_name}'.")
    else:
        print(f"Sheet '{sheet_name}' does not contain a 'Date' column.")

# Plot results for specific month and year
if results:
    sheet_names = list(results.keys())
    high_values = [values['Highest Value (High)'] for values in results.values()]
    low_values = [values['Lowest Value (Low)'] for values in results.values()]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(indices, high_values, width=bar_width, color='green', label='High')
    ax.bar(indices + bar_width, low_values, width=bar_width, color='red', label='Low')

    ax.set_title(f'Highest and Lowest Values for {input_month}/{input_year}', fontsize=16)
    ax.set_xlabel('Sheets', fontsize=12)
    ax.set_ylabel('Values', fontsize=12)
    ax.set_xticks(indices + bar_width / 2)
    ax.set_xticklabels(sheet_names, rotation=45, ha='right')
    ax.legend()
    plt.tight_layout()
    plt.show()
else:
    print("No data found for the specified month and year.")

def check_stationarity(series):
    result = adfuller(series.dropna())
    print(f"ADF Statistic: {result[0]}")
    print(f"p-value: {result[1]}")
    if result[1] <= 0.05:
        print("The series is stationary.")
        return True
    else:
        print("The series is not stationary.")
        return False

# Function to difference the series
def difference_series(series, order=1):
    return series.diff(periods=order).dropna()

# Function to plot results
def plot_results(sheet_name, df, forecast, forecast_index):
    plt.figure(figsize=(10, 6))
    plt.plot(df.index, df['Open'], label='Actual Prices', color='blue')
    plt.plot(forecast_index, forecast, label='Forecasted Prices', color='red', linestyle='--')
    plt.title(f'{sheet_name} - Stock Price Forecast (ARIMA)', fontsize=16)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

from statsmodels.tsa.stattools import adfuller  # Ensure this is included!
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Function to check stationarity
def check_stationarity(series):
    result = adfuller(series.dropna())
    print(f"ADF Statistic: {result[0]}")
    print(f"p-value: {result[1]}")
    if result[1] <= 0.05:
        print("The series is stationary.")
        return True
    else:
        print("The series is not stationary.")
        return False

# Function to difference the series
def difference_series(series, order=1):
    return series.diff(periods=order).dropna()

# Function to plot results
def plot_results(sheet_name, df, forecast, forecast_index):
    plt.figure(figsize=(10, 6))
    plt.plot(df.index, df['Open'], label='Actual Prices', color='blue')
    plt.plot(forecast_index, forecast, label='Forecasted Prices', color='red', linestyle='--')
    plt.title(f'{sheet_name} - Stock Price Forecast (ARIMA)', fontsize=16)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# ARIMA Modeling for each sheet
import warnings
warnings.filterwarnings("ignore", message="Non-stationary starting autoregressive parameters")
warnings.filterwarnings("ignore", message="Non-invertible starting MA parameters")

for sheet_name, df in df_sheets.items():
    if 'Date' in df.columns and 'Open' in df.columns:
        try:
            # Preprocess data
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            df.set_index('Date', inplace=True)
            df = df.asfreq('D')  # Set daily frequency
            df['Open'] = df['Open'].interpolate(method='time')  # Fill missing values

            # Ensure enough data for modeling
            if df.shape[0] <= 20:
                print(f"Insufficient data for ARIMA model in sheet '{sheet_name}'.")
                continue

            # Check stationarity and difference series if needed
            if not check_stationarity(df['Open']):
                df['Open_diff'] = difference_series(df['Open'])
                stationarity_checked = True
            else:
                df['Open_diff'] = df['Open']
                stationarity_checked = False

            # Define ARIMA order manually
            p, d, q = 2, 1, 2  # You can iterate over different values for optimal parameters

            # Fit ARIMA model
            print(f"Fitting ARIMA({p},{d},{q}) for {sheet_name}...")
            model = ARIMA(df['Open_diff'].dropna(), order=(p, d, q))
            model_fit = model.fit()

            # Forecast next 30 days
            forecast_steps = 730
            forecast = model_fit.forecast(steps=forecast_steps)

            # Transform forecast back if differenced
            if stationarity_checked:
                last_value = df['Open'].iloc[-1]
                forecast = np.cumsum(forecast) + last_value

            # Generate forecast index
            forecast_index = pd.date_range(df.index[-1] + pd.Timedelta(days=1), periods=forecast_steps, freq='D')

            # Plot actual vs forecasted prices
            plot_results(sheet_name, df, forecast, forecast_index)

        except Exception as e:
            print(f"Error processing sheet '{sheet_name}': {e}")











