# 📂 Insurance Claims Risk Modeling Project

This repository contains the Python scripts used for an insurance claims risk modeling project, focusing on predicting both the **probability** of a claim (classification) and the **severity** of a claim (regression) to calculate a final risk-adjusted premium.

The project is structured around three main phases: Data Preprocessing, Statistical Analysis, and Model Training/Deployment.

---

## ⚙️ Core Scripts

### 1. `Pre_Processor.py`

This script contains functions necessary for cleaning, preparing, and transforming the raw insurance data into a format suitable for machine learning models.

| Function | Description | Key Features |
| :--- | :--- | :--- |
| `cleaner(df, date_columns)` | Performs initial data cleaning, handles duplicates, and converts specified columns to date objects. | Identifies **numerical**, **categorical**, and **date** column types for subsequent processing. |
| `preprocess_data(df, numerical_features, categorical_features, target_col)` | Implements the main feature engineering and preparation steps for modeling. | **Handles Missing Values:** Uses median imputation for numerical features and 'Unknown' for categorical features. |
| | | **Categorical Encoding:** Uses **One-Hot Encoding** directly for low-cardinality features. For high-cardinality features (more than 20 unique values), it applies **Top-Category Encoding** by grouping all but the top 10 categories into an 'Other' bucket before OHE. |

---

### 2. `Stastistical_processor.py`

This script provides functions for conducting fundamental statistical hypothesis tests to compare different policyholder groups (e.g., comparing claim rates between two regions). This is crucial for exploratory data analysis (EDA) and feature selection.

| Function | Description | Hypothesis Test Used |
| :--- | :--- | :--- |
| `perform_ttest(group_a, group_b, ...)` | Compares the **means** of a numerical metric (e.g., Claim Severity or Premium) between two independent groups. | **Independent Samples t-test (Welch's t-test):** Assumes unequal variances (`equal_var=False`). |
| | | Calculates **Cohen's d** as the effect size metric. |
| `perform_chi2_test(group_a, group_b, ...)` | Compares the **proportions** or distribution of a categorical metric (e.g., Claim Incidence / Frequency) between two independent groups. | **Chi-Square Test of Independence** ($\chi^2$ test).  |

---

### 3. `model_deploy.py`

This script outlines the function used to deploy the trained models (both classification and regression) to calculate a final, risk-adjusted premium for a new policyholder.

| Function | Description | Premium Calculation Logic |
| :--- | :--- | :--- |
| `predict_premium(policy_data, prob_model, severity_model, scaler)` | Takes a new policy's features and the trained models to calculate the estimated premium. | 1. **Probability Prediction:** Uses the classification model (`prob_model`) to estimate $P(\text{Claim})$. |
| | | 2. **Severity Prediction:** If $P(\text{Claim}) > 0.1$ (threshold), uses the regression model (`severity_model`) to predict $\text{Expected Severity}$. |
| | | 3. **Base Premium:** $\text{Base Premium} = P(\text{Claim}) \times \text{Expected Severity}$ (Pure Premium). |
| | | 4. **Final Premium:** Includes an expense ratio (15%) and a profit margin (10%) on top of the Base Premium. |

---

## 🛠️ Dependencies

The scripts rely on common Python libraries for data science and machine learning:

* `pandas`
* `numpy`
* `matplotlib.pyplot`
* `seaborn`
* `scipy` (specifically `scipy.stats` for `chi2_contingency`, `ttest_ind`, `mannwhitneyu`)
* `sklearn` (for various preprocessing and modeling tools like `StandardScaler`, `OneHotEncoder`, `LinearRegression`, `RandomForestRegressor`, etc.)
* `xgboost` (`xgb`)
* `shap`