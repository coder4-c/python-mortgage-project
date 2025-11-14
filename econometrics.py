import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

def run_prepayment_regression(merged: pd.DataFrame, output_path: str = "Outputs/regression_results.txt"):
    """
    Run logistic regression to analyze impact of yield curve on prepayment probability.
    """
    # Create binary target: any prepayment (1 or 2)
    data = merged.copy()
    data['PrepayAny'] = (data['PrepayType'] > 0).astype(int)
    
    # Select features
    features = ['CurrentInterestRate', 'EstimatedLTV', 'LoanAge', '10y_2y_spread', '2y_rate']
    
    # Drop missing
    data = data[features + ['PrepayAny']].dropna()
    
    # Add constant
    X = sm.add_constant(data[features])
    y = data['PrepayAny']
    
    # Fit logit
    model = sm.Logit(y, X)
    result = model.fit(disp=False)
    
    # Save summary
    with open(output_path, "w") as f:
        f.write(str(result.summary()))
    
    print("Regression Results:\n", result.summary())
    return result

# To be called in main script