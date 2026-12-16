# Supplier Price Watch

A purchasing dashboard prototype for recording supplier bills, tracking spending, and comparing product prices.

## Open the website

[Launch Supplier Price Watch](https://ayushrivispute.github.io/expense-sorter/)

## How to use it

1. Enter the supplier name and bill date.
2. Choose a bill photo and select **Scan bill photo**. The app enlarges and enhances the receipt image, then fills possible product lines and the printed bill total when it can recognize them.
3. Review the detected product names, quantities, categories, and line totals against the photo. If the sum of the lines differs from the printed total, the app blocks saving until you correct the draft.
4. Select **Save bill** to update monthly totals, category and supplier charts, and price comparisons.

Use consistent product names and units across bills for useful price comparisons.

## Data and limitations

This prototype is for one shop using one browser. Bills are stored on that device and do not sync to other users or devices. Bill photos are read in the browser and are not saved. Scanning requires an internet connection to load the OCR library. OCR can still misread long, small-print, folded, or blurry receipts; compare every detected line with the bill. A detected total mismatch blocks saving until the draft is corrected. This is not an accounting or multi-user supplier system.

## Python example

The repository also includes the original command-line expense sorter. With Python installed, run:

```bash
py expense_sorter.py
```
