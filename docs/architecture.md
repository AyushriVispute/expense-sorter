# Architecture

## Current version

The project is a browser-based website. Its main page is `index.html`.

The browser displays the dashboard, reads bill photos with OCR, and calculates summaries from the bill data entered or scanned by the user.

`expense_sorter.py` is a separate Python starter program. It is not the backend for the website.

## Data and privacy

The current website does not use a server or shared database. Bill data stays in the browser unless the user exports or shares it.

Do not store real supplier bills or private business information in this public repository.

## Possible future architecture

A later version could add:
- A web API for saving and retrieving bills
- A database for suppliers, products, bills, and price history
- User accounts and staff permissions
- Secure syncing between devices

These are planned ideas. They are not part of the current version.
