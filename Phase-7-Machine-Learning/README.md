# Phase 7 — Machine Learning

## Overview

This phase covers the fundamental concepts and practical implementation of Machine Learning algorithms using Python and Scikit-learn.

The objective was to understand how different machine learning algorithms work, when to use them, how to evaluate their performance, and how to interpret their results in the context of business problems.

The practical exercises primarily used the Employee Attendance dataset developed and explored in earlier phases of this project.

The phase covered both supervised and unsupervised learning, including regression, classification, clustering, and dimensionality reduction.

---

## 1. Topics Covered

### 7.1 Machine Learning Problem Formulation
- Understanding machine learning problems and translating business questions into ML problems.
- Regression, classification, clustering, and ranking.
- Supervised vs. unsupervised learning.

### 7.2 Features and Targets
- Understanding independent variables (features) and dependent variables (target).
- Selecting appropriate features for a prediction problem.
- Understanding data leakage and why prediction-time availability matters.

### 7.3 Train, Validation and Test Split
- Training data for model fitting.
- Validation data for model selection and hyperparameter tuning.
- Test data for final model evaluation.
- Understanding stratified and chronological splitting.

### 7.4 Baselines
- Understanding why baseline models are necessary.
- Regression baselines using mean and median predictions.
- Classification baselines using the majority class.
- Comparing machine learning models against simple benchmarks.

### 7.5 Linear Regression
- Simple and multiple linear regression.
- Understanding coefficients, intercepts and residuals.
- Mean Squared Error (MSE), Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and R².
- Understanding the assumptions of linear regression.

### 7.6 Gradient Descent
- Understanding gradient descent and loss minimization.
- Learning rate and convergence.
- Batch Gradient Descent, Stochastic Gradient Descent (SGD), and Mini-batch Gradient Descent.
- Implementing gradient descent manually using NumPy.
- Using Scikit-learn's SGDRegressor.

### 7.7 Regularization
- Understanding overfitting and underfitting.
- Ridge Regression (L2 regularization).
- Lasso Regression (L1 regularization).
- Elastic Net (combination of L1 and L2).
- Understanding how regularization strength affects model coefficients.

### 7.8 Logistic Regression
- Logistic Regression for classification.
- Sigmoid function and predicted probabilities.
- Decision thresholds and classification boundaries.
- Precision, Recall, F1-score, confusion matrix and ROC-AUC.
- Understanding class imbalance and why accuracy can be misleading.

### 7.9 Decision Trees
- Understanding root nodes, branches and leaf nodes.
- Gini impurity and entropy.
- Controlling tree complexity using parameters such as max_depth and min_samples_leaf.
- Understanding overfitting in decision trees.
- Class weighting for imbalanced classification.

### 7.10 Random Forests
- Ensemble learning using multiple decision trees.
- Bootstrap sampling and random feature selection.
- Majority voting for classification.
- Understanding feature importance and Random Forest hyperparameters.

### 7.11 Boosting
- Understanding sequential ensemble learning.
- AdaBoost and Gradient Boosting concepts.
- Learning rate and number of estimators.
- Understanding how boosting attempts to correct errors made by earlier learners.

### 7.12 XGBoost, LightGBM and CatBoost
- Understanding popular gradient boosting frameworks.
- Implementing XGBoost, LightGBM and CatBoost classifiers.
- Understanding important model parameters.
- Comparing their performance using classification metrics.

### 7.13 K-Nearest Neighbors (KNN)
- Understanding distance-based classification and regression.
- Selecting the number of neighbors (K).
- Euclidean distance and feature scaling.
- One-hot encoding categorical features.
- Experimenting with different K values.

### 7.14 Support Vector Machines (SVM)
- Hyperplanes, margins and support vectors.
- Linear and nonlinear decision boundaries.
- Kernel trick and RBF kernel.
- Understanding C and gamma parameters.
- Evaluating SVM using classification metrics and ROC-AUC.

### 7.15 Naive Bayes
- Bayes' theorem and conditional probability.
- Understanding the conditional independence assumption.
- Gaussian, Multinomial and Bernoulli Naive Bayes.
- Laplace smoothing and the alpha parameter.
- Implementing Bernoulli Naive Bayes.

### 7.16 Unsupervised Learning
- Understanding supervised vs. unsupervised learning.
- Discovering patterns and structures without target labels.
- Clustering, dimensionality reduction, anomaly detection and association rules.
- Understanding the importance of interpreting discovered groups.

