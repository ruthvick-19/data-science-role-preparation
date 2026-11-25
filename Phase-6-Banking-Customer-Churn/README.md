# Banking Customer Churn Analysis & Prediction

## 1. Project Overview

This project analyses customer churn using a benchmark banking customer dataset containing 10,000 customer records.

The objective is to identify customer characteristics and behaviours associated with churn, explore the factors that distinguish churned customers from retained customers, and develop a predictive model that can help identify customers with a higher likelihood of exiting.

The project combines SQL, Python, statistical analysis, machine learning and Power BI to produce actionable business insights.

**Business Objective:**

Identify customer segments associated with higher churn and explore how predictive analytics can support customer retention strategies.

## 2. Dataset Description

**Dataset:** Bank Customer Churn Modelling

**Records:** 10,000 customers

**Columns:** 14

The dataset contains customer demographic, financial and banking relationship information.

| Column | Description |
|---|---|
| RowNumber | Record number |
| CustomerId | Unique customer identifier |
| Surname | Customer surname |
| CreditScore | Customer credit score |
| Geography | Customer's country |
| Gender | Customer gender |
| Age | Customer age |
| Tenure | Number of years with the bank |
| Balance | Customer account balance |
| NumOfProducts | Number of banking products held |
| HasCrCard | Whether the customer has a credit card |
| IsActiveMember | Whether the customer is an active member |
| EstimatedSalary | Customer's estimated salary |
| Exited | Churn indicator (1 = churned, 0 = retained) |

**Target Variable:** `Exited`

- 0 – Retained customers
- 1 – Churned customers

**Important:** This is a benchmark dataset and should not be interpreted as verified production banking data.

## 3. Project Structure

```text
Phase-6-Banking-Customer-Churn/
│
├── data/
│   └── BankChurn.csv
│
├── sql/
│   ├── churn_analysis.sql
│   └── database_creation.sql
│
├── notebooks/
│   └── 01_dataset_inspection.ipynb
│
├── reports/
│   ├── Banking_Customer_Churn.pbix
│   └── Banking_Customer_Churn_Dashboard.pdf
│
└── README.md
```

## 4. Tools and Technologies

- **PostgreSQL:** Database creation, data storage and SQL analysis.
- **Python:** Data inspection, cleaning, exploratory data analysis and predictive modelling.
- **Pandas & NumPy:** Data manipulation and analysis.
- **Matplotlib:** Data visualisation.
- **SciPy:** Statistical hypothesis testing.
- **Scikit-learn:** Machine learning and model evaluation.
- **Power BI:** Interactive dashboards and business reporting.
- **Git & GitHub:** Version control and project documentation.

## 5. Data Preparation and Database Analysis

The original CSV dataset was inspected and loaded into PostgreSQL.

A dedicated database named `banking_churn` was created, with a table named `customer_churn`.

Data validation confirmed:

- 10,000 records successfully imported.
- No missing values.
- No duplicate records.
- Unique customer identifiers.
- Data consistency between the original CSV and PostgreSQL table.

SQL queries were used to analyse churn across different customer characteristics, including:

- Geography
- Age groups
- Membership activity
- Number of products
- Credit score categories
- Account balance categories
- Estimated salary categories
- Tenure

Multidimensional analysis was also performed to explore combinations of customer characteristics associated with higher churn.

## 6. Exploratory Data Analysis (EDA)

Python was used to perform further exploratory analysis and visualisation.

The analysis covered:

- Overall customer churn distribution.
- Churn rates across geography and demographic groups.
- Age and membership activity patterns.
- Credit card ownership.
- Customer tenure.
- Account balance and estimated salary.
- Relationships between customer characteristics and churn.

### Key EDA Findings

**Overall Churn:**

- Total customers: 10,000
- Retained customers: 7,963 (79.63%)
- Churned customers: 2,037 (20.37%)

**Geography:**

| Geography | Churn Rate |
|---|---:|
| Germany | 32.44% |
| Spain | 16.67% |
| France | 16.15% |

Germany exhibited substantially higher churn than France and Spain.

**Age Groups:**

| Age Group | Churn Rate |
|---|---:|
| 18–24 | 8.75% |
| 25–34 | 7.76% |
| 35–44 | 17.66% |
| 45–54 | 48.15% |
| 55–64 | 49.83% |
| 65+ | 15.25% |

Customers aged 45–64 exhibited particularly high churn rates.

**Membership Activity:**

| Membership Status | Churn Rate |
|---|---:|
| Active | 14.27% |
| Inactive | 26.85% |

Inactive customers exhibited a substantially higher churn rate.

**Number of Products:**

| Products Held | Churn Rate |
|---|---:|
| 1 | 33.19% |
| 2 | 10.19% |
| 3 | 26.42% |
| 4 | 6.85% |
| 5 | 77.78% |
| 6 | 100.00% |

The 5-product and 6-product groups have relatively small sample sizes and should be interpreted cautiously.

## 7. Statistical Analysis

Chi-square tests of independence were performed to investigate whether selected categorical customer characteristics were associated with churn.

