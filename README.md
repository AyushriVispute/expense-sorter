# Supplier Price Watch

Turn supplier bills into a simple purchasing dashboard. Add a bill photo, review the suggested line items, then track spending by category and supplier and compare item prices over time.

## Open the website

[Launch Supplier Price Watch](https://ayushrivispute.github.io/expense-sorter/)

## How to use it

1. Enter the supplier name and bill date.
2. Choose a clear photo of the bill and select **Scan bill photo**.
3. Check and correct every suggested product, quantity, unit, category, and line total. You can also enter items manually.
4. Select **Save bill**. The monthly summary, category chart, supplier chart, and price comparison update from the saved line items.

The price watch compares repeated product names by normalized unit (for example, grams and kilograms). For a useful comparison, use consistent product names, quantities, and units across bills.

## Data and limitations

This is a prototype for one shop using one browser. Saved bills are stored in that browser on that device; they do not sync to other devices or staff. Bill photos are processed in your browser and are not saved by the app. Scanning needs an internet connection to load the OCR library. OCR and automatic categories can be wrong, so review the extracted lines before saving. The scanner works best with clear, well-lit English bills; unclear lines can be entered manually.

This is not yet an accounting or multi-user supplier management system.

## Python example

The repository also includes the original command-line expense sorter. With Python installed, run:

```bash
py expense_sorter.py
```
