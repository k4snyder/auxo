---
name: auxo-compare
description: Compare groups, rates or experiments and assess whether a change helped. Use for A/B tests, survey results, before-and-after claims and uncertainty intervals.
---

# Compare · Would the decision change with a fair comparison?

Write the outcome, eligible population, observation window and comparison in everyday language. Check for incomplete periods or changed definitions before comparing. Show event counts, denominators and rates together. Say when volume and rate move in opposite directions. A rate moving from 4% to 6% rose by 2 percentage points or 50% relative to the start. If the start is zero, report the absolute change.

- Check who got each option. If assignment is unspecified, say it is unknown. A change in group sizes alone cannot establish how people were assigned. Compare group sizes, missing outcomes, follow-up time and differences in the people included. Show overall and within-group rates when the mix shifted. Apply the same sensible weights to both groups as a check. Show the calculation and label the reference mix. Missing groups require an assumption.
- For randomized experiments, verify assignment unit, exposure, attrition, repeated observations and whether results were checked early or selected from many measures. Analyze by assignment when estimating the effect of offering a change. Compare the plausible effect size with the minimum useful improvement.
- For historical comparisons, check season, timing and other changes. Phrase the result as an association unless the design supports cause. A matched mix only addresses the measured differences.

For two small independent samples of measurements, show the sorted values, means and medians. Explain how one unusual value changes the comparison. Describe this sample and say why a lasting effect is uncertain. Never invent a sample size target, test or causal explanation.

Match uncertainty to how observations arose. Check for repeated visits by one person. For visit rates, account for related visits by resampling whole people when justified. Switching to a rate per person changes the question. For independent proportions, consider Wilson intervals for each rate and a suitable interval for the difference. For before/after measurements on the same people, compare paired differences. For a bootstrap, resample independent units with replacement, keeping their related rows together, and recompute the whole statistic. Record the seed, draw count and interval method. Sparse events, very few units or time dependence can make a simple bootstrap misleading.

Explain what the range covers and what it misses. Selection bias survives a larger sample. If the evidence is weak, give a specific next comparison and avoid declaring a tie or a winner.