Cramer's V was calculated to assess the strength of the associations.

### Geography vs Churn

- Chi-square statistic: 301.26
- Degrees of freedom: 2
- p-value: 3.83 × 10⁻⁶⁶
- Cramér's V: 0.174

**Interpretation:** A statistically significant but weak association was observed between geography and customer churn.

### Membership Activity vs Churn

- Chi-square statistic: 242.99
- Degrees of freedom: 1
- p-value: 8.79 × 10⁻⁵⁵
- Cramér's V: 0.156

**Interpretation:** A statistically significant but weak association was observed between membership activity and customer churn.

Both findings indicate associations, not causal relationships.

## 8. Predictive Modelling

Two classification algorithms were explored:

1. Logistic Regression
2. Random Forest Classifier

### Data Preparation

- Removed non-predictive identifier and surname columns.
- Excluded exploratory grouping columns from the model inputs.
- Applied one-hot encoding to categorical variables.
- Split the dataset into 80% training and 20% testing data.
- Used stratified sampling to preserve the target class distribution.
- Applied StandardScaler to Logistic Regression features.
- Used unscaled features for Random Forest.

The test dataset contained 2,000 records.

### Model Evaluation

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

### Model Performance Comparison

| Metric | Logistic Regression (0.50) | Logistic Regression (0.30) | Random Forest |
|---|---:|---:|---:|
| Accuracy | 79.65% | 78.45% | 84.40% |
| Churn Precision | 50% | 47% | 62% |
| Churn Recall | 17% | 49% | 59% |
| Churn F1-score | 25% | 48% | 61% |
| ROC-AUC | 76.94% | 76.94% | 74.93% |

The Logistic Regression model was evaluated using its default classification threshold of 0.50 and an alternative threshold of 0.30.

The alternative threshold improved churn recall but also increased false-positive predictions.

Random Forest achieved higher accuracy, churn precision, recall and F1-score in this experiment.

However, Logistic Regression achieved a slightly higher ROC-AUC.

**Model Selection Observation:**

Random Forest is a promising candidate for further investigation because it identified a larger proportion of actual churners while maintaining higher precision than the Logistic Regression experiments.

### Feature Importance

Random Forest feature importance was examined to understand which variables contributed most to its predictions.

The leading features were:

| Feature | Importance |
|---|---:|
| Age | 25.76% |
| EstimatedSalary | 14.62% |
| Balance | 14.25% |
| CreditScore | 13.79% |
| NumOfProducts | 11.52% |
| Tenure | 8.21% |

Age was the most influential feature in the model.

Feature importance represents predictive usefulness and does not establish causation.

## 9. Power BI Dashboard

An interactive two-page Power BI dashboard was developed.

### Page 1: Customer Churn Overview

Includes:

- Total customer KPI.
- Churned customer KPI.
- Overall churn rate KPI.
- Customer retention overview.
- Churn rate by geography.
- Churn rate by age group.
- Churn rate by membership activity.
- Churn rate by number of products.
- Interactive slicers for geography, gender and activity status.

### Page 2: Predictive Insights

Includes:

- Model performance comparison.
- Random Forest feature importance.
- Business recommendations.
- Model limitations.

The Power BI report was also exported to PDF for sharing and presentation.

## 10. Business Recommendations

Based on the descriptive and predictive analysis, the following areas are recommended for further investigation:

1. **Age-based retention:** Prioritise retention initiatives for customers aged 45–64, who exhibit substantially higher churn rates.

2. **Geography-based investigation:** Investigate the factors associated with higher churn in Germany.

3. **Customer engagement:** Review engagement patterns and identify opportunities to improve relationships with inactive customers.

4. **Product holding patterns:** Investigate why customers with one or three products exhibit relatively high churn.

5. **Predictive targeting:** Explore using the Random Forest model to prioritise customers for retention outreach, subject to further validation.

## 11. Project Limitations

- The analysis uses a 10,000-row benchmark dataset, not verified production banking data.
- The dataset does not include detailed transaction history, customer interactions or service complaints.
- Observed relationships do not establish why customers leave.
- The models have not undergone extensive hyperparameter tuning or independent external validation.
- Feature importance indicates predictive usefulness, not causal influence.
- The classification threshold experiments are exploratory and require proper validation before operational use.

The Random Forest model is an experimental candidate and should not be deployed for customer targeting without further validation.

## 12. Conclusion

This project demonstrates an end-to-end customer churn analytics workflow using SQL, Python, statistical analysis, machine learning and Power BI.

The analysis identified notable churn patterns across geography, age groups, membership activity and product ownership.

Statistical testing provided evidence of associations between geography, membership activity and churn.

Predictive modelling demonstrated how Logistic Regression and Random Forest can be evaluated for churn identification, with Random Forest showing stronger results on several classification metrics in this experiment.

Finally, the Power BI dashboard brings together the analytical findings and predictive insights in an interactive business reporting format.

The project provides practical experience in transforming raw customer data into analytical findings and potential business recommendations.