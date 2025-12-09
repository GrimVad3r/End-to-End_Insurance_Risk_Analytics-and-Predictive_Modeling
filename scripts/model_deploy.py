print("\n" + "="*80)
print("MODEL DEPLOYMENT EXAMPLE")
print("="*80)

# Example: Predict for a new policy
def predict_premium(policy_data, prob_model, severity_model, scaler):
    """
    Predict optimal premium for a policy
    """
    # Predict claim probability
    claim_prob = prob_model.predict_proba(policy_data)[0, 1]
    
    # If claim is likely, predict severity
    if claim_prob > 0.1:  # threshold
        predicted_severity = severity_model.predict(policy_data)[0]
    else:
        predicted_severity = 0
    
    # Calculate risk-based premium
    expense_ratio = 0.15  # 15% for operations
    profit_margin = 0.10  # 10% profit
    
    base_premium = claim_prob * predicted_severity
    final_premium = base_premium * (1 + expense_ratio + profit_margin)
    
    return {
        'claim_probability': claim_prob,
        'expected_severity': predicted_severity,
        'base_premium': base_premium,
        'final_premium': final_premium
    }

print("✓ Premium prediction function defined!")
print("\nExample usage:")
print("prediction = predict_premium(new_policy_features, xgb_class_model, xgb_reg_model, scaler)")