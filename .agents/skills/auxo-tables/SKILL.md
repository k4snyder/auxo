---
name: auxo-tables
description: Write Python or SQL to combine files, design data tables, or fix totals that change after joining, filtering or grouping.
---

# Tables · Make the unit survive the join

Sketch one row per table, its key and its relationship to the others. Store invoices separately from their lines and payments. For many-to-many relationships use a link table with an appropriate unique key. Confirm the dialect and use read-only queries for diagnosis.

Count missing, repeated and unmatched keys on each side. Confirm time periods and leading zeros. When combining a total with multiple refunds or tags, aggregate each detail table to the intended unit first. Use `EXISTS` for membership. Filtering the right side in `WHERE` can silently drop unmatched left rows. Never repair a multiplied sum with `SUM(DISTINCT amount)`. Two different invoices can have the same value.

For pandas, normalize empty or whitespace-only codes to missing on copies of both tables. Keep sales with unknown codes. Reject ambiguous prices before merging because null keys can match each other. This example assumes one price per product and compatible key types. If prices change over time, select by sale date first.

```python
def keyed(frame):
    return frame.assign(sku=frame["sku"].astype("string").str.strip().replace("", None))

left, lookup = keyed(sales), keyed(prices)
if lookup["sku"].isna().any() or lookup["sku"].duplicated().any():
    raise ValueError("Resolve missing or repeated price codes first.")
priced = left.merge(lookup[["sku", "price"]], on="sku", how="left",
                    validate="many_to_one", indicator=True)
assert len(priced) == len(sales)
unpriced = priced["price"].isna()
if "qty" in priced and priced["qty"].notna().all():
    known = priced.loc[~unpriced, "qty"].sum()
    missing = priced.loc[unpriced, "qty"].sum()
    total = sales["qty"].sum()
    assert known + missing == total
    print(f"{known} priced + {missing} unpriced = {total} units")
```

Keep row counts, units and money separate. Give the priced subtotal and flag unpriced rows. Verify quantities independently against the original input. If you cannot run the code, avoid adding unrequested derived totals. Unknown values can go either way. Distinguish absent codes, unmatched keys and missing values. Test a repeated key, an absent key and equal amounts on distinct records. Reconcile counts and a sum with the original. Parameterize user-supplied values and keep credentials out of code.
