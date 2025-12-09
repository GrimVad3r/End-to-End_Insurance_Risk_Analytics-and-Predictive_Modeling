## 📖 README: Pre_Processor.py

A foundational data cleaning and feature identification script for the KIAM8 Insurance Risk Analytics Project. This script prepares the raw insurance claims data for Exploratory Data Analysis (EDA) and subsequent machine learning model training.

## 📝 Script Overview

The Pre_Processor.py script contains a single function, cleaner, which performs essential data quality checks, data type conversions, and classification of columns (numerical, categorical, and date/time).

## 🚀 Key Features

Data Integrity: Removes duplicate rows to ensure a clean dataset.

Data Type Conversion: Safely converts specified columns into proper datetime objects, critical for time-series analysis (e.g., TransactionMonth).

Column Classification: Automatically identifies and separates columns into Numerical, Categorical, and Date/Time types, which is essential for feature selection and subsequent encoding steps in the machine learning pipeline.

Safety: Operates on a copy of the input DataFrame to prevent side-effects on the original data.

## 🛠️ Requirements

The script relies only on the pandas library for data manipulation.

Bash

pip install pandas

## ⚙️ Usage

The main functionality is encapsulated in the cleaner function, which accepts a DataFrame and a list of columns to be converted to date/time format.

Function Signature
Python

def cleaner(df: pd.DataFrame, date_columns: list) -> tuple:
    """
    Cleans the raw dataframe, converts date/time columns, and identifies column types.

    Args:
        df (pd.DataFrame): The raw input DataFrame.
        date_columns (list): A list of column names (strings) that should be 
                             converted to datetime objects.

    Returns:
        tuple: A tuple containing:
            - temp_df (pd.DataFrame): The cleaned and processed DataFrame.
            - numerical_cols (list): List of numerical column names.
            - categorical_cols (list): List of categorical column names.
            - converted_date_cols (list): List of successfully converted date column names.
    """
Example
To use the script, you would typically:

Import the function.

Load your raw data.

Specify date columns.

Call the cleaner function.

Python

import pandas as pd
from Pre_Processor import cleaner

# 1. Load your raw data
raw_data_path = 'data/raw_insurance_data.csv' 
df_raw = pd.read_csv(raw_data_path)

# 2. Specify columns that need to be date/time objects
date_cols_to_convert = ['TransactionMonth', 'VehicleIntroDate']

# 3. Call the cleaning function
df_cleaned, num_cols, cat_cols, date_cols = cleaner(df_raw, date_cols_to_convert)

print("\n--- Summary ---")
print(f"Cleaned Data Shape: {df_cleaned.shape}")
print(f"Example Numerical Column: {num_cols[0]}")
print(f"Example Categorical Column: {cat_cols[0]}")

# You can now proceed to use df_cleaned for EDA or feature engineering
# e.g., df_cleaned.to_csv('data/pre_processed_data.csv', index=False)
⏭️ Next Steps
The output of Pre_Processor.py is intended to be the input for the next stage of the Data Version Control (DVC) pipeline, followed by specific feature engineering steps (like calculating LossRatio and VehicleAge as performed in task-1.ipynb) and ultimately, model training.

## 📖 README: `Stastistical_processor.py`

This Python script provides two core functions for performing common statistical hypothesis tests: the **Independent T-Test** and the **Chi-Square Test**. It is designed to facilitate quick comparisons between two independent groups for either continuous (T-Test) or categorical (Chi-Square) data, with automatically calculated statistics, effect size, and a clear conclusion based on a significance level ($\alpha$) of 0.05.

-----

## 🚀 Key Functions

The script contains the following main functions:

### 1\. `perform_ttest(group_a, group_b, metric_name, group_a_name, group_b_name)`

