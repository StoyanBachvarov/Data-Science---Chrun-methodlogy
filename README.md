# Churn measurement

Open [01_Churn_Measurement.ipynb](01_Churn_Measurement.ipynb) in Jupyter with a Python 3.10+ kernel from the repository root. Run the purchase history example, then read [02_Relative_Recency.ipynb](02_Relative_Recency.ipynb) for the status rules.

The public example uses 84 fictional rows with the same 46 column names as the source files. It includes same-day orders, returns, a short purchase history and a customer buying two groups. Unused fields are blank. The example yields five customer and product group pairs with 76 distinct purchase dates counted across those pairs.

For this example, the customer number represents the customer, and ПГ1 defines the product group. Separate customer sites are not identified. Rows without a group or customer are skipped. Only positive turnover counts.

## Running with authorized data

Place the original Combined_2015_2016.csv in the repository root and call `purchase_dates(LOCAL)` in a local session. The default always uses the synthetic file. Reviewers need separate authorized access to the original CSV to reproduce real results. Keep private notebook outputs out of commits.
