# Pallet Planner

Estimate full pallets to order separately for each warehouse and SKU. Runs offline with Python 3.9+ and no extra packages. The example is fictional.

From the extracted folder run

    python planner.py example.csv --days 30 > orders.csv
    python -m unittest

Use python3 if needed. Open orders.csv in a spreadsheet. Use a different filename for output than input. Redirection overwrites the output file.

Copy example.csv and replace its rows with one row per warehouse and SKU. Use whole cases throughout. On hand includes committed stock. Enter only confirmed incoming cases due within the planning period. Month1 through month3 are the last three full months of sales, excluding the commitments still to be filled. Use zero for a genuine zero-sales month.

The target equals average monthly sales times days divided by 30, rounded up to whole cases. Net cases equal on hand minus commitments plus incoming. Any shortfall rounds up to full pallets. For North DEMO-A, 120 forecast cases less 60 available leaves 60 cases to cover. Two 48-case pallets supply 96 cases.

Review transfers, timing, seasonality and safety stock separately. This baseline does not predict stockouts within the period, pool warehouses, connect to external systems or place orders. Keep operational CSVs private.
