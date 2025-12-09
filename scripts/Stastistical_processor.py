import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import chi2_contingency, ttest_ind, mannwhitneyu
import warnings



def perform_ttest(group_a, group_b, metric_name, group_a_name, group_b_name):
    """
    Perform independent t-test and display results
    """
    # Remove NaN values
    group_a_clean = group_a.dropna()
    group_b_clean = group_b.dropna()
    
    # Calculate statistics
    mean_a = group_a_clean.mean()
    mean_b = group_b_clean.mean()
    std_a = group_a_clean.std()
    std_b = group_b_clean.std()
    
    # Perform t-test
    t_stat, p_value = ttest_ind(group_a_clean, group_b_clean, equal_var=False)
    
    # Calculate effect size (Cohen's d)
    pooled_std = np.sqrt((std_a**2 + std_b**2) / 2)
    cohens_d = (mean_a - mean_b) / pooled_std if pooled_std > 0 else 0
    
    # Display results
    print("="*80)
    print(f"T-TEST RESULTS: {metric_name}")
    print("="*80)
    print(f"Group A ({group_a_name}):")
    print(f"  • Sample Size: {len(group_a_clean):,}")
    print(f"  • Mean: {mean_a:,.4f}")
    print(f"  • Std Dev: {std_a:,.4f}")
    print(f"\nGroup B ({group_b_name}):")
    print(f"  • Sample Size: {len(group_b_clean):,}")
    print(f"  • Mean: {mean_b:,.4f}")
    print(f"  • Std Dev: {std_b:,.4f}")
    print(f"\nTest Statistics:")
    print(f"  • T-statistic: {t_stat:.4f}")
    print(f"  • P-value: {p_value:.6f}")
    print(f"  • Cohen's d (effect size): {cohens_d:.4f}")
    print(f"\nConclusion (α = 0.05):")
    
    if p_value < 0.05:
        print(f"  ✅ REJECT NULL HYPOTHESIS (p < 0.05)")
        print(f"  There IS a statistically significant difference between groups.")
        diff_pct = ((mean_a - mean_b) / mean_b * 100) if mean_b != 0 else 0
        print(f"  Group A is {abs(diff_pct):.2f}% {'higher' if diff_pct > 0 else 'lower'} than Group B.")
    else:
        print(f"  ❌ FAIL TO REJECT NULL HYPOTHESIS (p >= 0.05)")
        print(f"  There is NO statistically significant difference between groups.")
    
    print("="*80 + "\n")
    
    return {
        'metric': metric_name,
        'group_a': group_a_name,
        'group_b': group_b_name,
        'mean_a': mean_a,
        'mean_b': mean_b,
        't_statistic': t_stat,
        'p_value': p_value,
        'cohens_d': cohens_d,
        'reject_null': p_value < 0.05
    }

def perform_chi2_test(group_a, group_b, metric_name, group_a_name, group_b_name):
    """
    Perform chi-square test for categorical data
    """
    # Create contingency table
    """
    contingency_table = pd.crosstab(
        index=pd.concat([
            pd.Series(['Group A']*len(group_a)),
            pd.Series(['Group B']*len(group_b))
        ]),
        columns=pd.concat([group_a.reset_index(drop=True), group_b.reset_index(drop=True)])
    )
    """
    contingency_table = pd.crosstab(
    index=pd.concat(
        [
            pd.Series(['Group A'] * len(group_a)),
            pd.Series(['Group B'] * len(group_b))
        ],
        ignore_index=True
    ),
    columns=pd.concat(
        [
            group_a.reset_index(drop=True),
            group_b.reset_index(drop=True)
        ],
        ignore_index=True
    )
    )

    # Perform chi-square test
    chi2_stat, p_value, dof, expected = chi2_contingency(contingency_table)
    
    # Calculate proportions
    prop_a = group_a.mean()
    prop_b = group_b.mean()
    
    print("="*80)
    print(f"CHI-SQUARE TEST RESULTS: {metric_name}")
    print("="*80)
    print(f"Group A ({group_a_name}):")
    print(f"  • Sample Size: {len(group_a):,}")
    print(f"  • Proportion with Claims: {prop_a:.4f} ({prop_a*100:.2f}%)")
    print(f"\nGroup B ({group_b_name}):")
    print(f"  • Sample Size: {len(group_b):,}")
    print(f"  • Proportion with Claims: {prop_b:.4f} ({prop_b*100:.2f}%)")
    print(f"\nTest Statistics:")
    print(f"  • Chi-square statistic: {chi2_stat:.4f}")
    print(f"  • P-value: {p_value:.6f}")
    print(f"  • Degrees of freedom: {dof}")
    print(f"\nConclusion (α = 0.05):")
    
    if p_value < 0.05:
        print(f"  ✅ REJECT NULL HYPOTHESIS (p < 0.05)")
        print(f"  There IS a statistically significant difference between groups.")
        diff_pct = ((prop_a - prop_b) / prop_b * 100) if prop_b != 0 else 0
        print(f"  Group A is {abs(diff_pct):.2f}% {'higher' if diff_pct > 0 else 'lower'} than Group B.")
    else:
        print(f"  ❌ FAIL TO REJECT NULL HYPOTHESIS (p >= 0.05)")
        print(f"  There is NO statistically significant difference between groups.")
    
    print("="*80 + "\n")
    
    return {
        'metric': metric_name,
        'group_a': group_a_name,
        'group_b': group_b_name,
        'prop_a': prop_a,
        'prop_b': prop_b,
        'chi2_statistic': chi2_stat,
        'p_value': p_value,
        'reject_null': p_value < 0.05
    }