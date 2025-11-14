# Python Mortgage Project

A comprehensive mortgage data analysis framework using Freddie Mac data, with advanced features for valuation, prepayment prediction, and risk analysis.

## Table of Contents

- [Overview](#overview)
- [Data Sources](#data-sources)
- [Key Features](#key-features)
- [Installation](#installation)
- [Data Preparation](#data-preparation)
- [Usage](#usage)
- [Outputs](#outputs)
- [Project Structure](#project-structure)
- [Dependencies](#dependencies)
- [Contributing](#contributing)
- [License](#license)

## Overview

This project provides a complete pipeline for analyzing mortgage origination and performance data from Freddie Mac. It includes data quality assessments, descriptive statistics, prepayment analysis, mortgage valuation using yield curves, predictive modeling for prepayments, econometric analysis, and advanced visualizations.

The framework processes large datasets efficiently, performs comprehensive data quality checks, and generates actionable insights for mortgage risk analysis and portfolio management.

## Data Sources

- **Freddie Mac Mortgage Data**: Origination (`sample_orig_2010.txt`) and performance (`sample_svcg_2010.txt`) datasets
- **Yield Curve Data**: Monthly zero curves from 2010-2025 (stored in `Inputs/yield_curve/`)
- **Macroeconomic Factors**: House Price Index (`House_Price_Index.xlsx`), Unemployment Rate (`unemployment_rate.xlsx`)
- **Swap Rates**: Interest rate swap data for various tenors (1Y, 2Y, 3Y, 5Y, 7Y, 30Y)

## Key Features

### Data Quality Framework
- **Accuracy & Validity**: Checks for invalid values, data types, and business rules
- **Completeness**: Assesses missing data patterns and coverage
- **Consistency**: Validates cross-field relationships and temporal consistency
- **Uniqueness**: Identifies duplicate records
- **Outlier Detection**: Statistical outlier analysis for key metrics
- **Representativeness**: Evaluates data distribution and sampling quality

### Analysis Modules
- **Loan Summaries**: Origination and performance statistics
- **Maturity Analysis**: Loan term and remaining life calculations
- **Termination Reports**: Prepayment and default analysis by reason codes
- **Descriptive Statistics**: Distribution analysis of key loan metrics
- **Amortization Scheduling**: Contractual cash flow projections
- **Active vs Contractual Comparisons**: Performance vs expected loan behavior
- **Interest Loss Calculations**: Economic impact of early prepayments
- **Trend Analysis**: LTV and interest rate trends over time
- **Correlation Analysis**: Bivariate relationships between loan features

### Advanced Features
- **Mortgage Valuation**: NPV calculations using monthly yield curves
- **Yield Curve Integration**: 2Y, 10Y, 30Y rates and spreads added to loan data
- **Prepayment Prediction**: Random Forest model using loan + macroeconomic features
- **Econometric Analysis**: Logistic regression on prepayment drivers
- **Time-Series Visualizations**: Prepayment rates vs yield spreads
- **Geographic Analysis**: State and property type distributions

## Installation

### Prerequisites
- Python 3.8 or higher
- Git

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd python-mortgage-project
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare input data**:
   - Place Freddie Mac data files in the `Inputs/` directory
   - Ensure yield curve data is in `Inputs/yield_curve/`
   - Add macroeconomic data files as specified

## Data Preparation

The project expects the following file structure in the `Inputs/` directory:

```
Inputs/
├── sample_orig_2010.txt          # Origination data
├── sample_svcg_2010.txt          # Performance data
├── House_Price_Index.xlsx        # HPI data
├── unemployment_rate.xlsx        # Unemployment data
├── yield_curve/                  # Yield curve data
│   └── yield_curve/
│       ├── Outputs/
│       │   ├── zero_curve_monthly_all_dates.csv
│       │   └── per_date/         # Monthly grid files
│       └── yield.py
└── swap_rates/                   # Interest rate swap data
    └── swap_rates/
        ├── USD 1 Year Interest Rate Swap.csv
        ├── USD 2 Years Interest Rate Swap.csv
        └── ...
```

## Usage

### Running the Full Pipeline

Execute the main analysis script:

```bash
python Data_Framework_Main.py
```

This will run the complete pipeline including:
- Data loading and formatting
- Quality assessments
- Statistical analysis
- Valuation calculations
- Model training
- Report generation

### Individual Components

You can also run individual modules:

```python
# Data quality checks
from data_quality_check.accuracy_validity import run_accuracy_validity_score

# Valuation
from valuation import calculate_mortgage_npv

# Predictive modeling
from predictive_model import train_prepayment_model
```

## Outputs

The pipeline generates outputs in the `Outputs/` directory:

### Data Files
- `merged.csv`: Enhanced loan data with all features
- `orig_formatted.parquet`: Formatted origination data
- `perf_formatted.parquet`: Formatted performance data
- `amortization_schedule.parquet`: Contractual cash flows
- `mortgage_npvs.csv`: NPV calculations per loan

### Reports
- `reports/data_analysis/descriptive_statistics_report.csv`
- `reports/data_analysis/loan_summary_report.csv`
- `reports/data_analysis/loan_termination_report.csv`
- `reports/data_analysis/maturity_summary_report.csv`
- `reports/Quality_Results/data_quality_summary.csv`

### Models and Results
- `prepayment_model.pkl`: Trained ML model
- `model_report.txt`: Model performance metrics
- `regression_results.txt`: Econometric results

### Visualizations
Located in `Outputs/Figures/`:
- Data quality plots (boxplots, distributions)
- Time-series analysis (prepayment rates, spreads)
- Geographic distributions
- Trend analysis (LTV, interest rates)
- Correlation matrices

## Project Structure

```
python-mortgage-project/
├── Data_Framework_Main.py          # Main execution script
├── Define_y.py                     # Prepayment flag definitions
├── econometrics.py                 # Statistical analysis
├── macro_factors.py                # Macroeconomic plotting
├── predictive_model.py             # ML prepayment prediction
├── valuation.py                    # Yield curve and NPV calculations
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── src/
│   └── load_data_mortgages.py      # Data loading utilities
├── data_quality_check/
│   ├── __init__.py
│   ├── accuracy_validity.py
│   ├── completeness.py
│   ├── consistency.py
│   ├── interest.py
│   ├── outlier.py
│   ├── representativeness.py
│   └── uniqueness.py
├── Data_analysis/
│   ├── active_vs_contractual.py
│   ├── actual_vs_contractual_UPB.py
│   ├── contractual.py
│   ├── contractual_path.py
│   ├── corr.py
│   ├── count_zero_balance_code.py
│   ├── Descriptive_stat.py
│   ├── interest_loss_income.py
│   ├── maturity.py
│   ├── plot_interest.py
│   ├── plot_LTV.py
│   └── ...
├── Inputs/                         # Input data files
└── Outputs/                        # Generated outputs
    ├── reports/
    ├── Figures/
    └── ...
```

## Dependencies

The project requires the following Python packages:

- numpy==2.3.2
- pandas==2.3.1
- matplotlib==3.10.5
- seaborn==0.13.2
- scikit-learn==1.7.2
- scipy==1.16.1
- statsmodels==0.14.5
- requests==2.32.4
- python-dotenv==1.1.1
- openpyxl==3.1.5
- pyarrow==21.0.0
- tabulate==0.9.0
- selenium==4.35.0
- webdriver-manager==4.0.2
- QuantLib==1.40

## Contributing

We welcome contributions to improve the framework:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Make your changes
4. Add tests if applicable
5. Commit your changes (`git commit -am 'Add new feature'`)
6. Push to the branch (`git push origin feature/new-feature`)
7. Create a Pull Request

### Adding New Analysis Modules

- Place new analysis functions in the `Data_analysis/` directory
- Follow the existing naming conventions and structure
- Update the main script to include new analyses
- Add corresponding outputs to the `Outputs/` directory
- Update this README with new features

## License

This project is open source and available under the MIT License.