---
name: auxo-forecast
description: Estimate future demand, sales, staffing or inventory and evaluate forecasts on a time series when someone asks how much to plan for.
---

# Forecast · Rehearse the decision in the past

Identify the interval, horizon, lead time, calendar and cost of running short versus having leftovers. Distinguish requested demand from recorded sales. A sellout caps observed sales. It cannot tell you how many extra people would have bought. A past sellout sets a floor only for that period. Only calculate slack for explicit scenarios. Never guess additional sales above capacity, even as a range. Sales plus known unmet requests can still miss people who left unseen. Keep units straight. One buyer may request several items.

- Build a regular time index. Mark missing periods, actual zeros, closures, promotions, stock limits and incomplete days separately. Plot in order. Check the same weekday or season before calling growth.
- Use the last comparable period or a seasonal repeat as a baseline. Choose one reasonable alternative and the decision cost or error measure before comparing.
- Test at successive historical cutoffs. At each cutoff fit using only information then available, predict the full requested horizon and compare to what followed. Use identical cutoffs for both plans. Show absolute errors in units, bias and shortfall counts. If gains are tiny or inconsistent, keep the simple rule until the benefit justifies switching. Avoid percentage errors near zero. Evaluate several seasons if seasonality drives the decision.
- For a range, inspect errors at the intended horizon and check coverage on later periods. Label scenario bounds separately from statistical prediction intervals.

## Before recommending a quantity

For a stocking decision, offer a small trial and a lower-waste option. Show one quieter-day scenario with the user's numbers, then stop if they asked for a short answer. Compute **leftovers = max(prepared − sold, 0)**. For example, making 12 instead of 10 adds two units, but selling only 7 would leave five. Do not cap the possible waste at two. Name the assumption behind the recommendation.

Log sales, stockout time, requests and leftovers. Turnaways only count visible requests. Use several comparable days to adjust. A single day with leftovers tells you what sold that day. It cannot set a ceiling for next time. Avoid precise estimates of lost demand without waitlist, turnaway or other supporting records.
