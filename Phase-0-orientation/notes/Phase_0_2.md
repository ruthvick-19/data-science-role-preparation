# 0.2 — Understanding the Data Lifecycle

## What is the Data Lifecycle?

The data lifecycle describes how data moves from generation through collection, storage, processing, analysis, use, deployment, and monitoring.

## Life Cycle Explained
### 1 Data Generation
Data is created through activities, transactions, observations, or systems.
#### Examples:
- Users: orders, searches, clicks, ratings, reviews
- Applications: application events, logs, errors, sessions
- Businesses: sales, invoices, transactions, inventory
- Machines: temperature, GPS, sensor readings
- External sources: government datasets, weather, market data, third-party APIs

### 2 Data Collection
Generated data needs to be captured and brought into systems.
#### Example:
          Customer places order
               ↓
          Application sends information
               ↓
          Backend receives information
               ↓
          Order data is recorded
Data can be collected through:
- application databases
- APIs
- event tracking systems
- logs
- sensors
- third-party integrations

### 3 Data Storage
Data needs to be stored somewhere.
#### Operational Database
Typically supports application transactions.
Examples: Customers, Orders, Payments, Restaurants
#### Data Warehouse
Primarily designed for analytics and reporting.
Example: "How many orders did Bangalore receive last month?"

#### Data Lake
Designed to store large volumes of data in different forms.
Examples: CSV, JSON, Images, Logs, Audio, Parquet

#### Basic Distinction
| Storage        | Typical purpose                  |
| -------------- | -------------------------------- |
| Database       | Application operations           |
| Data Warehouse | Analytics/reporting              |
| Data Lake      | Large volumes of varied/raw data |

### 4 Data Processing
Raw/collected data may require processing.

#### Common tasks:
- remove duplicates
- handle missing values
- validate records
- standardize formats
- filter invalid records
- join datasets
- correct data types

#### Important:
Don't automatically remove data just because it looks unnecessary.
Whether something is useful depends on the problem being solved.

### 5 Data Transformation
Transformation changes data into a more useful form.

#### Example:
- Raw: customer_id, order_id, order_date, quantity, price, discount
- Transformed: customer_id, monthly_order_count, monthly_spend, average_order_value
#### Common transformations:
- aggregation
- joining datasets
- date conversion
- currency conversion
- creating categories
- calculating metrics
- creating features

### 5.5 ETL vs ELT
ETL/ELT are patterns for moving and transforming data.
#### ETL
Extract → Transform → Load
          Source
            ↓
          Extract
            ↓
          Transform
            ↓
          Load
            ↓
          Warehouse

#### ELT
Extract → Load → Transform
          Source
            ↓
          Extract
            ↓
          Load
            ↓
          Warehouse/Lake
            ↓
          Transform

### 6 Data Analysis
Now we can use the prepared data to answer questions.

#### Examples:
- What happened?
- Where did it happen?
- Who was affected?
- When did it happen?
- What patterns exist?
- What factors appear associated with the outcome?

#### Common activities include:
- exploratory data analysis (EDA)
- aggregation
- visualization
- statistical analysis
- hypothesis testing

### 7 Modeling
Modeling is used when it provides additional value.

#### Examples:
- Prediction: Which customers are likely to churn?
- Classification: Is this transaction fraudulent?
- Recommendation: Which products should we recommend?
- Forecasting: How many orders are expected next month?

#### Important:
The business question determines whether modeling is appropriate and what type of model is required.

### 8 Decision / Application
The result should ultimately support some action.

#### Example:
Analysis
   ↓
Delivery times strongly associated with lower repeat purchases
   ↓
Improve delivery operations
   ↓
Higher customer retention

### 9 Deployment
If a solution needs to be used continuously, it may be deployed into a production system.

#### Example:
Customer places order
       ↓
Transaction data
       ↓
Fraud model
       ↓
Risk score
       ↓
Approve / Review / Reject

### 10 Monitoring
After deployment, systems need to be monitored for below

- Data quality: missing values, invalid values, unexpected distributions
- Data drift: Input data changes over time.
- Model performance: accuracy, precision, recall, other appropriate metrics
- Business performance: revenue, conversion, retention, fraud losses
- System performance: failures, latency, availability

The lifecycle is therefore continuous:
          Deploy
            ↓
          Monitor
            ↓
          Detect issue
            ↓
          Investigate
            ↓
          Improve
            ↓
          Redeploy

---
