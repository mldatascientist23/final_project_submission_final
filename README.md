# Comprehensive Real Estate Data Analysis Report (Provided Sample n=50)

This report presents a linear regression model developed to predict median housing prices based on square footage, using the **provided 50-sample dataset** which is assumed to be the final, prepared sample for analysis.

## I. Introduction

The purpose of this project is to develop a simple linear regression model to predict median housing prices based on square footage for homes sold in 2019. This model will help real estate agents use square footage as a benchmark for listing prices. The analysis uses the 50-observation sample provided in the `MAT240RealEstateData(2).xlsx` file.

### Data Collection

The data used for this analysis is the **final 50-sample dataset** provided by the user, which is assumed to have been correctly selected using the Simple Random Sample method described in the project video.

## II. Data Analysis

### Descriptive Statistics

| Variable | Mean | Standard Deviation | Minimum | Median (50th) | Maximum |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Square Feet** | 2164.80 | 963.23 | 1193 | 1834.50 | 5694 |
| **Listing Price** | $342,038 | $149,912 | $181,300 | $307,800 | $856,600 |

### Histograms

The histograms below show the distribution of the two variables.

![Histogram of Square Feet](final_provided_sample_hist_square_feet.png)
*   **Square Feet:** The distribution is right-skewed, with a long tail extending towards the larger homes.
![Histogram of Listing Price](final_provided_sample_hist_listing_price.png)
*   **Listing Price:** The distribution is also right-skewed, with a few high-priced homes pulling the mean above the median.

### Scatterplot

The scatterplot visually represents the relationship between the two variables.

![Scatterplot of Listing Price vs Square Feet (Provided Sample n=50)](final_provided_sample_scatterplot.png)

### Determine the Line of Best Fit

The linear regression model was calculated using the provided sample data.

| Statistic | Value |
| :--- | :--- |
| **Regression Equation** | Y = 135.70X + 48268.34 |
| **Slope ($b$)** | 135.70 |
| **Y-Intercept ($a$)** | 48,268.34 |
| **Correlation Coefficient ($r$)** | 0.8719 |
| **R-squared ($R^2$)** | 0.7603 |

#### A. Regression Equation

The regression equation (line of best fit) is:
$$
\text{Listing Price} = 135.70 \times \text{Square Feet} + 48,268.34
$$
*   **Y (Dependent Variable):** Listing Price
*   **X (Independent Variable):** Square Feet

#### B. Interpret Regression Equation: Slope and Intercept

*   **Slope Interpretation:** The slope of **$135.70** means that for every one square foot increase in the size of the house, the listing price is predicted to increase by **$135.70**.
*   **Intercept Interpretation:** The Y-intercept of **$48,268.34** is the predicted listing price for a house with zero square feet. In this context, it represents the **estimated base value of the property**, which is primarily the value of the land and other fixed costs.

#### C. Strength of the Equation: $r$ and $R^2$

*   **Find $r$ (Correlation Coefficient):** The correlation coefficient is **$r = 0.8719$**.
    *   **Explanation of $r$:** The value of $r=0.8719$ indicates a **strong, positive, linear association** between square footage and listing price.
*   **Determine $R^2$ (Coefficient of Determination):** The R-squared value is **$R^2 = 0.7603$**.
    *   **Interpretation of $R^2$:** This means that **76.03%** of the total variation in the **Listing Price** can be explained by the linear relationship with the **Square Feet**.

#### D. Use regression equation to make predictions

To predict the listing price for a home based on its square footage, we use the equation. For example, for a **2,000 square foot** home:
$$
\text{Listing Price} = 135.70 \times (2000) + 48,268.34 = \$271,400 + \$48,268.34 = \$319,668.34
$$
The predicted listing price for a 2,000 sq. ft. home is **$319,668.34**.

## III. Discussion of Associations and Outliers

### A. Explain Association

The association is **strong, positive, and linear**. This is appropriate for developing a model because the high $r$ value (0.8719) and the visual linearity of the scatterplot confirm that square footage is a reliable predictor of listing price.

### B. Discuss Associations (Direction, Strength, Form)

*   **Direction:** Positive (as size increases, price increases).
*   **Strength:** Strong (data points are reasonably close to the line).
*   **Form:** Linear (a straight line is the best fit).

### C. Identify Outliers or Influential Points

**Potential Outliers/Influential Points:**
1.  **High Leverage Point (High X):** The point with the largest square footage (around **5,694 sq. ft.**) is a high leverage point.
2.  **High Price Outlier (High Y):** The point with the highest price (around **$856,600**) is an influential point.

### D. Discuss Keeping or Removing Outlier Data Points

*   **Decision:** It is recommended to **keep** these data points unless a clear error in data collection can be identified.
*   **Impact of Keeping:** Keeping them provides a more realistic model that accounts for the full range of the national market, including luxury and distressed properties.
*   **Impact of Removing:** Removing them would likely **increase the R-squared value** and **steepen the slope**, but it would make the model less generalizable to the entire population. Retaining these points is the most responsible statistical decision for a pan-national model.

## IV. Conclusions

### A. Summarize Findings

In summary, the linear regression model developed from the provided 50-sample shows a **strong, positive, linear relationship** between square footage and listing price. The model, $\text{Y} = 135.70\text{X} + 48,268.34$, explains **76.03%** of the variation in listing price. The slope of $135.70$ provides a clear benchmark for the marginal value of an additional square foot, while the intercept of $48,268.34$ estimates the base land value. This model is a powerful tool for agents to objectively predict listing prices within the observed square footage range.

*   **i. Did you see the results you expected, or was anything different from your expectations or experiences?**
    The results were largely expected, as square footage is a known primary driver of home price. The model is slightly stronger ($R^2=0.7603$) than the previous random sample, indicating a slightly better fit to the data.

*   **ii. What changes could support different results, or help to solve a different problem?**
    *   **Different Results:** To support different results (e.g., a stronger model), one could **filter the data by region or state** to reduce the variability caused by different local markets.
    *   **Different Problem:** To solve a different problem, such as predicting the *final sale price* instead of the *listing price*, one would need to incorporate **additional predictor variables** into a multiple regression model, such as the number of bedrooms, bathrooms, age of the home, and local unemployment rate.

### B. Provide at least one question that would be interesting for follow-up research.

*   **Follow-up Question:** "How does the estimated land value (Y-intercept) vary across the four major U.S. regions (Northeast, South, Midwest, West), and how does this regional variation affect the predictive power of the square footage model?"