### 7.17 K-Means
- Understanding centroids and cluster assignments.
- K-Means++ initialization.
- Selecting K using the Elbow Method.
- Understanding inertia and Silhouette Score.
- Feature scaling and cluster interpretation.

### 7.18 DBSCAN
- Density-based clustering.
- Understanding core, border and noise points.
- Understanding eps and min_samples.
- Identifying isolated observations.
- Experimenting with different parameter combinations.

### 7.19 Principal Component Analysis (PCA)
- Understanding dimensionality reduction.
- Principal components and explained variance.
- Understanding component loadings.
- Transforming original features into principal components.
- Visualizing high-dimensional data using fewer dimensions.

---

## 2. Practical Implementations

The following algorithms and techniques were implemented using Python, NumPy, Pandas and Scikit-learn, with additional boosting libraries.

### 2.1 Regression

A Linear Regression experiment was performed to predict employee working hours.

**Features used:**
- Department
- Day of Week
- Attendance Status

**Target:**
- Working Hours

Categorical variables were transformed using OneHotEncoder. A pipeline was created using ColumnTransformer and LinearRegression.

The dataset was split into training and testing sets using an 80/20 split.

#### Linear Regression results

| Metric | Result |
|---|---:|
| MAE | 0.8411 |
| MSE | 1.2721 |
| RMSE | 1.1279 |
| R² | -0.1420 |

A DummyRegressor using the mean strategy was also implemented.

| Metric | Baseline Result |
|---|---:|
| MAE | 0.7764 |
| R² | -0.0234 |

**Observation:** Linear Regression performed worse than the simple mean baseline. The selected features did not provide sufficient predictive information for this experiment.

### 2.2 Gradient Descent

Gradient Descent was implemented manually using NumPy.

A simple dataset was used:

- X = [1, 2, 3, 4, 5]
- y = [2, 4, 6, 8, 10]

The model successfully learned a slope close to 2 and an intercept close to 0.

Different learning rates were tested:

| Learning Rate | Behaviour |
|---|---|
| 0.001 | Slow convergence |
| 0.01 | Better convergence |
| 0.1 | Divergence |

Scikit-learn's SGDRegressor was also implemented to understand stochastic gradient descent in practice.

### 2.3 Regularization

Linear Regression, Ridge, Lasso and Elastic Net were compared using the same train/test split.

| Model | MAE | MSE | RMSE | R² |
|---|---:|---:|---:|---:|
| Linear Regression | 0.8411 | 1.2721 | 1.1279 | -0.1420 |
| Ridge | 0.8171 | 1.2460 | 1.1162 | -0.1186 |
| Lasso | 0.7888 | 1.2222 | 1.1055 | -0.0972 |
| Elastic Net | 0.8028 | 1.2372 | 1.1123 | -0.1107 |

**Observation:** Lasso performed best among the four regression models in this experiment. However, all four models performed worse than the mean baseline.

The experiment also demonstrated how Lasso can shrink some coefficients to exactly zero.

### 2.4 Classification

The classification problem was formulated as predicting whether an attendance record represented an absence.

**Target definition:**
- Absent = 1
- Non-absent = 0

The dataset contained:
- 20 absence records.
- 135 non-absence records.

On Leave records were treated as non-absence for this initial experiment.

Department and Day of Week were used as features.

The data was divided using an 80/20 stratified train/test split.

The following classification algorithms were implemented:

1. Logistic Regression
2. Decision Tree
3. Balanced Decision Tree
4. Random Forest
5. Gradient Boosting
6. XGBoost
7. LightGBM
8. CatBoost
9. KNN
10. SVM
11. Bernoulli Naive Bayes

#### Classification model comparison

| Model | Accuracy | Absence Recall | ROC-AUC |
|---|---:|---:|---:|
| Logistic Regression | 87.10% | 0% | 0.500 |
| Decision Tree | 87.10% | 0% | 0.500 |
| Balanced Decision Tree | 41.94% | 75% | 0.579 |
| Random Forest | 87.10% | 0% | 0.597 |
| Gradient Boosting (100 estimators) | 87.10% | 0% | 0.560 |
| XGBoost | 87.10% | 0% | 0.644 |
| LightGBM | 87.10% | 0% | 0.769 |
| CatBoost | 87.10% | 0% | 0.736 |
| KNN (K=5) | 83.87% | 0% | 0.648 |
| SVM (C=1) | 87.10% | 0% | 0.505 |
| Bernoulli Naive Bayes | 87.10% | 0% | 0.597 |

**Important observations:**

