# Supplier Price Watch

A purchasing dashboard prototype for recording supplier bills, tracking spending, and comparing product prices.

## Open the website

[Launch Supplier Price Watch](https://ayushrivispute.github.io/expense-sorter/)

## How to use it

1. Enter the supplier name and bill date.
2. Choose a bill photo and select **Scan bill photo** to display the OCR text.
3. The app does not convert OCR guesses into line items. For accuracy, enter each product, quantity, unit, category, and line total manually, checking the printed receipt.
4. Select **Save bill** to update monthly totals, category and supplier charts, and price comparisons.

Use consistent product names and units across bills for useful price comparisons.

## Data and limitations

This prototype is for one shop using one browser. Bills are stored on that device and do not sync to other users or devices. Bill photos are read in the browser and are not saved. Scanning requires an internet connection to load the OCR library. OCR text may be wrong, especially for long, small-print receipts; always check the printed bill. This is not an accounting or multi-user supplier system.

## Python example

The repository also includes the original command-line expense sorter. With Python installed, run:

```bash
py expense_sorter.py
```
