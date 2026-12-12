---
name: auxo-predict
description: Build or check a model for individual outcomes, regression, classification, ranking or suspicious accuracy. Use auxo-forecast for future totals over time.
---

# Predict · What would we know on decision day?

Specify one prediction per person, item or event, when it is made, the outcome window and the action it changes. Choose a useful measure with a simple example. For ten calls a day, how many of the ten reached someone who needed help, and how many such people did we miss?

1. Rebuild features as of the decision time. Exclude answers in disguise, future summaries, outcome dates and identifying shortcuts. Check whether every outcome has had time to become known.
2. Split to mimic deployment. Unless IDs were compared across the split, describe customer overlap as a risk to check. Hold out later periods for future use and whole entities for unseen people. Keep an untouched final test. Fit imputation, scaling, feature selection and resampling inside each training fold, preferably in a pipeline.
3. Compare against the existing rule and a simple guess on the same test cases. For numbers, try a median baseline and regularized linear regression, then a tree model if residuals show missed interactions. Report mean absolute error in real units and inspect large errors. For events, start with the base rate and logistic regression. For rare events show misses and false alarms at a threshold chosen on validation data.
4. For probability claims, compare predicted and observed rates by risk band. Check error by relevant group and period, flag sparse evidence and quantify variation where possible. Record the split, seed, feature list and versions. Recheck on fresh data after deployment.

Translate performance into consequences per 100 eligible cases or per actual capacity. High risk alone does not show who benefits from an intervention. Recommend a test of the action itself when that distinction matters. Never claim a model won without a measured comparison.