- Most models achieved approximately 87% accuracy but failed to identify any absences at their default classification thresholds.
- This was primarily influenced by class imbalance.
- The majority-class baseline itself achieves 87.10% accuracy by predicting every record as non-absent.
- A balanced Decision Tree achieved 75% absence recall but had substantially lower accuracy.
- LightGBM achieved the highest ROC-AUC among the initial classification model configurations.
- These results do not establish that LightGBM is the best model. The test set contained only four actual absences, making the comparison highly sensitive to individual predictions.

#### Additional classification experiments

**Logistic Regression:**
- The default 0.5 threshold produced zero absence predictions.
- Reducing the threshold to 0.15 increased absence recall to 50%.
- This demonstrated the trade-off between precision and recall.

**Decision Tree:**
- Class weighting was tested.
- Balanced class weights increased absence recall from 0% to 75%, but reduced accuracy.

**Gradient Boosting:**
- Different learning rates and numbers of estimators were tested.
- With learning_rate=0.01, ROC-AUC increased from 0.519 at 50 estimators to 0.671 at 300 estimators.
- Absence recall remained zero at the default threshold.

**KNN:**
- K values of 3, 5, 7, 9 and 11 were tested.
- Absence recall remained zero for all tested values.

**SVM:**
- Different C values were tested.
- C values of 0.01, 0.1, 1, 10 and 100 were compared.
- The highest ROC-AUC among these experiments was 0.560 at C=0.01.
- Absence recall remained zero.

**Naive Bayes:**
- Bernoulli Naive Bayes was implemented using one-hot encoded categorical features.
- Laplace smoothing was applied using alpha=1.0.

---

## 3. Unsupervised Learning — Practical Implementations

The unsupervised learning exercises used employee-level attendance metrics derived from the Employee Attendance dataset.

The original attendance records were aggregated by Employee_ID.

The resulting dataset contained 10 employees.

### 3.1 Feature Engineering

Three features were created:

**Attendance Rate**

(Present Count + Late Count) / Total Records

**Late Rate**

Late Count / Total Records

**Absence Rate**

Absent Count / Total Records

These features were standardized using StandardScaler before clustering and PCA.

For this exercise, On Leave records remained in the denominator but were not included in the attendance or absence numerators. This is a simplified definition and should be reconsidered for a real HR analysis.

### 3.2 K-Means Clustering

K-Means was implemented with:

- n_clusters = 3
- init = k-means++
- n_init = 10
- random_state = 42

The Elbow Method was studied to understand how inertia changes with the number of clusters.

The three resulting clusters were interpreted using their average attendance metrics.

| Cluster | Employees | Attendance Rate | Late Rate | Absence Rate |
|---|---:|---:|---:|---:|
| 0 | 2 | 73.2% | 26.8% | 19.6% |
| 1 | 6 | 88.7% | 14.0% | 4.8% |
| 2 | 2 | 70.6% | 2.9% | 17.6% |

**Cluster interpretation:**

- Cluster 0: Employees with relatively frequent lateness and absences.
- Cluster 1: Employees with generally consistent attendance.
- Cluster 2: Employees with relatively frequent absences but low lateness.

### 3.3 DBSCAN Clustering

DBSCAN was implemented using the standardized attendance features.

Initial parameters:

- eps = 0.8
- min_samples = 2

The resulting groups were:

- Cluster 0: E108 and E109.
- Noise (-1): Remaining eight employees.

Different eps values were tested:

| eps | Number of Clusters | Noise Points |
|---:|---:|---:|
| 0.8 | 1 | 8 |
| 1.0 | 1 | 6 |
| 1.2 | 1 | 6 |
| 1.5 | 3 | 2 |
| 2.0 | 1 | 0 |

Different min_samples values were also tested while keeping eps=1.5:

| min_samples | Number of Clusters | Noise Points |
|---:|---:|---:|
| 2 | 3 | 2 |
| 3 | 1 | 6 |
| 4 | 1 | 6 |
| 5 | 0 | 10 |

**Observation:** DBSCAN is sensitive to its eps and min_samples parameters. Noise points are observations that do not belong to a sufficiently dense cluster; they are not necessarily erroneous records or problematic employees.

### 3.4 Principal Component Analysis (PCA)

PCA was implemented using the three standardized employee attendance features.

The original dataset had three dimensions:

1. Attendance Rate
2. Late Rate
3. Absence Rate

PCA was used to reduce the dataset to two principal components.

| Component | Explained Variance |
|---|---:|
| PC1 | 59.18% |
| PC2 | 32.95% |
| **Total** | **92.13%** |

