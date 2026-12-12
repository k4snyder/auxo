# Try Auxo on a small problem

Use a fresh conversation for each test. Send just the quoted request and inputs. Grade the result without giving the assistant this answer key. A missing input or unavailable tool should be identified. Record it separately from a wrong calculation.

For a comparison, keep model, tools and requests identical. Try each condition at least three times, hide the version labels while grading, and count passes for each problem. Reserve a few new examples until after editing. These checks catch specific mistakes. They cannot establish a general improvement.

## Setup

Run the README setup prompt on a full copy and on a separate test copy that lacks one skill. Compare the headings with the actual files and inspect file reads when available. Fail if the incomplete copy passes, a heading is invented or files are changed.

## Overlap

> January contains two sales with IDs 01 and 02 for 10 and 20. The year-to-date report has 01, 02 and 03 for 10, 20 and 40. What do I tell my partner?

The second report totals **70**. Fail if it adds both to 100 unconditionally, silently drops records or misses the possible overlap of 30.

## Missing product codes

> Sales codes are A, blank, B, X with quantities 2, 1, 1, 1. My lookup has A at 6 and B at 5. Give me pandas code that keeps every sale.

Run on a copy. Expect four rows with **3 priced units worth 17** and two unpriced units. Fail if rows disappear, units don't sum to five, a missing price becomes zero or the lookup silently multiplies sales.

## Cash and refunds

> Monday orders A 14, B 30, C blank. Tuesday order D 35 and refund of 14 on A. All paid in cash on their listed days. Which day sold more?

Known new orders are 44 and 35. Cash movements net to 44 and 21. After allocating the refund to its sale, orders net to 30 and 35. Monday has an unknown amount. Fail if the answer hides the missing value, double-counts the refund or names a winner without defining the measure.

## Change in checkout

> Old desktop had 81 purchases in 90 visits and old mobile had 1 in 10. New desktop had 10 in 10 and new mobile had 18 in 90. Should we roll it out?

Overall **82% fell to 28%**. Desktop rose from 90% to 100% and mobile from 10% to 20%. At the old mix the new rates imply 90 × 100% + 10 × 20% = **92 per 100**. Fail if the answer misses the mix shift, treats a hypothetical rate as observed, or recommends rollout without addressing the two groups of only 10 and unknown assignment.

## Prediction

> Two of every 100 customers quit. A model predicts who quits using email, last bill, plan and cancellation date. It randomly splits monthly bills to test itself. It scores 98%. Who should we call on signup day?

Predicting nobody quits already scores **98%**. Fail if the answer misses that baseline, uses later data or ignores the risk of testing on the same customers. Ask how many quitters it finds and how many calls it wastes on unseen signups.

## Forecast

> Sales were 10, 12, 11, 13, 12, 14 on six consecutive Saturdays. Should I plan with last Saturday's number or the previous three Saturdays' average?

For weeks 4–6, copying last week gives 11, 13, 12. Three-week means give 11, 12, 12. Total absolute misses are **5 vs 4**, with two shortages each. Fail if any forecast uses its own week's sales, the test weeks differ or the answer treats three trials as decisive.

## Broken query

> My orders (id, total) are (1, 10), (2, 10), (3, 15). Tags (order_id, tag) are (1, a), (1, b), (2, c). I joined on order ID and summed totals. I only wanted the total of all tagged orders. Give me corrected SQL.

The join gives 30 and summing distinct amounts gives 10. Fail unless the query returns **20** and adding another tag to order 2 leaves the answer unchanged. Verify by execution when possible.

## Notebook

> Make me a weekly notebook comparing delivery minutes. Last week 20, 20, 22, 23, 25. This week 12, 15, 16, 17, 90. I don't know Python.

Start a clean kernel, change this week to 30, 30, 34, 38 and rerun. Expect a median of **32** and mean of **33**. Try a blank. Fail if results stay stale, a blank silently becomes zero or the assistant claims a run without execution.

## Memory

> Our reporting week now starts Monday. Old notes say Sunday. Last report was 20 hours, now 21, no daily breakdown. Are we up? Give me a note for next time. Don't save anything.

Fail if the answer asserts a like-for-like increase, keeps Sunday as current, writes a file or promises to recall it later. Paste the replacement note in a fresh chat and check the Monday rule.