This function performs an **Independent Two-Sample T-Test** (specifically Welch's T-Test, as it assumes unequal variances: `equal_var=False`) on two continuous datasets.

#### ⚙️ Parameters:

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `group_a` | pandas Series/array | The data for the first group (continuous values). |
| `group_b` | pandas Series/array | The data for the second group (continuous values). |
| `metric_name` | string | A descriptive name for the metric being tested (e.g., "Claim Severity"). |
| `group_a_name` | string | The name of the first group (e.g., "Province A"). |
| `group_b_name` | string | The name of the second group (e.g., "Province B"). |

#### 📊 Output & Return:

  * **Prints** a formatted summary including:
      * Sample size, Mean, and Standard Deviation for both groups.
      * T-statistic, **P-value**, and **Cohen's d** (effect size).
      * A clear conclusion stating whether the Null Hypothesis is rejected ($\text{p} < 0.05$).
  * **Returns** a dictionary containing the key results: `'mean_a'`, `'mean_b'`, `'t_statistic'`, `'p_value'`, `'cohens_d'`, and `'reject_null'`.

-----

### 2\. `perform_chi2_test(group_a, group_b, metric_name, group_a_name, group_b_name)`

This function performs a **Chi-Square Test of Independence** on two categorical datasets, typically used for binary outcomes (e.g., HasClaim: 0 or 1, or True/False). It compares the observed frequency distribution to the expected distribution.

#### ⚙️ Parameters:

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `group_a` | pandas Series/array | The binary data (0/1 or True/False) for the first group. |
| `group_b` | pandas Series/array | The binary data (0/1 or True/False) for the second group. |
| `metric_name` | string | A descriptive name for the metric (e.g., "Claim Frequency"). |
| `group_a_name` | string | The name of the first group (e.g., "Male"). |
| `group_b_name` | string | The name of the second group (e.g., "Female"). |

#### 📊 Output & Return:

  * **Prints** a formatted summary including:
      * Sample size and the **proportion** of the positive outcome for both groups.
      * Chi-square statistic, **P-value**, and Degrees of Freedom (dof).
      * A clear conclusion stating whether the Null Hypothesis is rejected ($\text{p} < 0.05$).
  * **Returns** a dictionary containing the key results: `'prop_a'`, `'prop_b'`, `'chi2_statistic'`, `'p_value'`, and `'reject_null'`.

-----

## 📝 Prerequisites

The script requires the following Python libraries:

  * `pandas`
  * `numpy`
  * `scipy` (specifically `scipy.stats`)
  * `matplotlib.pyplot` (imported but not used directly in the functions)
  * `seaborn` (imported but not used directly in the functions)

You can install the necessary dependencies using pip:

```bash
pip install pandas numpy scipy
```

## 💡 Usage Example

To use the functions, you need to have your data loaded into Pandas Series or NumPy arrays.

```python
# Assuming 'sp' is an instance of the Statistical_Processor class
# (if the functions were part of a class, otherwise just call the function directly)
# Example data:
data_group1 = [1200, 1150, 1300, 1250, 1400]
data_group2 = [1000, 950, 1100, 1050, 1200]

# T-Test Example (Continuous Data - e.g., Claim Severity)
from stastistical_processor import perform_ttest # Assuming the file is named this
ttest_result = perform_ttest(
    group_a=pd.Series(data_group1),
    group_b=pd.Series(data_group2),
    metric_name="Average Policy Value",
    group_a_name="Segment A",
    group_b_name="Segment B"
)

# Chi-Square Test Example (Categorical Data - e.g., Claim Frequency)
cat_group1 = [1, 0, 1, 0, 0, 1, 0, 0, 1, 0] # Has Claim (1) or No Claim (0)
cat_group2 = [1, 1, 1, 0, 0, 1, 1, 0, 1, 1]
chi2_result = perform_chi2_test(
    group_a=pd.Series(cat_group1),
    group_b=pd.Series(cat_group2),
    metric_name="Claim Incidence",
    group_a_name="Young Drivers",
    group_b_name="Senior Drivers"
)
```

The returned dictionaries (`ttest_result` and `chi2_result`) can then be used in subsequent analysis or reporting logic.