The two components retained approximately 92.13% of the original variance.

#### PCA Loadings

| Original Feature | PC1 | PC2 |
|---|---:|---:|
| Attendance Rate | -0.701 | -0.107 |
| Late Rate | -0.124 | 0.992 |
| Absence Rate | 0.703 | 0.068 |

**Interpretation:**

- PC1 primarily captures the contrast between attendance and absence rates.
- PC2 primarily captures late-arrival behaviour.

The signs of principal components are arbitrary; their relative directions and magnitudes are what matter.

---

## 4. Practical Business Analysis — Employee Attendance Segmentation

An additional business analysis exercise was performed by combining the results of K-Means, DBSCAN and PCA.

### Business Question

Can we segment employees based on attendance behaviour and identify different patterns that may require different HR interventions?

### Methodology

1. Aggregate attendance records at employee level.
2. Engineer attendance, late and absence rates.
3. Standardize the features.
4. Apply K-Means to identify employee segments.
5. Apply DBSCAN to identify dense groups and isolated observations.
6. Apply PCA to reduce dimensions and interpret the major patterns.
7. Combine the results to develop business observations and potential recommendations.

### Employee Segment Distribution

| K-Means Cluster | Employee Count | Percentage |
|---|---:|---:|
| Cluster 0 | 2 | 20% |
| Cluster 1 | 6 | 60% |
| Cluster 2 | 2 | 20% |

### Business Findings

**Cluster 0 — Frequent lateness and absence**
- Represents 20% of employees.
- Average attendance rate: 73.2%.
- Average late rate: 26.8%.
- Average absence rate: 19.6%.

Potential action: Investigate recurring lateness and absence patterns and understand whether scheduling, commuting or other factors contribute.

**Cluster 1 — Generally consistent attendance**
- Represents 60% of employees.
- Average attendance rate: 88.7%.
- Average late rate: 14.0%.
- Average absence rate: 4.8%.

Potential action: Maintain existing practices and investigate opportunities to improve punctuality.

**Cluster 2 — Absence-dominated pattern**
- Represents 20% of employees.
- Average attendance rate: 70.6%.
- Average late rate: 2.9%.
- Average absence rate: 17.6%.

Potential action: Investigate absence patterns separately from punctuality and understand whether approved leave or other circumstances explain the observations.

### Business Conclusion

The employee attendance segmentation analysis identified three distinct attendance behaviour groups.

The largest segment, representing 60% of employees, demonstrates relatively consistent attendance, with an average attendance rate of 88.7%.

The remaining 40% of employees fall into two distinct segments. One segment exhibits both frequent lateness and absences, while the other exhibits relatively frequent absences but very low lateness.

These findings suggest that attendance improvement initiatives should consider different employee attendance patterns rather than applying a uniform approach.

Further investigation into the underlying reasons for these patterns is recommended before designing interventions.

### Limitations

- The employee-level analysis contains only 10 employees.
- Each employee has a relatively limited number of attendance records.
- Attendance and absence rates are mathematically related, so the three clustering features are not independent.
- The treatment of On Leave records affects the calculated attendance metrics.
- PCA preserves variance, not necessarily information relevant to a particular business outcome.
- DBSCAN results depend heavily on parameter selection.
- Clustering identifies patterns but does not explain their underlying causes.
- The results are illustrative and should not be used directly for actual HR decisions.

---

## 5. Key Learnings from Phase 7

1. A machine learning problem must be formulated correctly before selecting an algorithm.
2. Feature engineering and target selection are critical to model performance.
3. Data leakage can produce misleadingly strong model results.
4. Baseline models are essential for evaluating whether a machine learning model adds value.
5. High accuracy does not necessarily mean a classification model is useful, particularly with imbalanced classes.
6. Precision, recall, F1-score and ROC-AUC provide additional information beyond accuracy.
7. Regularization helps control model complexity and can reduce overfitting.
8. Different algorithms have different assumptions, strengths and limitations.
9. Hyperparameter tuning can influence model performance, but cannot compensate for poor-quality features.
10. Scaling is important for distance-based algorithms such as KNN, SVM, K-Means and DBSCAN.
11. K-Means requires the number of clusters to be specified, whereas DBSCAN identifies clusters based on density.
12. PCA reduces dimensionality while retaining as much variance as possible.
13. PCA does not create clusters or establish causal relationships.
14. Model evaluation and business interpretation are both essential parts of a data scientist's work.

---

## 6. Tools and Libraries Used

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- XGBoost
- LightGBM
- CatBoost
