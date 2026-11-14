# Phase 6: EDA & Business Analytics

## 1. Project Overview

This phase applies exploratory data analysis (EDA), data-quality assessment, business analytics, customer segmentation, and dashboarding to a real-world retail transaction dataset.

The objective is to move from raw transaction records to defensible business insights by:
1.  Understanding the dataset and its limitations.
2.  Exploring individual variables and relationships between variables.
3.  Investigating missing values, duplicates, outliers, and unusual transactions.
4.  Defining and calculating business performance metrics.
5.  Segmenting customers using RFM analysis and K-Means clustering.
6.  Building and validating interactive Power BI reports.
7.  Communicating findings, assumptions, and limitations.

The analysis is primarily historical. It describes the transactions available in the dataset and should not be interpreted as the current state of the retailer or its customers.

## 2. Dataset

**Dataset:** [Online RetailII](https://archive.ics.uci.edu/dataset/502/online+retail+ii) from the UCI Machine Learning Repository.
-   Format: Excel workbook
-   Original worksheets: `Year 2009-2010` and `Year 2010-2011`
-   Combined raw records: 1,067,371
-   Number of columns: 8
-   Observed date range: December 2009 to December 2011

### 2.1 Dataset columns

| Column | Description |
| --- | --- |
| `Invoice` | Invoice identifier. Cancellation-style invoices may have a `C` prefix. |
|`StockCode` | Product or item code. |
| `Description` | Product description. |
| `Quantity` | Number of units recorded on the transaction line. |
| `InvoiceDate` | Date and time of the transaction. |
| `Price` | Unit price recorded for the item. |
| `Customer ID` | Customer identifier; some transactions do not have an identified customer. |
| `Country` | Country associated with the transaction. |
  

The original workbook is stored locally in `data/` and excluded from Git tracking.

## 3. Project Structure

``` text
Phase-6-EDA-and-Business-Analytics/
|
|-- data/
|   `-- online_retail_II.xlsx
|
|-- exports/
|   `-- PowerBI_Online_Retail_II_Dashboard.pdf
|
|-- notebooks/
|   |-- 01_eda_methodology.ipynb
|   |-- 02_univariate_analysis.ipynb
|   |-- 03_bivariate_multivariate_analysis.ipynb
|   |-- 04_outlier_analysis.ipynb
|   |-- 05_missing_data_analysis.ipynb
|   |-- 06_data_quality_analysis.ipynb
|   |-- 07_business_metrics.ipynb
|   `-- 08_customer_segmentation.ipynb
|
|-- reports/
|   |-- customer_rfm_segmentation.csv
|   |-- data_quality_summary.csv
|   |-- kmeans_cluster_profile.csv
|   |-- kmeans_customer_segments.csv
|   `-- rfm_segment_profile.csv
|
|-- PowerBI_Basics_Based_On_Online_Retail_II.pbix
`-- README.md
```

The `.venv/` and `.vscode/` directories are local development-environment folders. The raw data and other excluded files are controlled by `.gitignore`.

## 4. Tools and Technologies

  -----------------------------------------------------------------------
  Tool                                Purpose
  ----------------------------------- -----------------------------------
  Python                              Data analysis and transformation

  Pandas                              Data loading, cleaning, grouping,
                                      and aggregation

  NumPy                               Numerical operations

  Matplotlib and Seaborn              Exploratory and statistical
                                      visualisations

  Jupyter Notebook                    Reproducible, step-by-step analysis

  SQL                                 Relational database querying and
                                      validation (covered in an earlier
                                      phase)

  Power BI Desktop                    Data modelling, DAX, and
                                      interactive reporting

  Git and GitHub                      Version control and project sharing
  -----------------------------------------------------------------------

# 5. Topic 6.1: EDA Methodology

## 5.1 Definition

Exploratory Data Analysis (EDA) is the process of examining a dataset to understand its structure, quality, distributions, relationships, and potential patterns before drawing conclusions or building models.

EDA is iterative: an observation from one analysis can lead to a new question or a more focused investigation.

## 5.2 Typical EDA workflow

1.  **Understand the business context:** Identify what each record represents and what questions the analysis should answer.
2.  **Inspect the data:** Review dimensions, column names, data types, sample records, and date coverage.
3.  **Profile variables:** Calculate summary statistics and frequency counts.
4.  **Assess data quality:** Check missing values, duplicates, invalid values, and inconsistent categories.
5.  **Explore distributions and relationships:** Use statistical summaries and visualisations.
6.  **Investigate unusual observations:** Determine whether anomalies are errors or meaningful events.
7.  **Document decisions:** Record assumptions, filtering rules, and limitations before calculating business metrics.

## 5.3 Work performed

-   Inspected both worksheets in the Excel workbook.
-   Combined the two source sheets for initial exploration.
-   Examined column names, data types, dimensions, and date coverage.
-   Compared the source sheets and investigated their overlapping period.
-   Profiled missing values and exact duplicate rows.
-   Investigated cancellation-style invoice identifiers, quantities, and prices.
-   Preserved the original data and documented questions requiring further investigation.

## 5.4 Key learning

The purpose of initial EDA is not to clean every unusual value immediately. It is to understand the data well enough to make informed, documented decisions.

# 6. Topic 6.2: Univariate Analysis 

## 6.1 Definition

Univariate analysis examines one variable at a time. It helps describe the variable's typical value, variability, distribution, and frequency.

## 6.2 Measures of central tendency

-   **Mean:** Arithmetic average of the observations.
-   **Median:** Middle value after sorting the observations. It is less sensitive to extreme values than the mean.
-   **Mode:** Most frequently occurring value or category.

## 6.3 Measures of dispersion

-   **Minimum and maximum:** Smallest and largest observed values.
-   **Range:** Maximum minus minimum.
-   **Variance:** Average squared deviation from the mean, using the appropriate population or sample denominator.
-   **Standard deviation:** Square root of variance; describes spread in the original unit.
-   **Quartiles:** Values that divide sorted observations into four parts.
-   **Interquartile range (IQR):** `Q3 - Q1`, the spread of the middle 50% of observations.

## 6.4 Distribution shape

-   **Symmetric distribution:** Left and right sides are approximately balanced.
-   **Positive skew:** A longer right tail; a small number of large values may pull the mean upward.
-   **Negative skew:** A longer left tail.
-   **Outliers:** Values unusually far from the main body of the data.

## 6.5 Visualisations and steps

-   Histograms were used to inspect numerical distributions.
-   Box plots were used to examine quartiles, spread, and potential outliers.
-   Bar charts and frequency counts were used for categorical variables.
-   Summary statistics were used to compare mean, median, spread, and extremes.

## 6.6 Key learning

The mean alone may not describe a highly skewed variable well. The median and distribution plot provide useful complementary information.

# 7. Topic 6.3: Bivariate Analysis

## 7.1 Definition

Bivariate analysis examines two variables together to understand whether
and how they are associated.

## 7.2 Common variable combinations

**Numerical versus numerical**

-   Scatter plots show the relationship between two numerical variables.
-   Correlation coefficients quantify the strength and direction of a linear association.

**Numerical versus categorical**

-   Grouped summaries compare a numerical measure across categories.
-   Box plots show differences in distributions across categories.

**Categorical versus categorical**

-   Cross-tabulations and contingency tables show the frequency of category combinations.
-   Grouped or stacked bar charts help compare category proportions or counts.

## 7.3 Correlation

Correlation describes the direction and strength of association between variables.

-   Positive correlation: Larger values of one variable tend to occur with larger values of the other.
-   Negative correlation: Larger values of one tend to occur with smaller values of the other.
-   Correlation near zero: Little linear association is observed.

**Correlation does not imply causation.** A relationship may be influenced by other variables, coincidence, or the way the data was collected.

## 7.4 Work performed

-   Examined pairs of numerical variables.
-   Compared numerical measures across categories.
-   Used cross-tabulations for categorical combinations.
-   Interpreted patterns in the context of retail transactions.

# 8. Topic 6.4: Multivariate Analysis

## 8.1 Definition

Multivariate analysis examines three or more variables together. It helps reveal patterns and relationships that may not be visible when variables are considered individually or in pairs.

## 8.2 Techniques and concepts

-   **Correlation matrix:** A table of pairwise correlation coefficients for numerical variables.
-   **Heatmap:** A colour-based representation of a matrix, useful for spotting stronger and weaker associations.
-   **Pair plot:** A grid of pairwise scatter plots and univariate distributions.
-   **Grouped multivariable analysis:** Compares several metrics across categories or combinations of categories.

## 8.3 Work performed

-   Examined multiple variables together.
-   Used correlation-based visual exploration.
-   Compared patterns across business dimensions.
-   Considered whether apparent relationships could be explained by other variables or by the structure of the data.

## 8.4 Key learning

Multivariate analysis provides a broader view of the data, but visual patterns and correlations still require business context and should not automatically be interpreted as causal relationships.

# 9. Topic 6.5: Outlier Analysis

## 9.1 Definition

An outlier is an observation that is unusually far from the rest of the observations. It may represent an error, a rare but valid event, or a special business process.

An outlier is a signal to investigate, not an automatic instruction to delete a record.

## 9.2 IQR method

The interquartile range is:

`IQR = Q3 - Q1`

The commonly used 1.5-IQR screening bounds are:

-   Lower bound: `Q1 - 1.5 * IQR`
-   Upper bound: `Q3 + 1.5 * IQR`

Values outside these bounds are flagged as potential outliers.

## 9.3 Z-score method

A Z-score expresses how many standard deviations an observation is from the mean:

`Z = (X - Mean) / Standard Deviation`

An absolute Z-score greater than 3 is sometimes used as a screening threshold. This rule is not universal and can be less suitable for highly skewed distributions.

## 9.4 Work performed

-   Examined numerical distributions and box plots.
-   Investigated extreme transaction quantities and prices.
-   Considered whether unusual values could reflect legitimate retail activity or operational transactions.
-   Avoided removing observations solely because they were statistically extreme.

## 9.5 Key learning

Outlier treatment depends on the analytical question. A transaction that is unsuitable for a typical-product analysis may still be important evidence of an unusual business event.

# 10. Topic 6.6: Missing-Data Analysis

## 10.1 Definition

Missing data occurs when an expected value is not recorded. Missingness can affect summaries, comparisons, and customer-level analyses.

## 10.2 Missingness mechanisms

-   **MCAR (Missing Completely At Random):** Missingness is unrelated to observed or unobserved data.
-   **MAR (Missing At Random):** Missingness is related to observedvariables, after accounting for those variables, but not to the missing value itself.
-   **MNAR (Missing Not At Random):** Missingness depends on the missing value or on unobserved factors.

These mechanisms describe assumptions about why data is missing. They cannot usually be established from a simple count of missing values alone.

## 10.3 Common handling approaches

-   Remove rows when the missing information is essential and removal is justified.
-   Remove columns when they are unsuitable or uninformative for the analysis.
-   Impute numerical values using methods such as mean or median when appropriate.
-   Impute categorical values using a meaningful category or a suitable statistical method.
-   Retain records when other fields remain useful for the business question.

## 10.4 Findings

  Column          Missing values   Approximate percentage
  ------------- ---------------- ------------------------
  Description              4,382                    0.41%
  Customer ID            243,007                   22.76%

## 10.5 Analytical decision

Transactions without a Customer ID can still contribute to transaction-level sales analysis when their other fields are suitable. They cannot be reliably assigned to a known customer for customer-level RFM analysis.

# 11. Topic 6.7: Data-Quality Analysis

## 11.1 Definition

Data-quality analysis evaluates whether data is fit for its intended purpose. A record may be valid for one analysis and unsuitable for another.

## 11.2 Data-quality dimensions

-   **Completeness:** Required values are present.
-   **Accuracy:** Values correctly represent the underlying event.
-   **Consistency:** Values follow consistent formats and conventions.
-   **Validity:** Values satisfy expected rules and constraints.
-   **Uniqueness:** Records do not contain unintended duplicates.
-   **Timeliness:** Data is sufficiently current for the intended use.

## 11.3 Investigations and findings

  Investigation                                Finding
  ---------------------------------------- -----------
  Combined raw records                       1,067,371
  Additional exact duplicate rows               34,335
  Rows belonging to duplicate groups            67,242
  Records after exact duplicate removal      1,033,036
  C-prefixed invoice records                    19,494
  Negative-price records                             5
  Zero-price records                             6,202
  StockCodes with multiple descriptions          1,214
  StockCodes without a known description           355

The two source worksheets overlap during December 2010. This overlap was considered when investigating duplicate records.

## 11.4 Important transaction observations

-   Of the 19,494 C-prefixed invoice records, 19,493 had negative quantities and one had a positive quantity.
-   There were also 3,457 negative-quantity records without a C prefix.
-   The five negative-price records were associated with `Adjust bad debt`.
-   Zero-price records require context and should not automatically be treated as invalid.
-   Special StockCodes investigated included `M`, `m`, `B`, `AMAZONFEE`, `BANK CHARGES`, `POST`, `DOT`, `ADJUST`, `D`, `C2`, and `S`.

## 11.5 Analytical decisions and limitations

-   The raw data was preserved.
-   Exact duplicates were removed from an analytical copy, not from the source workbook.
-   C-prefixed invoices were treated as cancellation-style transactions for the merchandise-sales filter.
-   Negative quantities without a C prefix were not automatically classified as customer returns.
-   Cancellation records could not reliably be matched to their original invoices in all cases. Therefore, an actual customer return rate cannot be confidently calculated from this dataset.
-   A StockCode with multiple descriptions was not automatically assumed to be erroneous; product descriptions and codes may change or be inconsistent in the source.

A data-quality summary is saved as `reports/data_quality_summary.csv`.

# 12. Topic 6.8: Business Metrics 

## 12.1 Definition

Business metrics convert transaction-level data into indicators that help evaluate business performance and support decisions.

Metrics must have clear definitions, appropriate denominators, and documented filtering rules.

## 12.2 Analytical sales dataset

A separate analytical dataset, `df_sales`, was created while preserving the original combined raw dataset.

The sales filter:

1.  Excluded invoices beginning with `C`.
2.  Retained rows with positive Quantity.
3.  Retained rows with positive Price.
4.  Excluded the identified special transaction codes.
5.  Removed exact duplicate records.

This produced 1,003,447 filtered sales records.

## 12.3 Metric definitions and formulas

**Revenue**

The sum of transaction-line quantity multiplied by unit price:

`Revenue = Sum(Quantity * Unit Price)`

**Total orders**

The number of distinct invoice identifiers in the filtered sales data.

**Average Order Value (AOV)**

Average revenue per order:

`AOV = Total Revenue / Total Orders`

**Units sold**

The sum of quantities in the filtered sales data.

**Average Selling Price (ASP)**

Quantity-weighted average selling price:

`ASP = Total Revenue / Total Units Sold`

**Identifiable customers**

The number of distinct non-missing Customer IDs.

**Purchase frequency**

Average number of orders per identifiable customer:

`Purchase Frequency = Total Orders / Identifiable Customers`

**Repeat purchase rate**

The percentage of identifiable customers with more than one order:

`Repeat Purchase Rate = Repeat Customers / Identifiable Customers * 100`

**Customer revenue contribution**

The proportion of total revenue generated by a customer or customer
group:

`Revenue Contribution = Group Revenue / Total Revenue * 100`

**Retention**

The proportion of customers from a defined starting group who return or remain active in a later period. The exact definition depends on the selected cohort and time window.

**Churn**

The proportion of customers considered inactive or lost under a stated business rule. Churn cannot be measured without defining inactivity and the observation period.

**Customer Lifetime Value (LTV)**

An estimate of the value generated by a customer over the customer relationship. A reliable estimate requires assumptions about future purchasing, retention, margin, and the time horizon.

**Customer Acquisition Cost (CAC)**

The cost of acquiring customers:

`CAC = Acquisition Costs / Number of Customers Acquired`

CAC requires acquisition-cost and customer-acquisition data.

## 12.4 Key results

  Metric                                                          Result
  ------------------------------------------- --------------------------
  Original records                                             1,067,371
  Filtered sales records                                       1,003,447
  Unique invoices                                                 39,529
  Identifiable customers                                           5,852
  Total merchandise revenue                               £19,646,574.86
  Average Order Value                                            £497.02
  Units sold                                                  11,188,195
  Average Selling Price                                            £1.76
  Repeat Purchase Rate                                            72.35%
  Average Purchase Frequency                    6.26 orders per customer
  Revenue contribution of top 10% customers                       63.89%
  UK revenue contribution                                         85.53%

November was the highest full month in both observed years. December 2011 is a partial month, with data only through December 9.

The highest-revenue products included:

-   Regency Cakestand 3 Tier: £330,590.32
-   White Hanging Heart T-Light Holder: £257,546.20
-   Paper Craft Little Birdie: £168,469.60

Paper Craft Little Birdie had an unusually large single-invoice quantity of 80,995 units and a matching cancellation reversal. Its revenue should therefore be interpreted with caution.

## 12.5 Limitations

The dataset does not include the marketing spend, website visits, or complete funnel information needed to calculate actual CAC or conversion rates. Those concepts were explored, but any values requiring unavailable data must be treated as hypothetical rather than observed business results.

# 13. Topic 6.9: Customer Segmentation

## 13.1 Definition

Customer segmentation divides customers into groups based on shared characteristics or behaviour. It helps a business understand different customer needs and develop targeted strategies.

Two approaches were implemented:

1.  RFM segmentation using business rules.
2.  K-Means clustering using an unsupervised machine-learning algorithm.

## 13.2 RFM analysis

RFM stands for Recency, Frequency, and Monetary.

-   **Recency:** How recently a customer made a purchase. In this project, it is measured as days since the customer's last observed purchase relative to the analysis snapshot date. Lower recency is more recent.
-   **Frequency:** How many distinct invoices are associated with the customer during the analysis period.
-   **Monetary:** The customer's total historical spending in the filtered sales data.

The snapshot date was set to one day after the maximum transaction date.

Only records with identifiable Customer IDs were included.

### RFM scoring

Customers were assigned scores based on their R, F, and M values.

-   Lower Recency values receive better recency scores.
-   Higher Frequency values receive better frequency scores.
-   Higher Monetary values receive better monetary scores.

Frequency was grouped using custom bands because quantile-based binning produced duplicate boundaries:

  Frequency score   Definition
  ----------------- ---------------------------------
  1                 One-time: 1 order
  2                 Occasional: 2 orders
  3                 Moderate: 3--4 orders
  4                 Frequent: 5--8 orders
  5                 Very Frequent: 9 or more orders

RFM scores were then mapped to business-oriented customer segments.

### RFM segment counts

  Segment                    Customers
  ------------------------ -----------
  Hibernating                    1,352
  Champions                      1,265
  Potential Loyalists              717
  Loyal Customers                  591
  Others                           521
  At Risk                          504
  Needs Attention                  456
  Recent One-Time Buyers           242
  Cannot Lose Them                 204
  **Total**                  **5,852**

### RFM interpretation

-   **Champions:** Recent, frequent, high-value customers.
-   **Loyal Customers:** Customers with established repeat-purchasing behaviour.
-   **Potential Loyalists:** Customers who may develop into more loyal buyers.
-   **At Risk / Cannot Lose Them:** Customers with historical purchasing value or frequency but relatively high recency.
-   **Hibernating:** Customers who have not purchased for a long time and generally have low engagement.
-   **Recent One-Time Buyers:** Customers with a recent purchase but only one observed order.

The exact segment rules are business-defined and should be interpreted using the RFM scoring logic in the notebook.

RFM outputs:

-   `reports/customer_rfm_segmentation.csv`
-   `reports/rfm_segment_profile.csv`

## 13.3 K-Means clustering

### Definition

K-Means is an unsupervised learning algorithm that partitions observations into K groups. It assigns each observation to the cluster with the nearest centroid and updates centroids iteratively.

### Features and preparation

The clustering features were:

-   Recency
-   Frequency
-   Monetary

Because these variables were highly skewed, `np.log1p` was applied. The transformed features were then standardised using `StandardScaler`.

### Selecting the number of clusters

The **Elbow Method** examines within-cluster variation as K increases. It looks for a point where adding more clusters produces diminishing improvements.

The **Silhouette Score** evaluates how similar an observation is to its own cluster compared with other clusters. A higher score generally indicates better separation and cohesion.

     K   Silhouette Score
  ---- ------------------
     2           0.438369
     3           0.347264
     4           0.364916
     5           0.342461
     6           0.336646
     7           0.302821
     8           0.294915
     9           0.290143
    10           0.288544

K = 2 had the highest silhouette score. K = 4 was selected as a practical candidate because it produced four interpretable and useful business groups. This is a business-oriented choice, not a claim that K = 4 is statistically optimal under every criterion.

### K-Means cluster profiles

  -------------------------------------------------------------------------
  Cluster            Customers        Average        Average        Average
                               Recency (days)      Frequency       Monetary
                                                    (orders) 
  ------------- -------------- -------------- -------------- --------------
  High-Value             1,187          28.04          19.17     £10,627.21
  Active                                                     
  Customers                                                  

  Hibernating            1,968         392.52           1.38        £316.95
  Customers                                                  

  Previously             1,451         227.86           5.07      £1,917.89
  Active                                                     
  Customers                                                  

  Recent                 1,246          28.22           3.03        £841.43
  Developing                                                 
  Customers                                                  
  -------------------------------------------------------------------------

### K-Means interpretation

-   **High-Value Active Customers:** Recent purchasers with high purchase frequency and monetary value.
-   **Hibernating Customers:** The least recently active group, with low frequency and low historical spending.
-   **Previously Active Customers:** Customers with meaningful historical purchasing activity but relatively high recency.
-   **Recent Developing Customers:** Recent purchasers with lower frequency and monetary value than the high-value active group.

K-Means outputs:

-   `reports/kmeans_customer_segments.csv`
-   `reports/kmeans_cluster_profile.csv`

## 13.4 RFM versus K-Means

RFM applies predefined business rules to customer metrics. K-Means discovers groups from similarities in the prepared numerical features.

The two methods answer related but different questions. Their segment counts and memberships are not expected to match.

## 13.5 Segmentation limitations

-   Customers without Customer IDs were excluded.
-   The first purchase in this dataset is the first observed purchase, not necessarily the customer's first-ever purchase.
-   Recency is relative to the historical dataset snapshot, not the present day.
-   RFM segment boundaries involve business judgement.
-   K-Means results depend on feature preparation, scaling, initialisation, and K.
-   These groups describe historical behaviour and should not be treated as current customer statuses.

# 14. Topic 6.10: Dashboarding with Power BI

## 14.1 Introduction

Power BI is a business intelligence tool used to connect to data, transform it, create a model, calculate measures, build reports, and share analytical findings.

Power BI Desktop is used to author reports locally. Power BI Service provides cloud-based publishing, workspace management, and sharing capabilities, subject to account and licensing requirements.

## 14.2 Tool setup

-   Installed Power BI Desktop.
-   Explored Report View, Table View, Model View, Power Query, and the Visualizations pane.

## 14.3 Data import and transformation

-   Imported both worksheets from the Online Retail II workbook.
-   Appended the two worksheets in Power Query to create a combined transaction query.
-   Renamed the combined query `Fact_Sales`.
-   Created `Fact_Sales_Clean` as an analytical copy and removed exact duplicate rows.
-   Preserved the original combined table.

## 14.4 Data modelling

### Fact table

A fact table stores measurable business events or transactions.
`Fact_Sales_Clean` is the central transaction table used in the report.

### Dimension table

A dimension table stores descriptive attributes used to filter, group, and analyse facts.

The following dimensions were created:

-   `Dim_Date`: Calendar dates and date attributes.
-   `Dim_RFM_Segmentation`: Customer RFM metrics, scores, and segments.
-   `Dim_KMeans_Segmentation`: Customer K-Means cluster assignments and metrics.

### Star schema and relationships

A star schema places a central fact table at the centre, connected to
dimension tables.

Active, single-direction relationships were created:

1.  `Dim_Date[Date]` to `Fact_Sales_Clean[Invoice_Date]`
2.  `Dim_RFM_Segmentation[Customer ID]` to `Fact_Sales_Clean[Customer ID]`
3.  `Dim_KMeans_Segmentation[Customer ID]` to `Fact_Sales_Clean[Customer ID]`

A date-only `Invoice_Date` column was created in the fact table so it could relate to the date dimension.

The RFM and K-Means tables are separate dimensions. With single-direction relationships, a slicer from one segmentation dimension does not automatically filter visuals built directly from the other segmentation dimension. This is expected in the current model.

## 14.5 Calculated columns and sales eligibility

Calculated columns were created in `Fact_Sales_Clean`:

-   `Is_Cancellation`: Identifies invoice numbers beginning with `C`.
-   `Is_Positive_Transaction`: Checks that Quantity and Price are positive.
-   `Is_Special_Code`: Identifies the specified special transaction codes.
-   `Is_Eligible_Sale`: Combines the conditions to identify eligible merchandise sales.

These rules were designed to match the Python `df_sales` filtering logic.

## 14.6 DAX measures

DAX (Data Analysis Expressions) is the formula language used by Power BI for measures, calculated columns, and calculated tables.

A **measure** is evaluated dynamically in the current filter context. For example, selecting a year or country changes the measure's result.

Measures created include:

**Sales measures** - Filtered Revenue - Filtered Orders - Filtered Customers - Filtered AOV

**RFM measures** - RFM Customer Count - Total RFM Segments - Average Customer Monetary Value - Average Recency - Average Purchase Frequency

**K-Means measures** - KMeans Customer Count - KMeans Total Customers - KMeans Total Clusters - KMeans Average Monetary - KMeans Average Recency - KMeans Average Frequency

Example: filtered revenue

``` dax
Filtered Revenue =
CALCULATE(
    SUMX(
        Fact_Sales_Clean,
        Fact_Sales_Clean[Quantity] *
        Fact_Sales_Clean[Price]
    ),
    Fact_Sales_Clean[Is_Eligible_Sale] = TRUE()
)
```

Example: filtered average order value

``` dax
Filtered AOV =
DIVIDE(
    [Filtered Revenue],
    [Filtered Orders],
    0
)
```

`SUMX` iterates over rows and evaluates an expression. `CALCULATE` evaluates an expression under modified filter context. `DIVIDE` safely handles division by zero or blank denominators.

## 14.7 Visualisations and dashboard design

Visuals used:

-   Card visuals for KPIs.
-   Line chart for monthly revenue trends.
-   Clustered bar charts for category comparisons.
-   Slicers for interactive filtering.

### Report page 1: Sales Performance

Includes:

-   Filtered Revenue
-   Filtered Orders
-   Filtered Customers
-   Filtered Average Order Value
-   Monthly Revenue Trend
-   Revenue Contribution by Country
-   Top 10 Products by Revenue
-   Year slicer
-   Country slicer

### Report page 2: Customer Segmentation

**RFM analysis** - Customer Distribution by RFM Segment - Average Historical Spend per Customer by RFM Segment - Average Recency by RFM Segment - Average Purchase Frequency by RFM Segment - Total RFM Customers KPI - Total RFM Segments KPI - Average Historical Spend per Customer KPI - RFM Segment slicer

**K-Means analysis** - Customer Distribution by K-Means Cluster - Average Historical Spend per Customer by K-Means Cluster - Average Recency by K-Means Cluster - Average Frequency by K-Means Cluster - K-Means Total Customers KPI - K-Means Total Clusters KPI - K-Means Average Monetary KPI - K-Means Cluster slicer

## 14.8 Dashboard validation

Power BI filtered sales measures were compared with Python results.

  Metric                   Python result   Power BI result
  --------------------- ---------------- -----------------
  Revenue                 £19,646,574.86    £19,646,574.86
  Orders                          39,529            39,529
  Customers                        5,852             5,852
  Average Order Value            £497.02           £497.02

RFM and K-Means segment counts and profile metrics were also checked against the Python outputs.

Year, Country, RFM Segment, and K-Means Cluster slicers were tested.

## 14.9 Publishing and sharing

The report was saved locally as:

`PowerBI_Basics_Based_On_Online_Retail_II.pbix`

The report was exported to PDF and saved as:

`exports/PowerBI_Online_Retail_II_Dashboard.pdf`

The PDF contains both report pages. PDF export is static: slicers and other interactive report controls do not remain functional in the PDF. The `.pbix` file retains the editable report and interactive visuals when opened in Power BI Desktop.

Cloud publishing through Power BI Service was not completed because the available account was a personal Outlook account and the sign-in workflow requested a work or school account. No additional licence or subscription was purchased.

## 14.10 Final dashboard project 

The final dashboard project will consolidate the work from Phase 6 into a coherent portfolio deliverable. It should explain the business questions, analytical workflow, data-quality decisions, key findings, segmentation results, dashboard design, and limitations.

# 15. Overall Project Findings

The project demonstrates how retail transaction records can be transformed into business insights.

Key findings include:

1.  The source data contains important quality considerations, including duplicate records, missing Customer IDs, cancellation-style invoices, and unusual transaction values.
2.  The filtered merchandise-sales dataset contains approximately £19.65 million in revenue.
3.  The United Kingdom contributed 85.53% of filtered merchandise revenue.
4.  The top 10% of identifiable customers contributed 63.89% of revenue.
5.  The repeat purchase rate among identifiable customers was 72.35%.
6.  RFM analysis classified 5,852 identifiable customers into nine business-oriented segments.
7.  K-Means clustering classified the same customer population into four data-driven groups.
8.  Both segmentation approaches highlighted the importance of retaining high-value customers and investigating inactive customers.
9.  Power BI reproduced the key Python sales metrics and provided interactive report pages.

# 16. Important Assumptions and Limitations

-   The original source data is preserved; analytical filtering is performed on derived copies.
-   Exact duplicate removal is documented and does not imply that every repeated-looking transaction is invalid.
-   C-prefixed invoices are treated as cancellation-style transactions for the sales filter.
-   Negative quantities without a C prefix are not automatically classified as returns.
-   Cancellation records cannot all be reliably matched to original invoices.
-   Missing Customer IDs are excluded from customer-level segmentation but may remain useful for transaction-level analysis.
-   CAC and conversion metrics requiring unavailable marketing or website data cannot be presented as observed business results.
-   RFM definitions and segment thresholds involve business judgement.
-   K-Means cluster selection balances statistical evaluation and business interpretability.
-   All customer segmentation describes the historical dataset snapshot, not current customer behaviour.

# 17. Key Learning Outcomes

By completing this phase, I developed practical experience in:

-   Inspecting and understanding a real-world dataset.
-   Performing univariate, bivariate, and multivariate analysis.
-   Using descriptive statistics and visualisations.
-   Investigating outliers and missing-data mechanisms.
-   Assessing data quality and documenting analytical decisions.
-   Defining and calculating business metrics.
-   Applying RFM customer segmentation.
-   Implementing K-Means clustering and evaluating cluster quality.
-   Building Power BI data models and relationships.
-   Writing DAX measures and calculated columns.
-   Creating interactive dashboards and slicers.
-   Validating Power BI results against Python calculations.
-   Exporting and documenting analytical reports.

