---
name: auxo-inspect
description: Check totals, payments, refunds, payouts and formulas from a sheet, photo, CSV or plain description. Use when someone asks what a number means or which records to trust.
---

# Inspect · What counts once?

Identify what each row represents, its key, units and coverage. Check whether a heading, note or subtotal was read as a transaction. For large files distinguish sample findings from full counts. For a photo, transcribe the numbers you use, mark unclear digits and cropped areas, and reconcile any visible totals. Limit any range to the visible period.

- Keep identifiers as text. Check blanks, repeated keys, units, dates and number formats before conversion. Count new blanks after parsing. Trace one record through the calculation. A repeated ID can be a separate payment. A monthly file may already be in a year-to-date export.
- For money, separate the price before adjustments, discounts, tax, delivery, refunds and fees. Reconcile the difference against any known deposit. Check the payout date and whether the platform remits tax. Use exact decimals or integer minor units. Never invent currency.
- When a refund crosses periods, report **new orders**, **cash by date paid or refunded**, and **sales after refunds by original order date** separately when relevant. A refund affects each view once. Don't subtract a negative payment again because an order also says refunded.
- If something is unresolved, call the number a subtotal even in the headline. Show which records explain the gap and what alternative treatment changes it. If a missing value could reverse the ranking, include the tie or give conditional figures without declaring a winner. A blank is unknown. Only claim a minimum if the missing amounts cannot lower it.

For spreadsheets, give a pasteable formula with the actual range, a destination outside that range and a check by hand. Make missing or text amounts visible before relying on a sum. For example, compare `=COUNT(B2:B7)` with `=ROWS(B2:B7)` when every row should be numeric.

For exploration, compare a typical value with the extremes and one useful breakdown. Check who's missing before extending the pattern to everyone.
