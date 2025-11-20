import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Configuration ---
FILE_PATH = 'MAT240RealEstateData(2).xlsx'
OUTPUT_SCATTER_PATH = 'final_provided_sample_scatterplot.png'
OUTPUT_HIST_X_PATH = 'final_provided_sample_hist_square_feet.png'
OUTPUT_HIST_Y_PATH = 'final_provided_sample_hist_listing_price.png'
OUTPUT_STATS_PATH = 'final_provided_sample_stats.txt'
X_VAR = 'square feet'
Y_VAR = 'listing price'
SAMPLE_SIZE = 50 # Assuming the provided file contains 50 samples

def generate_histogram(data, title, xlabel, output_path):
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=10, edgecolor='black', alpha=0.7)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.5)
    plt.savefig(output_path)
    plt.close()
    print(f"Histogram saved to {output_path}")

try:
    # Read the Excel file, assuming the first sheet and header in the first row
    df_sample = pd.read_excel(FILE_PATH, sheet_name=0, header=0)

    # Clean up column names by stripping leading/trailing spaces
    df_sample.columns = df_sample.columns.str.strip()

    # Drop rows with any NaN values in the relevant columns
    df_sample = df_sample.dropna(subset=[X_VAR, Y_VAR]).copy()

    # Verify sample size
    actual_sample_size = len(df_sample)
    print(f"Analyzing {actual_sample_size} rows from the provided file.")

    # Extract X and Y data for analysis
    X = df_sample[X_VAR]
    Y = df_sample[Y_VAR]

    # --- 1. Generate Histograms ---
    generate_histogram(X, f'Histogram of {X_VAR.title()} (Provided Sample n={actual_sample_size})', X_VAR.title(), OUTPUT_HIST_X_PATH)
    generate_histogram(Y, f'Histogram of {Y_VAR.title()} (Provided Sample n={actual_sample_size})', Y_VAR.title(), OUTPUT_HIST_Y_PATH)

    # --- 2. Linear Regression using numpy.polyfit ---
    slope, intercept = np.polyfit(X, Y, 1)

    # Calculate R-squared (Coefficient of Determination)
    Y_pred = slope * X + intercept
    SST = np.sum((Y - np.mean(Y))**2)
    SSR = np.sum((Y - Y_pred)**2)
    r_squared = 1 - (SSR / SST)

    # Calculate R (Correlation Coefficient)
    r_value = np.corrcoef(X, Y)[0, 1]

    # Regression line equation
    sign = "+" if intercept >= 0 else "-"
    equation = f'Y = {slope:.2f}X {sign} {abs(intercept):.2f}'

    # Create the regression line data (using the min/max of the sample for the line)
    X_fit = np.linspace(X.min(), X.max(), 100)
    Y_fit = slope * X_fit + intercept

    # --- 3. Plotting Scatterplot ---
    plt.figure(figsize=(12, 8))

    # Scatter plot
    plt.scatter(X, Y, color='blue', alpha=0.7, label=f'Provided Data Points (n={actual_sample_size})')

    # Trend line
    plt.plot(X_fit, Y_fit, color='red', linewidth=2, label=f'Regression Line')

    # Labels and Title
    plt.title(f'Scatterplot of {Y_VAR.title()} vs {X_VAR.title()} (Provided Sample n={actual_sample_size})')
    plt.xlabel(X_VAR.title())
    plt.ylabel(Y_VAR.title())

    # Add the regression equation and R-squared to the plot
    plt.text(0.05, 0.95, f'Regression Equation: {equation}', transform=plt.gca().transAxes, fontsize=12, verticalalignment='top')
    plt.text(0.05, 0.90, f'R-squared: {r_squared:.4f}', transform=plt.gca().transAxes, fontsize=12, verticalalignment='top')

    plt.legend(loc='lower right')
    plt.grid(True, linestyle='--', alpha=0.6)

    # Save the plot
    plt.savefig(OUTPUT_SCATTER_PATH)
    plt.close()
    print(f"Scatterplot saved to {OUTPUT_SCATTER_PATH}")

    # --- 4. Save Statistics ---
    desc_stats = df_sample[[X_VAR, Y_VAR]].describe().transpose()
    with open(OUTPUT_STATS_PATH, 'w') as f:
        f.write("--- Descriptive Statistics (Provided Sample) ---\n")
        f.write(desc_stats.to_markdown(numalign="left", stralign="left"))
        f.write("\n\n--- Regression Analysis Statistics (Provided Sample) ---\n")
        f.write(f"Independent Variable (X): {X_VAR}\n")
        f.write(f"Dependent Variable (Y): {Y_VAR}\n")
        f.write(f"Sample Size: {actual_sample_size}\n\n")
        f.write(f"Regression Equation: {equation}\n")
        f.write(f"Slope (Coefficient for X): {slope:.4f}\n")
        f.write(f"Intercept (Y-intercept): {intercept:.4f}\n")
        f.write(f"Correlation Coefficient (r): {r_value:.4f}\n")
        f.write(f"R-squared (Coefficient of Determination): {r_squared:.4f}\n")

    print(f"Statistics saved to {OUTPUT_STATS_PATH}")

except Exception as e:
    print(f"An error occurred: {e}")
    try:
        print(f"Available columns: {df_sample.columns.tolist()}")
    except:
        pass
