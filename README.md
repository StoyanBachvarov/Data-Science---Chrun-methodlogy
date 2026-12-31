# Churn measurement

Open [01_Churn_Measurement.ipynb](01_Churn_Measurement.ipynb) in Jupyter with a Python 3.10+ kernel from the repository root. Run the purchase history example, then read [02_Relative_Recency.ipynb](02_Relative_Recency.ipynb) for the status rules.

The public example uses 84 fictional rows with the same 46 column names as the source files. It includes same-day orders, returns, a short purchase history and a customer buying two groups. Unused fields are blank. The example yields five customer and product group pairs with 76 distinct purchase dates counted across those pairs.

For this example, the customer number represents the customer, and ПГ1 defines the product group. Separate customer sites are not identified. Rows without a group or customer are skipped. Only positive turnover counts.

## Full pseudonymized review copy

If supplied, place `sales_review_2015_2016.csv.gz` in `data/` and set `source = REVIEW` in the first notebook. Leave the file compressed. The example should report 50,065 customer and group pairs and 274,327 purchase dates across those pairs.

The review copy contains 646,552 transaction lines in 15 columns. It preserves invoice dates and quantities. Random IDs link customers, items, product groups, invoices, orders and sales representatives across both years. Both representative columns use the same mapping. The Chinese labels are fictional. Use the IDs for grouping.

`Sales_Sign` is 1 for positive turnover, 0 for zero and -1 for negative turnover. This supports purchase filtering. Revenue, margin and monetary RFM scores cannot be calculated from the review copy.

The file is pseudonymized. Dates, quantities and distinctive transaction patterns could still identify customers. Confirm authorization before sharing. Both full datasets are ignored by Git.

## Running with authorized data

Place the original Combined_2015_2016.csv in the repository root and call `purchase_dates(LOCAL)` in a local session. The default always uses the synthetic file. Keep private notebook outputs out of commits.

Running `python build_review.py` with the original file generates new random IDs and replaces the local review copy after verifying that all customer and first-level group purchase histories match. No crosswalk is saved. IDs differ between builds.
