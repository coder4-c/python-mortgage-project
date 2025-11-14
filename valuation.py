import pandas as pd
import numpy as np
from scipy.interpolate import interp1d
from pathlib import Path

def load_yield_curves(yield_curve_path: str = "Inputs/swap_rates/swap_rates/monthly_yield_curve.xlsx") -> dict:
    """
    Load monthly yield curve data into a dictionary keyed by month (e.g., '2010-01').
    Each value is a DataFrame with columns: maturity, zero_rate
    """
    df = pd.read_excel(yield_curve_path)
    df['month'] = df['month'].astype(str)
    curves = {}
    for month, group in df.groupby('month'):
        curves[month] = group[['maturity', 'zero_rate']].copy()
    return curves

def get_discount_factor(payment_date: pd.Timestamp, origination_date: pd.Timestamp, yield_curve: pd.DataFrame) -> float:
    """
    Calculate discount factor for a payment date using the yield curve.
    Interpolates zero rate for the time to payment.
    """
    time_to_payment = (payment_date - origination_date).days / 365.25  # years
    
    if time_to_payment <= 0:
        return 1.0
    
    # Interpolate zero rate
    maturities = yield_curve['maturity'].values
    zero_rates = yield_curve['zero_rate'].values
    
    if time_to_payment < maturities.min():
        rate = zero_rates[0]  # extrapolate with shortest rate
    elif time_to_payment > maturities.max():
        rate = zero_rates[-1]  # extrapolate with longest rate
    else:
        interp_func = interp1d(maturities, zero_rates, kind='linear', fill_value='extrapolate')
        rate = interp_func(time_to_payment)
    
    # Discount factor = exp(-rate * time)
    return np.exp(-rate * time_to_payment)

def calculate_mortgage_npv(amort_schedule: pd.DataFrame, loan_origination_date: pd.Timestamp, yield_curves: dict) -> float:
    """
    Calculate NPV of mortgage cash flows using yield curves.
    amort_schedule should have columns: ContractualDate, Monthly Installment, ScheduledPrincipalCurrent (or similar)
    Assumes final payment includes remaining principal.
    """
    # Get the yield curve for the origination month
    month_key = f"{loan_origination_date.year:04d}-{loan_origination_date.month:02d}"
    if month_key not in yield_curves:
        # Fallback to nearest available
        available_months = sorted(yield_curves.keys())
        month_key = min(available_months, key=lambda x: abs(pd.to_datetime(x + '-01') - loan_origination_date))
    
    curve = yield_curves[month_key]
    
    npv = 0.0
    for _, row in amort_schedule.iterrows():
        payment_date = pd.to_datetime(row['ContractualDate'])
        payment_amount = row['Monthly Installment']  # assumes this includes principal + interest
        
        df = get_discount_factor(payment_date, loan_origination_date, curve)
        npv += payment_amount * df
    
    return npv

def get_yield_features(date: pd.Timestamp, curves: dict) -> dict:
    """
    Get yield curve features for a given date: 2y, 10y, 30y rates and 10y-2y spread.
    """
    month_key = f"{date.year:04d}-{date.month:02d}"
    if month_key not in curves:
        available = sorted(curves.keys())
        month_key = min(available, key=lambda x: abs(pd.to_datetime(x + '-01') - date))
    
    curve = curves[month_key]
    rates = {}
    for maturity in [2, 10, 30]:
        if maturity in curve['maturity'].values:
            rates[f'{maturity}y_rate'] = curve.loc[curve['maturity'] == maturity, 'zero_rate'].iloc[0]
        else:
            interp_func = interp1d(curve['maturity'], curve['zero_rate'], kind='linear', fill_value='extrapolate')
            rates[f'{maturity}y_rate'] = interp_func(maturity)
    
    rates['10y_2y_spread'] = rates['10y_rate'] - rates['2y_rate']
    return rates

# Example usage (to be integrated into main script)
if __name__ == "__main__":
    curves = load_yield_curves()
    # Example: calculate NPV for a sample loan
    # This would be called in Data_Framework_Main.py after building amortization schedule