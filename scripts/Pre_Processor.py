import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, classification_report
import xgboost as xgb
import shap
import warnings
warnings.filterwarnings('ignore')

def cleaner(df, date_columns):
    """Cleans the raw dataframe, converts date/time columns,
    and identifies column types."""

    # Step 1: Data Cleaning
    print("🧹 Preprocessing data...")

    # Always work on a copy to prevent modifying the original dataframe outside the function
    temp_df = df.copy()

    # Handle missing values and duplicates

    temp_df.drop_duplicates(keep='first', inplace=True)

    print("✅ Finished Cleaning data...")

    # ---

    # Step 2: Convert Date/Time Columns
    print('\n⏰ Converting specified columns to date objects...')

    # Use a try-except block for safer conversion
    for col in date_columns:
        if col in temp_df.columns:
            try:
                # Use .dt.date to get the date part, which results in a Python date object
                temp_df[col] = pd.to_datetime(temp_df[col], errors='coerce')
            except Exception as e:
                print(f"⚠️ Warning: Could not convert column '{col}' to date: {e}")
        else:
            print(f"⚠️ Warning: Column '{col}' not found in the DataFrame.")

    # ---

    # Step 3: Identify Column Types
    # Identify numerical columns (before they might be converted to 'object' for date)
    numerical_cols = temp_df.select_dtypes(include=['int64', 'float64']).columns.tolist()

    # Identify the converted date columns based on the input list
    converted_date_cols = [col for col in date_columns if col in temp_df.columns]

    # Identify categorical columns (objects, excluding the now-converted date columns)
    # The dtypes will be 'object' for strings AND the converted date objects.
    object_cols = temp_df.select_dtypes(include=['object']).columns.tolist()
    categorical_cols = [col for col in object_cols if col not in converted_date_cols]


    print(f"\n📊 Categorical Columns: {len(categorical_cols)}")
    print(f"📈 Numerical Columns: {len(numerical_cols)}")
    print(f"📅 Converted Date Columns (now 'object' dtype): {len(converted_date_cols)}")
    return temp_df

def preprocess_data(df, numerical_features, categorical_features, target_col):
    """
    Preprocess data for modeling
    """
    # Create a copy
    df_processed = df.copy()
    
    # Handle missing values in numerical features
    num_imputer = SimpleImputer(strategy='median')
    df_processed[numerical_features] = num_imputer.fit_transform(df_processed[numerical_features])
    
    # Handle missing values in categorical features
    for col in categorical_features:
        df_processed[col] = df_processed[col].fillna('Unknown')
    
    # Encode categorical variables
    # For high-cardinality features, use target encoding or select top categories
    encoded_features = []
    
    for col in categorical_features:
        if df_processed[col].nunique() > 20:
            # For high cardinality, keep top 10 categories
            top_categories = df_processed[col].value_counts().head(10).index
            df_processed[f'{col}_TopCat'] = df_processed[col].apply(
                lambda x: x if x in top_categories else 'Other'
            )
            # One-hot encode
            dummies = pd.get_dummies(df_processed[f'{col}_TopCat'], prefix=col, drop_first=True)
            encoded_features.append(dummies)
        else:
            # One-hot encode directly
            dummies = pd.get_dummies(df_processed[col], prefix=col, drop_first=True)
            encoded_features.append(dummies)
    
    # Combine all features
    X = pd.concat([df_processed[numerical_features]] + encoded_features, axis=1)
    y = df_processed[target_col]
    
    return X, y, num_imputer
